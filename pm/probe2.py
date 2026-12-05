import json, sys, time
sys.path.insert(0, "pm")
from probe import get
K = "https://api.elections.kalshi.com/trade-api/v2"
for t, s, ct in [("KXHIGHNY-26OCT01-T82", "KXHIGHNY", "2026-10-02T05:00:00Z")]:
    from datetime import datetime
    e = int(datetime.fromisoformat(ct.replace("Z", "+00:00")).timestamp())
    for u in [f"{K}/historical/markets/{t}/candlesticks", f"{K}/series/{s}/markets/{t}/candlesticks"]:
        st, j = get(u + f"?start_ts={e-26*3600}&end_ts={e}&period_interval=60")
        print("\n###", st, u); print(json.dumps(j)[:2500])
st, j = get(f"{K}/historical/markets?series_ticker=KXHIGHNY&limit=1&min_close_ts=1767225600&max_close_ts=1767484800")
t = j["markets"][0]["ticker"]; print("\n### hist market", t)
st, j = get(f"{K}/historical/markets/{t}/candlesticks?start_ts=1767225600&end_ts=1767484800&period_interval=60")
print(st, json.dumps(j)[:2500])
st, j = get(f"{K}/historical/trades?ticker={t}&limit=3"); print("\n### hist trades", st, json.dumps(j)[:800])
