#!/usr/bin/env python3
"""Daily paper trading for NCAA women's basketball, following paper/RULES-2026-11-30.md.

    python paper/paper_trade.py run          # decide, settle, report (what the workflow runs)
    python paper/paper_trade.py report       # rebuild REPORT.md from the logs only (offline)

Each run:
  1. Registers open Kalshi NCAAW games, matched to ESPN (game id, tip-off, teams).
  2. Live decision: target games 23 to 25 hours before tip get a decision row, using the
     Kalshi quote right now and the model's current probability, and a bet row for each
     Kalshi rule that fires.
  3. Settles games more than 3 hours past tip: pulls Kalshi 1-minute history for the
     decision quote (24 hours before) and the close. A game with no live decision gets
     one rebuilt from that history (source = history).
  4. Novig rules: decided and scored from OddsPapi's timestamped history once the daily
     oddspapi job has saved the game.
  5. Rebuilds paper/log/settled.csv and paper/REPORT.md.

Logs (append-only, never rewritten): paper/log/games.csv, decisions.csv, bets.csv,
kalshi_quotes.csv. Derived (rebuilt every run): settled.csv, REPORT.md.
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import importlib.util
import json
import math
import re
import sys
import urllib.request
from difflib import SequenceMatcher
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import free_sources as fs  # noqa: E402
import backfill_kalshi as bk  # noqa: E402

PAPER = ROOT / "paper"
LOG = PAPER / "log"
PAPER_OUT = PAPER          # where REPORT.md goes
RAW = PAPER / ".cache" / "raw"
UTC = dt.timezone.utc
SERIES = "KXNCAAWBGAME"
ESPN_PATH = "basketball/womens-college-basketball"
RELEASE = ("https://github.com/sportsdataverse/sportsdataverse-data/releases/download/"
           "espn_womens_college_basketball_schedules/wbb_schedule_{}.parquet")
FIRST_SEASON = 2003
START = pd.Timestamp("2026-12-01T00:00:00Z")      # rules apply to tip-offs from here on

# ---- rule constants (RULES-2026-11-30.md and RULES-2026-11-30-v2.md; never change a
# rule, add a new one)
MODEL_VERSIONS = ["v1", "v2"]
LIVE_HALF_WIDTH = 1.0            # live decision when tip is hours +/- 1 away
MAX_SPREAD = 0.10
TAKER = 0.07
MIN_EDGE = 0.015
MIN_COST = 1 / 3.5
KELLY, CAP, BANK = 0.25, 0.01, 10_000.0
GAP_SLOPE, GAP_MIN_ECLV = 0.4, 0.01      # v1 GAP rule (logit scale)
LG_SHARE, LG_MARGIN = 0.5, 0.01          # v2 large-gap rule (probability scale)
SETTLE_AFTER_H = 3.0
STALE_LOOKBACK_H = 3.0
# (name, model, hours before tip, venue, kind)
RULES = [
    ("R24-K", "v1", 24, "kalshi", "edge"), ("GAP24-K", "v1", 24, "kalshi", "gap"),
    ("R24-N", "v1", 24, "novig", "edge"), ("GAP24-N", "v1", 24, "novig", "gap"),
    ("R24-K", "v2", 24, "kalshi", "edge"), ("LG24-K", "v2", 24, "kalshi", "lg"),
    ("R24-N", "v2", 24, "novig", "edge"), ("LG24-N", "v2", 24, "novig", "lg"),
    ("LG12-K", "v2", 12, "kalshi", "lg"),
]
HOURS = sorted({r[2] for r in RULES}, reverse=True)          # decision points: 24, 12


def hours_for(model: str, venue: str | None = None) -> list[int]:
    return sorted({r[2] for r in RULES if r[1] == model and (venue is None or r[3] == venue)}, reverse=True)


GAME_F = ["event_ticker", "game_id", "tip", "home", "away", "home_ticker", "away_ticker",
          "target", "match_score", "registered_at"]
DEC_F = ["game_id", "event_ticker", "model", "hours", "tip", "decided_at", "logged_at", "source",
         "status", "p_home", "h_bid", "h_ask", "a_bid", "a_ask", "h_ask_size", "a_ask_size",
         "volume"]
BET_F = ["rule", "model", "hours", "game_id", "event_ticker", "tip", "decided_at", "logged_at",
         "source", "side", "team", "p", "price", "cost", "mid", "spread", "edge", "exp_clv", "stake",
         "contracts", "depth", "fillable"]
KQ_F = ["game_id", "event_ticker", "tip"] + \
    [f"dec{h}_{c}" for h in (24, 12) for c in ("ts", "h_bid", "h_ask")] + \
    ["close_ts", "close_h_bid", "close_h_ask", "fetched_at"]


# ---------------------------------------------------------------- small helpers
def iso(t) -> str:
    return pd.Timestamp(t).tz_convert(UTC).strftime("%Y-%m-%dT%H:%M:%SZ")


def fee(p):
    return TAKER * p * (1 - p)


def lg(p):
    p = min(max(p, 1e-4), 1 - 1e-4)
    return math.log(p / (1 - p))


def sg(x):
    return 1 / (1 + math.exp(-x))


def read(name: str, fields: list[str]) -> pd.DataFrame:
    p = LOG / name
    if not p.exists():
        return pd.DataFrame(columns=fields)
    return pd.read_csv(p, dtype={"game_id": "Int64"})


def append(name: str, fields: list[str], rows: list[dict]):
    fs._append(LOG / name, fields, rows)


def season_of(t: pd.Timestamp) -> int:
    return t.year + 1 if t.month >= 7 else t.year


# ---------------------------------------------------------------- data
def fetch_file(url: str, dest: Path, tries: int = 4):
    """Download with retries (GitHub release links sometimes fail with an expired
    token). If every try fails, keep the cached copy when there is one."""
    import time
    for i in range(tries):
        try:
            tmp = dest.with_suffix(dest.suffix + ".part")
            urllib.request.urlretrieve(url, tmp)
            tmp.replace(dest)
            return
        except Exception as e:
            print(f"  download failed ({i + 1}/{tries}) {dest.name}: {e}")
            time.sleep(5 * (i + 1))
    if not dest.exists():
        raise RuntimeError(f"could not download {dest.name}")
    print(f"  using cached {dest.name}")


def download_results(now: pd.Timestamp):
    RAW.mkdir(parents=True, exist_ok=True)
    cur = season_of(now)
    for y in range(FIRST_SEASON, cur + 1):
        dest = RAW / f"wbb_schedule_{y}.parquet"
        if dest.exists() and y < cur:
            continue
        fetch_file(RELEASE.format(y), dest)


def espn_days(days: list[dt.date]) -> pd.DataFrame:
    """ESPN scoreboard with status and scores; also primes backfill_kalshi's match cache."""
    rows = []
    for day in days:
        k = day.strftime("%Y%m%d")
        j = fs._get(f"{fs.ESPN}/{ESPN_PATH}/scoreboard", {"dates": k, "groups": 50, "limit": 500}, pause=0.2)
        games = []
        for e in j.get("events", []):
            c = e["competitions"][0]
            t = {x["homeAway"]: x for x in c.get("competitors", [])}
            if "home" not in t or "away" not in t:
                continue
            games.append({"id": e["id"], "start": e["date"], "home": t["home"]["team"],
                          "away": t["away"]["team"], "home_score": t["home"].get("score"),
                          "away_score": t["away"].get("score")})
            rows.append({"game_id": int(e["id"]), "start": e["date"],
                         "status": c.get("status", {}).get("type", {}).get("name", ""),
                         "home_score": t["home"].get("score"), "away_score": t["away"].get("score"),
                         "home": t["home"]["team"].get("displayName", ""),
                         "away": t["away"]["team"].get("displayName", "")})
        bk._espn_cache[k] = games
    return pd.DataFrame(rows).drop_duplicates("game_id", keep="last") if rows else \
        pd.DataFrame(columns=["game_id", "start", "status", "home_score", "away_score", "home", "away"])


def load_model(version: str):
    path = PAPER / "models" / version / "predict.py"
    spec = importlib.util.spec_from_file_location(f"paper_model_{version}", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def stale(pred: pd.DataFrame, gid: int, decided_at: pd.Timestamp) -> bool:
    """True if either team has another game that may not be in the ratings at decision
    time: one that started within 3 hours before the decision or between the decision
    and this tip, or an earlier one (last 3 days) still without a final score."""
    row = pred[pred.game_id == gid]
    if row.empty:
        return True
    r = row.iloc[0]
    teams = {r.home_id, r.away_id}
    o = pred[(pred.game_id != gid) & (pred.home_id.isin(teams) | pred.away_id.isin(teams))]
    o = o[~o.status.isin(["STATUS_CANCELED", "STATUS_POSTPONED"])]
    near = o[(o.start > decided_at - pd.Timedelta(hours=STALE_LOOKBACK_H)) & (o.start < r.start)]
    unfinished = o[(o.start <= decided_at) & (o.start > decided_at - pd.Timedelta(days=3)) & ~o.completed]
    return bool(len(near) or len(unfinished))


# ---------------------------------------------------------------- Kalshi
def kalshi_open_events() -> list[dict]:
    out, cursor = [], None
    while True:
        p = {"series_ticker": SERIES, "status": "open", "limit": 200, "with_nested_markets": "true"}
        if cursor:
            p["cursor"] = cursor
        j = fs._get(f"{fs.KALSHI}/events", p)
        out.extend(j.get("events", []))
        cursor = j.get("cursor")
        if not cursor:
            return out


def kalshi_recent_settled(now) -> list[dict]:
    """Games settled in the last 3 days, as event dicts, so games that opened and
    finished between runs (or before the workflow existed) still get registered."""
    ev: dict[str, dict] = {}
    cursor = None
    while True:
        p = {"series_ticker": SERIES, "status": "settled", "limit": 1000,
             "min_close_ts": int((now - pd.Timedelta(days=3)).timestamp())}
        if cursor:
            p["cursor"] = cursor
        j = fs._get(f"{fs.KALSHI}/markets", p)
        for m in j.get("markets", []):
            ev.setdefault(m["event_ticker"], {"event_ticker": m["event_ticker"], "markets": []})["markets"].append(m)
        cursor = j.get("cursor")
        if not cursor or not j.get("markets"):
            return list(ev.values())


def _f(v):
    try:
        v = float(v)
    except (TypeError, ValueError):
        return math.nan
    return v


def live_quote(ev: dict, home_ticker: str, away_ticker: str) -> dict:
    ms = {m["ticker"]: m for m in ev.get("markets", [])}
    h, a = ms.get(home_ticker, {}), ms.get(away_ticker, {})
    g = lambda m, *k: _f(fs._pick(m, *k))
    hb, ha = g(h, "yes_bid_dollars", "yes_bid"), g(h, "yes_ask_dollars", "yes_ask")
    ab, aa = g(a, "yes_bid_dollars", "yes_bid"), g(a, "yes_ask_dollars", "yes_ask")
    hbs, has_ = g(h, "yes_bid_size_fp", "yes_bid_size"), g(h, "yes_ask_size_fp", "yes_ask_size")
    abs_, aas = g(a, "yes_bid_size_fp", "yes_bid_size"), g(a, "yes_ask_size_fp", "yes_ask_size")
    ok = lambda x: 0 < x < 1
    # price to back home: home YES at its ask, or sell away YES at its bid (= 1 - bid)
    h_opts = [(ha, has_)] if ok(ha) else []
    if ok(ab):
        h_opts.append((1 - ab, abs_))
    a_opts = [(aa, aas)] if ok(aa) else []
    if ok(hb):
        a_opts.append((1 - hb, hbs))
    q = {"h_ask": math.nan, "a_ask": math.nan, "h_ask_size": math.nan, "a_ask_size": math.nan}
    if h_opts:
        px = min(p for p, _ in h_opts)
        q["h_ask"], q["h_ask_size"] = px, sum(s for p, s in h_opts if abs(p - px) < 1e-9 and s == s)
    if a_opts:
        px = min(p for p, _ in a_opts)
        q["a_ask"], q["a_ask_size"] = px, sum(s for p, s in a_opts if abs(p - px) < 1e-9 and s == s)
    q["h_bid"], q["a_bid"] = 1 - q["a_ask"], 1 - q["h_ask"]
    q["volume"] = sum(_f(fs._pick(m, "volume_fp", "volume")) or 0 for m in (h, a) if m)
    return q


def valid(q: dict) -> bool:
    sp = q["h_ask"] - q["h_bid"]
    return sp == sp and 1e-9 < sp <= MAX_SPREAD


def candle_quotes(ticker_h: str, ticker_a: str, t0, t1, fetch=None) -> pd.DataFrame:
    """Combined home bid/ask per minute from both markets' 1-minute candles."""
    fetch = fetch or bk.candles
    sides = {}
    for side, t in (("home", ticker_h), ("away", ticker_a)):
        cs = fetch(t, t0.to_pydatetime(), t1.to_pydatetime()) if t else []
        if cs:
            sides[side] = pd.DataFrame({
                "ts": pd.to_datetime([c["end_period_ts"] for c in cs], unit="s", utc=True),
                f"{side}_bid": [bk._px(c, "yes_bid") for c in cs],
                f"{side}_ask": [bk._px(c, "yes_ask") for c in cs]}).set_index("ts")
    if not sides:
        return pd.DataFrame(columns=["ts", "h_bid", "h_ask"])
    d = pd.concat(sides.values(), axis=1).sort_index().ffill()
    for c in ("home_bid", "home_ask", "away_bid", "away_ask"):
        if c not in d:
            d[c] = np.nan
    d = d.astype(float)
    d["h_ask"] = np.fmin(d.home_ask, 1 - d.away_bid)
    d["h_bid"] = np.fmax(d.home_bid, 1 - d.away_ask)
    return d.reset_index()[["ts", "h_bid", "h_ask"]]


def last_valid(d: pd.DataFrame, at) -> dict | None:
    sp = d.h_ask - d.h_bid
    ok = d[(sp > 1e-9) & (sp <= MAX_SPREAD) & (d.ts <= at)]
    if ok.empty:
        return None
    r = ok.iloc[-1]
    return {"ts": r.ts, "h_bid": float(r.h_bid), "h_ask": float(r.h_ask)}


# ---------------------------------------------------------------- rules
def stake(p: float, cost: float) -> float:
    d = 1 / cost
    return round(min(KELLY * max(p * d - 1, 0) / (d - 1), CAP) * BANK, 2)


def rule_bets(venue: str, model: str, hours: int, p_home: float, q: dict, fee_on: bool) -> dict[str, dict]:
    """Bets from one venue quote for the rules of (venue, model, hours) that fire.
    q has h_ask, a_ask, h_mid (and optional h_ask_size / a_ask_size)."""
    cands = []
    for side in ("home", "away"):
        ask = q["h_ask"] if side == "home" else q["a_ask"]
        if not (ask == ask and 0 < ask < 1):
            continue
        p = p_home if side == "home" else 1 - p_home
        mid = q["h_mid"] if side == "home" else 1 - q["h_mid"]
        cost = ask + (fee(ask) if fee_on else 0.0)
        spread = q["h_ask"] + q["a_ask"] - 1   # Kalshi: ask - bid; Novig: overround
        cands.append(dict(side=side, p=p, price=ask, cost=cost, mid=mid, spread=spread, edge=p / cost - 1,
                          exp_clv=sg(lg(mid) + GAP_SLOPE * (lg(p) - lg(mid))) / cost - 1,
                          lg_gap=mid + LG_SHARE * (p - mid) - cost,
                          depth=q.get(f"{side[0]}_ask_size", math.nan)))
    out = {}
    for name, m, h, v, kind in RULES:
        if (m, h, v) != (model, hours, venue):
            continue
        if kind in ("edge", "gap"):
            ok = [c for c in cands if c["edge"] >= MIN_EDGE and c["cost"] >= MIN_COST]
            best = max(ok, key=lambda c: c["edge"]) if ok else None
            if best and kind == "gap" and best["exp_clv"] < GAP_MIN_ECLV:
                best = None
        else:  # "lg": expected close >= cost + 1 cent
            ok = [c for c in cands if c["lg_gap"] >= LG_MARGIN and c["cost"] >= MIN_COST]
            best = max(ok, key=lambda c: c["lg_gap"]) if ok else None
        if best is None:
            continue
        b = dict(best)
        b["stake"] = stake(b["p"], b["cost"])
        b["contracts"] = math.ceil(b["stake"] / b["cost"]) if b["stake"] > 0 else 0
        b["fillable"] = "" if b["depth"] != b["depth"] else bool(b["depth"] >= b["contracts"])
        out[name] = b
    return out


def bet_rows(bets: dict, model: str, base: dict, home: str, away: str) -> list[dict]:
    rows = []
    for name, b in bets.items():
        r = dict(base, rule=f"{name}@{model}", model=model, team=home if b["side"] == "home" else away)
        for k in ("side", "p", "price", "cost", "mid", "spread", "edge", "exp_clv", "stake", "contracts",
                  "depth", "fillable"):
            v = b[k]
            r[k] = round(v, 5) if isinstance(v, float) and v == v else ("" if isinstance(v, float) else v)
        rows.append(r)
    return rows


def register(events: list[dict], pred: pd.DataFrame, now) -> int:
    games = read("games.csv", GAME_F)
    have = set(games.event_ticker)
    tgt = dict(zip(pred.game_id, pred.target))
    rows = []
    for ev in events:
        t = ev.get("event_ticker", "")
        d = bk.ticker_date(t)
        if t in have or d is None or not (now.date() - dt.timedelta(days=3) <= d <= now.date() + dt.timedelta(days=3)):
            continue
        ms = ev.get("markets", [])
        names = [m.get("yes_sub_title") or m.get("title", "") for m in ms]
        g, score = bk.match_espn(t, names)
        if g is None or len(ms) != 2:
            continue
        home, away = g["home"].get("displayName", ""), g["away"].get("displayName", "")
        tick = {}
        for m, n in zip(ms, names):
            side = "home" if bk._sim(n, g["home"]) >= bk._sim(n, g["away"]) else "away"
            tick[side] = m["ticker"]
        if len(tick) != 2:
            continue
        gid = int(g["id"])
        rows.append({"event_ticker": t, "game_id": gid, "tip": iso(pd.Timestamp(g["start"])),
                     "home": home, "away": away, "home_ticker": tick["home"],
                     "away_ticker": tick["away"], "target": bool(tgt.get(gid, False)),
                     "match_score": round(score, 3), "registered_at": iso(now)})
    append("games.csv", GAME_F, rows)
    return len(rows)


def current_tips(games: pd.DataFrame, espn: pd.DataFrame, pred: pd.DataFrame) -> pd.Series:
    """Latest known tip-off per game id: live ESPN, else the model's data, else registry."""
    tip = pd.to_datetime(games.set_index("game_id").tip, utc=True)
    tip = tip[~tip.index.duplicated(keep="last")]
    p = pred.set_index("game_id").start
    e = pd.to_datetime(espn.set_index("game_id").start, utc=True) if len(espn) else pd.Series(dtype="datetime64[ns, UTC]")
    for gid in tip.index:
        if gid in e.index:
            tip[gid] = e[gid]
        elif gid in p.index:
            tip[gid] = p[gid]
    return tip


def decide_live(events, preds: dict, games, tips, now) -> int:
    decs = read("decisions.csv", DEC_F)
    done = set(zip(decs.game_id.astype("Int64"), decs.model, decs.hours))
    evs = {e["event_ticker"]: e for e in events}
    n = 0
    for _, g in games[games.target.astype(str) == "True"].iterrows():
        gid = int(g.game_id)
        tip = tips.get(gid)
        if tip is None or tip < START or g.event_ticker not in evs:
            continue
        to_tip = (tip - now).total_seconds() / 3600
        for hours in HOURS:
            if not (hours - LIVE_HALF_WIDTH <= to_tip < hours + LIVE_HALF_WIDTH):
                continue
            q = live_quote(evs[g.event_ticker], g.home_ticker, g.away_ticker)
            for model, pred in preds.items():
                if hours not in hours_for(model, "kalshi") or (gid, model, hours) in done:
                    continue
                pr = pred[pred.game_id == gid]
                base = {"game_id": gid, "event_ticker": g.event_ticker, "model": model, "hours": hours,
                        "tip": iso(tip), "decided_at": iso(now), "logged_at": iso(now), "source": "live"}
                dec = dict(base, **{k: (round(q[k], 4) if q[k] == q[k] else "") for k in
                                    ("h_bid", "h_ask", "a_bid", "a_ask", "h_ask_size", "a_ask_size", "volume")})
                if pr.empty:
                    dec["status"] = "not_in_ratings_data"
                elif stale(pred, gid, now):
                    dec["status"] = "stale_ratings"
                elif not valid(q):
                    dec["status"] = "no_valid_quote"
                else:
                    dec["status"] = "ok"
                if not pr.empty:
                    dec["p_home"] = round(float(pr.p_home.iloc[0]), 5)
                append("decisions.csv", DEC_F, [dec])
                n += 1
                if dec["status"] == "ok":
                    q2 = dict(q, h_mid=(q["h_bid"] + q["h_ask"]) / 2)
                    bets = rule_bets("kalshi", model, hours, float(pr.p_home.iloc[0]), q2, fee_on=True)
                    append("bets.csv", BET_F, bet_rows(bets, model, base, g.home, g.away))
    return n


def settle_kalshi(preds: dict, games, tips, now, fetch=None) -> int:
    """Pull decision (24h, 12h) and closing quotes from Kalshi history for finished games;
    rebuild any missing decision from that history."""
    kq = read("kalshi_quotes.csv", KQ_F)
    have = set(kq.event_ticker)
    decs = read("decisions.csv", DEC_F)
    done = set(zip(decs.game_id.astype("Int64"), decs.model, decs.hours))
    n = 0
    for _, g in games[games.target.astype(str) == "True"].iterrows():
        gid = int(g.game_id)
        tip = tips.get(gid)
        if tip is None or tip < START or g.event_ticker in have or now < tip + pd.Timedelta(hours=SETTLE_AFTER_H):
            continue
        try:
            d1 = candle_quotes(g.home_ticker, g.away_ticker, tip - pd.Timedelta(days=3),
                               tip - pd.Timedelta(hours=min(HOURS)), fetch)
            d2 = candle_quotes(g.home_ticker, g.away_ticker, tip - pd.Timedelta(hours=3), tip, fetch)
        except Exception as e:  # network trouble: try again next run
            print(f"  candles failed for {g.event_ticker}: {e}")
            continue
        dq = {h: last_valid(d1, tip - pd.Timedelta(hours=h)) for h in (24, 12)}
        cq = last_valid(d2, tip)
        row = {"game_id": gid, "event_ticker": g.event_ticker, "tip": iso(tip),
               "close_ts": iso(cq["ts"]) if cq else "", "close_h_bid": cq["h_bid"] if cq else "",
               "close_h_ask": cq["h_ask"] if cq else "", "fetched_at": iso(now)}
        for h, x in dq.items():
            row.update({f"dec{h}_ts": iso(x["ts"]) if x else "", f"dec{h}_h_bid": x["h_bid"] if x else "",
                        f"dec{h}_h_ask": x["h_ask"] if x else ""})
        append("kalshi_quotes.csv", KQ_F, [row])
        n += 1
        for model, pred in preds.items():
            pr = pred[pred.game_id == gid]
            for hours in hours_for(model, "kalshi"):
                if (gid, model, hours) in done:
                    continue
                x = dq[hours]
                dec_at = tip - pd.Timedelta(hours=hours)
                base = {"game_id": gid, "event_ticker": g.event_ticker, "model": model, "hours": hours,
                        "tip": iso(tip), "decided_at": iso(x["ts"]) if x else iso(dec_at),
                        "logged_at": iso(now), "source": "history"}
                dec = dict(base)
                if x:
                    dec.update(h_bid=x["h_bid"], h_ask=x["h_ask"], a_bid=round(1 - x["h_ask"], 4),
                               a_ask=round(1 - x["h_bid"], 4))
                if pr.empty:
                    dec["status"] = "not_in_ratings_data"
                elif stale(pred, gid, dec_at):
                    dec["status"] = "stale_ratings"
                elif not x:
                    dec["status"] = "no_valid_quote"
                else:
                    dec["status"] = "ok"
                if not pr.empty:
                    dec["p_home"] = round(float(pr.p_home.iloc[0]), 5)
                append("decisions.csv", DEC_F, [dec])
                if dec["status"] == "ok":
                    q = {"h_ask": x["h_ask"], "a_ask": 1 - x["h_bid"], "h_mid": (x["h_bid"] + x["h_ask"]) / 2}
                    bets = rule_bets("kalshi", model, hours, float(pr.p_home.iloc[0]), q, fee_on=True)
                    append("bets.csv", BET_F, bet_rows(bets, model, base, g.home, g.away))
    return n


def _norm(s):
    return bk._norm(str(s))


def _name_sim(a, b):
    a, b = _norm(a), _norm(b)
    if not a or not b:
        return 0.0
    if a == b or a.startswith(b + " ") or b.startswith(a + " "):
        return 1.0
    return SequenceMatcher(None, a, b).ratio()


def oddspapi_prices(games: pd.DataFrame, tips: pd.Series) -> pd.DataFrame:
    """OddsPapi history rows matched to registered games, with side = home/away by ESPN."""
    files = sorted((ROOT / "data" / "odds" / "oddspapi_wncaab").glob("*.csv"))
    if not files:
        return pd.DataFrame()
    o = pd.concat([pd.read_csv(f) for f in files], ignore_index=True)
    o = o[o.bookmaker.isin(["novig.us", "polymarket.us"])]
    if o.empty:
        return pd.DataFrame()
    o["ts"] = pd.to_datetime(o.book_last_update, utc=True, errors="coerce")
    o["ct"] = pd.to_datetime(o.commence_time, utc=True, errors="coerce")
    g = games.drop_duplicates("game_id", keep="last").copy()
    g["tipx"] = g.game_id.map(tips)
    out = []
    for eid, fx in o.groupby("event_id"):
        ct = fx.ct.iloc[0]
        cand = g[(g.tipx - ct).abs() <= pd.Timedelta(hours=6)]
        best, bs = None, 0.0
        names = list(fx.outcome.unique())
        if len(names) != 2:
            continue
        for _, r in cand.iterrows():
            s1 = min(_name_sim(names[0], r.home), _name_sim(names[1], r.away))
            s2 = min(_name_sim(names[0], r.away), _name_sim(names[1], r.home))
            s = max(s1, s2)
            if s > bs:
                best, bs = (r, s1 >= s2), s
        if best is None or bs < 0.8:
            continue
        r, first_is_home = best
        side_of = {names[0]: "home" if first_is_home else "away", names[1]: "away" if first_is_home else "home"}
        f = fx.assign(game_id=int(r.game_id), side=fx.outcome.map(side_of))
        out.append(f[["game_id", "bookmaker", "side", "price", "ts"]])
    return pd.concat(out, ignore_index=True) if out else pd.DataFrame()


def venue_quote(op: pd.DataFrame, gid: int, book: str, at) -> dict | None:
    """Back prices for both sides at `at` (last quote at or before), as probabilities."""
    x = op[(op.game_id == gid) & (op.bookmaker == book) & (op.ts <= at)]
    if x.empty:
        return None
    last = x.sort_values("ts").groupby("side").tail(1).set_index("side").price
    if "home" not in last or "away" not in last or last.home <= 1 or last.away <= 1:
        return None
    ih, ia = 1 / last.home, 1 / last.away
    return {"h_ask": ih, "a_ask": ia, "h_mid": (ih + 1 - ia) / 2}


def decide_novig(preds: dict, games, tips, op: pd.DataFrame, now) -> int:
    if op.empty:
        return 0
    decs = read("decisions.csv", DEC_F)
    src = decs.source.astype(str)
    nov_done = set(zip(decs[src == "novig_history"].game_id.astype("Int64"),
                       decs[src == "novig_history"].model, decs[src == "novig_history"].hours))
    k_dec = decs[src.isin(["live", "history"])].drop_duplicates(["game_id", "model", "hours"])
    k_at = {(int(r.game_id), r.model, int(r.hours)): pd.Timestamp(r.decided_at) for _, r in k_dec.iterrows()}
    n = 0
    have_games = set(op.game_id)
    for _, g in games[games.target.astype(str) == "True"].iterrows():
        gid = int(g.game_id)
        tip = tips.get(gid)
        if tip is None or tip < START or gid not in have_games or now < tip + pd.Timedelta(hours=SETTLE_AFTER_H):
            continue
        for model, pred in preds.items():
            pr = pred[pred.game_id == gid]
            for hours in hours_for(model, "novig"):
                if (gid, model, hours) in nov_done:
                    continue
                # same moment as the Kalshi decision for this game, else exactly `hours` before tip
                at = k_at.get((gid, model, hours), tip - pd.Timedelta(hours=hours))
                q = venue_quote(op, gid, "novig.us", at)
                base = {"game_id": gid, "event_ticker": g.event_ticker, "model": model, "hours": hours,
                        "tip": iso(tip), "decided_at": iso(at), "logged_at": iso(now), "source": "novig_history"}
                dec = dict(base)
                if q:
                    dec.update(h_ask=round(q["h_ask"], 4), a_ask=round(q["a_ask"], 4))
                if pr.empty:
                    dec["status"] = "not_in_ratings_data"
                elif stale(pred, gid, tip - pd.Timedelta(hours=hours)):
                    dec["status"] = "stale_ratings"
                elif not q:
                    dec["status"] = "no_novig_quote"
                else:
                    dec["status"] = "ok"
                if not pr.empty:
                    dec["p_home"] = round(float(pr.p_home.iloc[0]), 5)
                append("decisions.csv", DEC_F, [dec])
                n += 1
                if dec["status"] == "ok":
                    b = rule_bets("novig", model, hours, float(pr.p_home.iloc[0]), q, fee_on=False)
                    append("bets.csv", BET_F, bet_rows(b, model, base, g.home, g.away))
    return n


def tstat(x):
    x = pd.Series(x).dropna()
    return float(x.mean() / (x.std(ddof=1) / math.sqrt(len(x)))) if len(x) > 2 and x.std(ddof=1) > 0 else math.nan


def build_settled(preds: dict, espn: pd.DataFrame, games, tips, op) -> pd.DataFrame:
    bets = read("bets.csv", BET_F)
    if bets.empty:
        return pd.DataFrame()
    kq = read("kalshi_quotes.csv", KQ_F).drop_duplicates("game_id", keep="last").set_index("game_id")
    # results: the model's data (patched with live ESPN) for any version
    res = {}
    for pred in preds.values():
        for gid, hw in zip(pred.game_id, pred.home_win):
            if hw == hw:
                res[int(gid)] = hw
    out = []
    for _, b in bets.iterrows():
        gid = int(b.game_id)
        tip = pd.Timestamp(b.tip)
        r = b.to_dict()
        closes = {}
        if gid in kq.index and kq.loc[gid, "close_h_bid"] == kq.loc[gid, "close_h_bid"]:
            closes["kalshi"] = (float(kq.loc[gid, "close_h_bid"]) + float(kq.loc[gid, "close_h_ask"])) / 2
        if op is not None and len(op):
            for book, nm in (("novig.us", "novig"), ("polymarket.us", "polymarket_us")):
                q = venue_quote(op, gid, book, tip)
                if q:
                    closes[nm] = q["h_mid"]
        home = b.side == "home"
        for nm, v in closes.items():
            r[f"close_{nm}"] = round(v if home else 1 - v, 4)
        if closes:
            bench = sum(closes.values()) / len(closes)
            r["close_bench"] = round(bench if home else 1 - bench, 4)
            r["bench_venues"] = "+".join(sorted(closes))
            r["clv"] = round(r["close_bench"] / b.cost - 1, 5)
        if "kalshi" in closes:
            r["clv_kalshi_close"] = round(r["close_kalshi"] / b.cost - 1, 5)
        if gid in res:
            won = res[gid] if home else 1 - res[gid]
            r["won"] = int(won)
            r["profit"] = round(b.stake * (1 / b.cost - 1) if won else -b.stake, 2)
        out.append(r)
    return pd.DataFrame(out)


def line_move(preds: dict) -> dict:
    kq = read("kalshi_quotes.csv", KQ_F)
    out = {}
    for model, pred in preds.items():
        for h in hours_for(model):
            k = kq.dropna(subset=[f"dec{h}_h_bid", "close_h_bid"])
            m = k.merge(pred[["game_id", "p_home"]], on="game_id")
            key = f"{model} at {h}h"
            if len(m) < 10:
                out[key] = {"games": len(m)}
                continue
            mid = (m[f"dec{h}_h_bid"] + m[f"dec{h}_h_ask"]) / 2
            cl = (m.close_h_bid + m.close_h_ask) / 2
            y = cl.map(lg) - mid.map(lg)
            x = m.p_home.map(lg) - mid.map(lg)
            X = np.column_stack([np.ones(len(x)), x])
            beta, *_ = np.linalg.lstsq(X, y, rcond=None)
            e = (y - X @ beta).to_numpy()
            XtXi = np.linalg.inv(X.T @ X)
            V = XtXi @ (X.T * e ** 2) @ X @ XtXi * len(x) / (len(x) - 2)   # HC1
            out[key] = {"games": int(len(m)), "slope": float(beta[1]), "t": float(beta[1] / math.sqrt(V[1, 1])),
                        "moved_toward_model": float(((y * x) > 0).mean())}
    return out


def verdict(n, clv, t):
    if n < 150:
        return "interim"
    return "PASS" if clv > 0 and t > 2 else ("inconclusive" if clv > 0 else "FAIL")


def write_report(s: pd.DataFrame, lm: dict, now):
    decs = read("decisions.csv", DEC_F)
    lines = [f"# Paper trading report, NCAA women's basketball", "",
             f"Updated {now:%Y-%m-%d %H:%M} UTC. Rules: [v1](RULES-2026-11-30.md), [v2](RULES-2026-11-30-v2.md). "
             "Paper bankroll $10,000 per rule, not compounded. Interim numbers are informational; "
             "a rule's verdict comes at 150 settled bets or season end.", "",
             "## Tally per rule", "",
             "| Rule | Bets | Settled | Staked | Profit | Return | Mean CLV (after fees) | t | Beat close | CLV vs Kalshi close | Fillable at ask | Verdict |",
             "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for rule in [f"{r[0]}@{r[1]}" for r in RULES if r[1] in MODEL_VERSIONS]:
        x = s[s.rule == rule] if len(s) else pd.DataFrame()
        if x.empty:
            lines.append(f"| {rule} | 0 | 0 | | | | | | | | | waiting |")
            continue
        st = x.dropna(subset=["profit"]) if "profit" in x else x.iloc[0:0]
        c = x.clv.dropna() if "clv" in x else pd.Series(dtype=float)
        ck = x.clv_kalshi_close.dropna() if "clv_kalshi_close" in x else pd.Series(dtype=float)
        fl = x.fillable.astype(str)
        fl = fl[fl.isin(["True", "False"])]
        staked = st.stake.sum()
        lines.append(" | ".join([
            f"| {rule}", str(len(x)), str(len(st)), f"${staked:,.0f}", f"${st.profit.sum():,.0f}" if len(st) else "",
            f"{st.profit.sum() / staked:+.1%}" if staked else "", f"{c.mean():+.2%}" if len(c) else "",
            f"{tstat(c):.2f}" if len(c) > 2 else "", f"{(c > 0).mean():.0%}" if len(c) else "",
            f"{ck.mean():+.2%}" if len(ck) else "", f"{(fl == 'True').mean():.0%} of {len(fl)}" if len(fl) else "",
            verdict(len(c), c.mean() if len(c) else 0, tstat(c)) + " |"]))
    if len(s) and "clv" in s:
        lines += ["", "## Kalshi rules with the stake capped at the size shown at the ask (live decisions only)", "",
                  "Stake = min(rule stake, contracts shown at the ask x cost). History-rebuilt decisions have no "
                  "depth and are left out. Informational: the rules and the tally above are unchanged.", "",
                  "| Rule | Live bets settled | Full staked | Capped staked | Capped profit | Capped return | "
                  "CLV, dollar-weighted (capped) |", "|---|---|---|---|---|---|---|"]
        k = s[s.rule.str.contains("-K@") & s.clv.notna() & (s.source == "live")]
        k = k[pd.to_numeric(k.depth, errors="coerce").notna()] if len(k) else k
        for rule in [f"{r[0]}@{r[1]}" for r in RULES if r[3] == "kalshi" and r[1] in MODEL_VERSIONS]:
            x = k[k.rule == rule] if len(k) else k
            x = x[x.profit.notna()] if len(x) else x
            if x.empty:
                lines.append(f"| {rule} | 0 | | | | | |")
                continue
            cap = np.minimum(x.stake, pd.to_numeric(x.depth) * x.cost)
            prof = np.where(x.won > 0.5, cap * (1 / x.cost - 1), -cap)
            cs = cap.sum()
            lines.append(f"| {rule} | {len(x)} | ${x.stake.sum():,.0f} | ${cs:,.2f} | ${prof.sum():,.2f} | "
                         + (f"{prof.sum() / cs:+.1%} | {(cap * x.clv).sum() / cs:+.2%} |" if cs > 0 else " | |"))
        lines += ["", "## Kalshi rules split by spread at the decision (tight = 2 cents or less)", "",
                  "| Rule | Tight: bets, CLV, t | Wide: bets, CLV, t |", "|---|---|---|"]
        k = s[s.rule.str.contains("-K@") & s.clv.notna()]
        for rule, x in k.groupby("rule", sort=False):
            cells = []
            for part in (x[x.spread <= 0.0201], x[x.spread > 0.0201]):
                t = tstat(part.clv)
                cells.append(f"{len(part)}, {part.clv.mean():+.2%}, t {t:.2f}" if len(part) > 2 else f"{len(part)}")
            lines.append(f"| {rule} | {cells[0]} | {cells[1]} |")
    lines += ["", "## Is the market still moving toward the model? (all target games with a Kalshi quote at the decision point)", ""]
    for m, v in lm.items():
        if "slope" in v:
            lines.append(f"- {m}: {v['games']} games, slope {v['slope']:.2f} (t {v['t']:.1f}), "
                         f"price moved toward the model in {v['moved_toward_model']:.0%}. "
                         "Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.")
        else:
            lines.append(f"- {m}: {v['games']} games so far (need 10).")
    if len(decs):
        lines += ["", "## Decisions logged", "", "| Model | Hours | Source | Status | Games |", "|---|---|---|---|---|"]
        for (mdl, hrs, src, stt), n in decs.groupby(["model", "hours", "source", "status"]).size().items():
            lines.append(f"| {mdl} | {hrs}h | {src} | {stt} | {n} |")
    lines += ["", "Columns and method: `paper/README.md`. Raw logs: `paper/log/`."]
    (PAPER_OUT / "REPORT.md").write_text("\n".join(lines) + "\n")


# ---------------------------------------------------------------- main
def run(offline: bool = False):
    now = pd.Timestamp.now(tz=UTC)
    LOG.mkdir(parents=True, exist_ok=True)
    PAPER_OUT.mkdir(parents=True, exist_ok=True)
    espn = pd.DataFrame(columns=["game_id", "start", "status", "home_score", "away_score"])
    events = []
    if not offline:
        download_results(now)
        espn = espn_days([(now + pd.Timedelta(days=d)).date() for d in range(-3, 3)])
        events = kalshi_open_events()
    preds = {}
    for v in MODEL_VERSIONS:
        try:
            mod = load_model(v)
            if hasattr(mod, "prepare") and not offline:
                mod.prepare(RAW.parent, now, fetch_file)
            elif hasattr(mod, "prepare"):
                mod._cache["dir"] = RAW.parent / "v2root"
            preds[v] = mod.predict(RAW, espn)
        except Exception as e:   # one model failing must not stop the others
            print(f"MODEL {v} FAILED this run: {e!r}")
    if not preds:
        raise RuntimeError("no model produced predictions")
    pred0 = next(iter(preds.values()))
    if not offline:
        print("registered", register(events + kalshi_recent_settled(now), pred0, now))
    games = read("games.csv", GAME_F)
    tips = current_tips(games, espn, pred0) if len(games) else pd.Series(dtype=object)
    if not offline:
        print("live decisions", decide_live(events, preds, games, tips, now))
        print("settled (kalshi)", settle_kalshi(preds, games, tips, now))
    op = oddspapi_prices(games, tips) if len(games) else pd.DataFrame()
    if not offline:
        print("novig decisions", decide_novig(preds, games, tips, op, now))
    s = build_settled(preds, espn, games, tips, op)
    if len(s):
        s.to_csv(LOG / "settled.csv", index=False)
    write_report(s, line_move(preds), now)
    print((PAPER_OUT / "REPORT.md").read_text())


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=["run", "report"])
    ap.add_argument("--test", action="store_true",
                    help="write logs and report to paper/.cache/test instead (for trial runs)")
    a = ap.parse_args()
    if a.test:
        LOG = PAPER / ".cache" / "test" / "log"
        PAPER_OUT = PAPER / ".cache" / "test"
    run(offline=a.cmd == "report")
