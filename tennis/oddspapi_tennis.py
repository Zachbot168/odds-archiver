#!/usr/bin/env python3
"""OddsPapi tennis: fixture lists and Pinnacle/Kalshi price history (thread "Test low-tier tennis value bets").

    python tennis/oddspapi_tennis.py account                      # unmetered: quota used / limit
    python tennis/oddspapi_tennis.py fixtures --from 2026-01-01 --to 2026-12-31
        # tennis (sportId 12) fixture lists in 10-day windows; 1 quota request per window; cached
    python tennis/oddspapi_tennis.py history --queue data/tennis/oddspapi/queue_test.csv [--budget-min 330]
        # /historical-odds (free, never counts toward quota per OddsPapi docs) for each fixtureId
        # in the queue, in order, skipping ones already pulled. Keeps market 121 only.

Output under data/tennis/oddspapi/. The key comes from ODDSPAPI_KEY and is never printed.
"""
from __future__ import annotations
import argparse, csv, datetime as dt, gzip, json, os, sys, time, urllib.error, urllib.parse, urllib.request
from pathlib import Path

BASE = "https://api.oddspapi.io/v4"
UA = {"User-Agent": "odds-archiver/1.0 (personal research)", "Accept": "application/json"}
OUT = Path("data/tennis/oddspapi")
SPACING = {"/historical-odds": 5.2, "/fixtures": 2.2, "/account": 1.0}
BOOKS = "pinnacle"  # Kalshi comes from Kalshi itself; OddsPapi Kalshi snapshots are huge
MARKETS = ("121",)
_last: dict[str, float] = {}


def key():
    k = (os.environ.get("ODDSPAPI_KEY") or "").strip()
    if not k: sys.exit("ODDSPAPI_KEY not set")
    return k


def get(path, **params):
    w = SPACING.get(path, 1.1) - (time.time() - _last.get(path, 0))
    if w > 0: time.sleep(w)
    params["apiKey"] = key()
    url = f"{BASE}{path}?{urllib.parse.urlencode(params)}"
    attempt, waited = 0, 0.0
    while attempt < 8:
        _last[path] = time.time()
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=90) as r:
                return json.loads(r.read())
        except urllib.error.HTTPError as e:
            body = e.read()[:300].decode("utf8", "replace")
            if e.code == 429:
                if "REQUEST_LIMIT_EXCEEDED" in body:
                    raise RuntimeError(f"OddsPapi {path}: monthly quota used up ({body[:150]})")
                try: ms = json.loads(body)["error"].get("retryMs", 6000)
                except Exception: ms = 6000
                s = max(ms / 1000, SPACING.get(path, 1.1)) + 0.5; waited += s
                if waited > 600: raise RuntimeError(f"OddsPapi {path}: 429 for 10 min ({body[:150]})")
                time.sleep(s); continue
            if e.code == 404: return None
            if e.code >= 500: attempt += 1; time.sleep(10 * attempt); continue
            raise RuntimeError(f"OddsPapi {path} -> HTTP {e.code}: {body}") from None
        except urllib.error.URLError:
            attempt += 1; time.sleep(5 * attempt)
    raise RuntimeError(f"OddsPapi {path} failed after retries")


def cmd_account(a):
    j = get("/account")
    safe = {k: v for k, v in (j or {}).items() if "key" not in k.lower() and "mail" not in k.lower()}
    print(json.dumps(safe)[:800])


def cmd_fixtures(a):
    d = OUT / "fixtures"; d.mkdir(parents=True, exist_ok=True)
    s = dt.date.fromisoformat(a.frm); end = dt.date.fromisoformat(a.to)
    while s <= end:
        e = min(s + dt.timedelta(days=9), end)
        p = d / f"12_{s}_{e}.json.gz"
        if not p.exists():
            j = get("/fixtures", sportId=12, **{"from": s.isoformat(), "to": e.isoformat()})
            fx = j if isinstance(j, list) else (j or {}).get("data") or []
            with gzip.open(p, "wt") as fh: json.dump(fx, fh)
            print(s, e, len(fx))
        s = e + dt.timedelta(days=1)


def slim(h):
    """Keep only market 121 for each bookmaker."""
    out = {}
    for b, v in ((h or {}).get("bookmakers") or {}).items():
        m = {k: x for k, x in (v.get("markets") or {}).items() if k in MARKETS}
        if m: out[b] = m
    return out


def cmd_history(a):
    t0 = time.time()
    d = OUT / "hist"; d.mkdir(parents=True, exist_ok=True)
    done = set()
    for p in d.glob("*.jsonl.gz"):
        try:
            with gzip.open(p, "rt") as fh:
                for line in fh:
                    try: done.add(json.loads(line)["fixtureId"])
                    except Exception: pass
        except (EOFError, OSError):
            pass  # truncated tail from a killed run: keep what was read
    with open(a.queue) as fh: q = [r["fixtureId"] for r in csv.DictReader(fh)]
    todo = [f for f in q if f not in done]
    print("queue", len(q), "done", len(q) - len(todo), "to do", len(todo))
    name = Path(a.queue).stem
    n = 0
    with gzip.open(d / f"{name}_{dt.datetime.now(dt.timezone.utc):%Y%m%dT%H%M}.jsonl.gz", "wt") as fh:
        for f in todo:
            if (time.time() - t0) / 60 > a.budget_min: print("time budget reached"); break
            try:
                h = get("/historical-odds", fixtureId=f, bookmakers=BOOKS)
                rec = {"fixtureId": f, "books": slim(h)}
            except RuntimeError as e:
                if "RESTRICTED_ACCESS" not in str(e): raise
                # free plan: OddsPapi doesn't count this fixture as finished; record and move on
                rec = {"fixtureId": f, "books": {}, "skip": "restricted"}
            fh.write(json.dumps(rec, separators=(",", ":")) + "\n")
            n += 1
            if n % 200 == 0: print(" ", n, round((time.time() - t0) / 60), "min"); fh.flush()
    print("pulled", n, "remaining", len(todo) - n)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); sp = ap.add_subparsers(dest="cmd", required=True)
    sp.add_parser("account")
    p = sp.add_parser("fixtures"); p.add_argument("--from", dest="frm", required=True); p.add_argument("--to", required=True)
    p = sp.add_parser("history"); p.add_argument("--queue", required=True); p.add_argument("--budget-min", type=float, default=330)
    a = ap.parse_args()
    {"account": cmd_account, "fixtures": cmd_fixtures, "history": cmd_history}[a.cmd](a)
