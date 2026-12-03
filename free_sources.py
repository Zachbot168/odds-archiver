"""Free sources that need no key and cost no credits.

Kalshi (public market data API, no login):
    Every run saves the bid/ask/last/volume of every open game market in the
    configured series, one row per change, plus results of settled markets.
    Kalshi is a legal venue in Illinois, so these are bettable prices.
    Kalshi also serves free historical candlesticks (hourly or per minute, with
    bid and ask), so a missed day can be backfilled later.

ESPN (public scoreboard JSON):
    Start times, final scores and status for each game. Used to know exactly
    when a game started, so the backtest can take the last price before tip-off.
"""
from __future__ import annotations

import csv
import datetime as dt
import json
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

UTC = dt.timezone.utc
KALSHI = "https://api.elections.kalshi.com/trade-api/v2"
ESPN = "https://site.api.espn.com/apis/site/v2/sports"
UA = {"User-Agent": "odds-archiver/1.0 (personal research)", "Accept": "application/json"}

KALSHI_FIELDS = ["captured_at", "series", "event_ticker", "event_title", "market_ticker",
                 "outcome", "yes_bid", "yes_ask", "yes_bid_size", "yes_ask_size", "last",
                 "volume", "open_interest", "status", "close_time", "expected_expiration_time"]
KALSHI_RESULT_FIELDS = ["market_ticker", "series", "event_ticker", "outcome", "result",
                        "close_time", "settled_seen_at", "volume", "last"]
ESPN_FIELDS = ["game_id", "league", "start_time", "home", "away", "home_score", "away_score",
               "status", "neutral_site", "updated_at"]


def _get(url: str, params: dict | None = None, pause: float = 0.25):
    if params:
        url += "?" + urllib.parse.urlencode(params)
    for attempt in range(4):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=30) as r:
                body = json.loads(r.read())
            time.sleep(pause)  # stay far below any rate limit
            return body
        except urllib.error.HTTPError as e:
            if e.code == 429 or e.code >= 500:
                time.sleep(3 * 2 ** attempt)
                continue
            raise
        except urllib.error.URLError:
            time.sleep(3 * 2 ** attempt)
    raise RuntimeError(f"GET failed: {url.split('?')[0]}")


def _append(path: Path, fields: list[str], rows: list[dict]):
    if not rows:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    new = not path.exists()
    with path.open("a", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        if new:
            w.writeheader()
        w.writerows(rows)


def _iso(t: dt.datetime) -> str:
    return t.astimezone(UTC).strftime("%Y-%m-%dT%H:%M:%SZ")


def _pick(m: dict, *keys):
    for k in keys:
        if m.get(k) not in (None, ""):
            return m[k]
    return ""


# ---------------------------------------------------------------- Kalshi
OPEN_MARKETS: dict[str, list[dict]] = {}   # series -> open markets seen this run (for order books)


def kalshi_capture(series_list: list[str], data: Path, state: dict, now: dt.datetime) -> dict:
    """Snapshot open game markets and record new settlements. Returns counts."""
    last = state.setdefault("kalshi_last", {})
    settled_seen = state.setdefault("kalshi_settled", {})
    counts = {}
    for series in series_list:
        rows, cursor, live = [], None, set()
        while True:
            params = {"series_ticker": series, "status": "open", "limit": 200,
                      "with_nested_markets": "true"}
            if cursor:
                params["cursor"] = cursor
            j = _get(f"{KALSHI}/events", params)
            for ev in j.get("events", []):
                for m in ev.get("markets", []):
                    t = m["ticker"]
                    live.add(t)
                    OPEN_MARKETS.setdefault(series, []).append(
                        {"ticker": t, "event_ticker": ev.get("event_ticker", ""),
                         "expected_expiration_time": m.get("expected_expiration_time", "")})
                    row = {"captured_at": _iso(now), "series": series,
                           "event_ticker": ev.get("event_ticker", ""), "event_title": ev.get("title", ""),
                           "market_ticker": t, "outcome": _pick(m, "yes_sub_title", "title"),
                           "yes_bid": _pick(m, "yes_bid_dollars", "yes_bid"),
                           "yes_ask": _pick(m, "yes_ask_dollars", "yes_ask"),
                           "yes_bid_size": _pick(m, "yes_bid_size_fp", "yes_bid_size"),
                           "yes_ask_size": _pick(m, "yes_ask_size_fp", "yes_ask_size"),
                           "last": _pick(m, "last_price_dollars", "last_price"),
                           "volume": _pick(m, "volume_fp", "volume"),
                           "open_interest": _pick(m, "open_interest_fp", "open_interest"),
                           "status": m.get("status", ""), "close_time": m.get("close_time", ""),
                           "expected_expiration_time": m.get("expected_expiration_time", "")}
                    sig = f"{row['yes_bid']}|{row['yes_ask']}|{row['last']}|{row['status']}"
                    if last.get(t) == sig:
                        continue  # unchanged since last run: no duplicate row
                    last[t] = sig
                    rows.append(row)
            cursor = j.get("cursor")
            if not cursor:
                break
        _append(data / "kalshi" / series / f"{now:%Y-%m}.csv", KALSHI_FIELDS, rows)

        # Settlements from the last 3 days (results for free).
        res_rows = []
        j = _get(f"{KALSHI}/markets", {"series_ticker": series, "status": "settled", "limit": 1000,
                                       "min_close_ts": int((now - dt.timedelta(days=3)).timestamp())})
        for m in j.get("markets", []):
            t = m["ticker"]
            if t in settled_seen:
                continue
            settled_seen[t] = _iso(now)[:10]
            res_rows.append({"market_ticker": t, "series": series, "event_ticker": m.get("event_ticker", ""),
                             "outcome": _pick(m, "yes_sub_title", "title"), "result": m.get("result", ""),
                             "close_time": m.get("close_time", ""), "settled_seen_at": _iso(now),
                             "volume": _pick(m, "volume_fp", "volume"),
                             "last": _pick(m, "last_price_dollars", "last_price")})
        _append(data / "kalshi" / series / "results.csv", KALSHI_RESULT_FIELDS, res_rows)
        # Forget closed markets so state.json stays small.
        for t in [t for t in last if t.startswith(series + "-") and t not in live]:
            del last[t]
        counts[series] = (len(live), len(rows), len(res_rows))
    keep = {(now - dt.timedelta(days=i)).strftime("%Y-%m-%d") for i in range(10)}
    state["kalshi_settled"] = {t: d for t, d in settled_seen.items() if d in keep}
    return counts


# ---------------------------------------------------------------- order books
ORDERBOOK_FIELDS = ["captured_at", "event_ticker", "market_ticker", "hours_to_tip",
                    "yes_levels", "no_levels"]


def kalshi_orderbooks(cfg: dict, data: Path, now: dt.datetime) -> dict:
    """Full order book depth for game markets at fixed hours before tip-off.

    Kalshi's order book lists resting bids only: YES bids and NO bids. A NO bid at
    price x is an offer to sell YES at 1 - x, so the YES ask side is the NO bid
    list. Levels are stored as JSON [[price_dollars, contracts], ...].
    cfg (config.toml [free.orderbook]): series, tip_offset_hours (expected
    expiration minus tip-off), hours (targets), band (hours either side).
    Used by the liquidity study in ncaaw-model (how much is really bettable)."""
    counts = {}
    hours = [float(h) for h in cfg.get("hours", [])]
    band = float(cfg.get("band", 0.26))
    close_h = float(cfg.get("close_hours", 0.6))
    for series in cfg.get("series", []):
        off = float(cfg.get("tip_offset_hours", {}).get(series, 3))
        rows = []
        for m in OPEN_MARKETS.get(series, []):
            exp = m.get("expected_expiration_time")
            if not exp:
                continue
            tip = dt.datetime.fromisoformat(exp.replace("Z", "+00:00")) - dt.timedelta(hours=off)
            h = (tip - now).total_seconds() / 3600
            if not (0 < h <= close_h or any(abs(h - t) <= band for t in hours)):
                continue
            try:
                j = _get(f"{KALSHI}/markets/{m['ticker']}/orderbook", pause=0.05)
            except Exception:
                continue
            fp = j.get("orderbook_fp") or {}
            ob = j.get("orderbook") or {}
            yes = fp.get("yes_dollars") or ob.get("yes_dollars") or ob.get("yes") or []
            no = fp.get("no_dollars") or ob.get("no_dollars") or ob.get("no") or []
            rows.append({"captured_at": _iso(now), "event_ticker": m["event_ticker"],
                         "market_ticker": m["ticker"], "hours_to_tip": round(h, 2),
                         "yes_levels": json.dumps(yes, separators=(",", ":")),
                         "no_levels": json.dumps(no, separators=(",", ":"))})
        _append(data / "kalshi" / series / "orderbook" / f"{now:%Y-%m}.csv", ORDERBOOK_FIELDS, rows)
        counts[series] = len(rows)
    return counts


# ---------------------------------------------------------------- ESPN
def espn_capture(leagues: dict[str, str], data: Path, now: dt.datetime) -> dict:
    """leagues maps a short name to an ESPN path such as
    'basketball/womens-college-basketball'. Pulls yesterday, today, tomorrow
    and upserts one row per game (start time, score, status)."""
    counts = {}
    for name, path in leagues.items():
        games = {}
        for d in (-1, 0, 1):
            day = (now + dt.timedelta(days=d)).strftime("%Y%m%d")
            # groups=50 = all Division I; limit high enough for a full slate
            j = _get(f"{ESPN}/{path}/scoreboard", {"dates": day, "groups": 50, "limit": 500})
            for e in j.get("events", []):
                c = e["competitions"][0]
                teams = {t["homeAway"]: t for t in c.get("competitors", [])}
                h, a = teams.get("home", {}), teams.get("away", {})
                games[e["id"]] = {
                    "game_id": e["id"], "league": name, "start_time": e.get("date", ""),
                    "home": h.get("team", {}).get("displayName", ""),
                    "away": a.get("team", {}).get("displayName", ""),
                    "home_score": h.get("score", ""), "away_score": a.get("score", ""),
                    "status": c.get("status", {}).get("type", {}).get("name", ""),
                    "neutral_site": c.get("neutralSite", ""), "updated_at": _iso(now)}
        # Upsert into one file per start month.
        by_month: dict[str, dict] = {}
        for g in games.values():
            by_month.setdefault(g["start_time"][:7], {})[g["game_id"]] = g
        for month, new in by_month.items():
            p = data / "espn" / name / f"{month}.csv"
            old = {}
            if p.exists():
                with p.open() as f:
                    old = {r["game_id"]: r for r in csv.DictReader(f)}
            changed = False
            for gid, g in new.items():
                o = old.get(gid)
                same = o and all(str(o.get(k, "")) == str(g[k]) for k in ESPN_FIELDS if k != "updated_at")
                if not same:
                    old[gid] = g
                    changed = True
            if changed:
                p.parent.mkdir(parents=True, exist_ok=True)
                with p.open("w", newline="") as f:
                    w = csv.DictWriter(f, fieldnames=ESPN_FIELDS)
                    w.writeheader()
                    w.writerows(sorted(old.values(), key=lambda r: (r["start_time"], r["game_id"])))
        counts[name] = len(games)
    return counts
