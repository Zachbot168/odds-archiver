#!/usr/bin/env python3
"""Polymarket US (the CFTC-regulated US exchange, polymarket.us) open-market survey.
Public gateway, no key. Lists every market, keeps open ones, reads each order book.
Output: data/pm/polymarket_us/open_markets.csv.gz"""
import csv, gzip, json, sys, time, urllib.parse, urllib.request, urllib.error
from pathlib import Path
G = "https://gateway.polymarket.us"
UA = {"User-Agent": "odds-archiver/1.0 (personal research)", "Accept": "application/json"}
OUT = Path("data/pm/polymarket_us"); OUT.mkdir(parents=True, exist_ok=True)

def get(path, p=None):
    u = G + path + ("?" + urllib.parse.urlencode(p) if p else "")
    for a in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=30) as r:
                b = json.loads(r.read()); time.sleep(0.08); return b
        except urllib.error.HTTPError as e:
            if e.code in (429,) or e.code >= 500: time.sleep(2 * 2 ** a); continue
            return {}
        except Exception:
            time.sleep(2 * 2 ** a)
    return {}

def f(x):
    try: return float(x)
    except (TypeError, ValueError): return None

def lvl(side):
    out = []
    for o in side or []:
        px = o.get("px") or o.get("price") or {}
        px = f(px.get("value") if isinstance(px, dict) else px)
        q = f(o.get("qty") or o.get("quantity") or o.get("size"))
        out.append((px, q))
    return out

ms, off, seen = [], 0, set()
first_raw = None
while True:
    j = get("/v1/markets", {"limit": 200, "offset": off, "closed": "false"})
    page = j.get("markets", [])
    new = [m for m in page if m.get("id") not in seen]
    if not page or not new: break
    for m in new: seen.add(m.get("id"))
    ms += new; off += len(page)
    if off > 200000: break
print("markets listed:", len(ms))
from datetime import datetime, timezone, timedelta
now = datetime.now(timezone.utc)
def _dt(x):
    try: return datetime.fromisoformat((x or "").replace("Z", "+00:00"))
    except ValueError: return None
openm = [m for m in ms if _dt(m.get("endDate")) and now - timedelta(hours=12) < _dt(m.get("endDate")) < now + timedelta(days=21)]
print("open:", len(openm))
import random, collections
print("open by category:", collections.Counter(m.get("category") for m in openm))
rng = random.Random(20261203)
nons = [m for m in openm if m.get("category") != "sports"]
spt = [m for m in openm if m.get("category") == "sports"]
rng.shuffle(nons); rng.shuffle(spt)
openm = nons[:1500] + spt[:2500]  # random sample; books read for these only
print("books to read:", len(openm))
cats = {}
for m in ms: cats[m.get("category")] = cats.get(m.get("category"), 0) + 1
print("all-market categories:", cats)
with gzip.open(OUT / "open_markets.csv.gz", "wt", newline="") as fh:
    w = csv.writer(fh)
    w.writerow(["slug", "category", "market_type", "sports_market_type", "league", "question", "end_date", "game_start",
                "best_bid", "best_bid_qty", "best_ask", "best_ask_qty", "bid_depth_5c_usd", "ask_depth_5c_usd", "state", "raw_first_levels"])
    for i, m in enumerate(openm):
        b = get(f"/v1/markets/{m['slug']}/book").get("marketData", {})
        if first_raw is None and (b.get("bids") or b.get("offers")):
            first_raw = b; print("sample book:", json.dumps(b)[:1500])
        bids, asks = lvl(b.get("bids")), lvl(b.get("offers"))
        bb = max((x for x in bids if x[0] is not None), default=(None, None))
        ba = min((x for x in asks if x[0] is not None), default=(None, None))
        bd = sum(p * q for p, q in bids if p and q and bb[0] and p >= bb[0] - 0.05)
        ad = sum(p * q for p, q in asks if p and q and ba[0] and p <= ba[0] + 0.05)
        league = ((m.get("marketSides") or [{}])[0].get("team") or {}).get("league")
        w.writerow([m.get("slug"), m.get("category"), m.get("marketType"), m.get("sportsMarketType"), league,
                    (m.get("question") or "")[:120], m.get("endDate"), m.get("gameStartTime"), bb[0], bb[1], ba[0], ba[1],
                    round(bd, 2), round(ad, 2), b.get("state"), json.dumps({"b": (b.get("bids") or [])[:2], "o": (b.get("offers") or [])[:2]})[:300]])
        if i % 500 == 0: print(i, flush=True)
print("done")
