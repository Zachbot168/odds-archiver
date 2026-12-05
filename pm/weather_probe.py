import json, sys
sys.path.insert(0, "pm")
from probe import get
K = "https://api.elections.kalshi.com/trade-api/v2"
for st in ["KXHIGHNY", "KXHIGHCHI", "KXHIGHMIA", "KXHIGHAUS", "KXHIGHDEN", "KXHIGHLAX", "KXHIGHPHIL", "KXHIGHTDC", "KXHIGHTHOU"]:
    s, j = get(f"{K}/markets", {"series_ticker": st, "status": "settled", "limit": 6})
    ms = j.get("markets", []) if isinstance(j, dict) else []
    print("\n##", st, s, len(ms))
    for m in ms[:6]:
        print({k: m.get(k) for k in ["ticker", "strike_type", "floor_strike", "cap_strike", "expiration_value", "result", "close_time", "volume_fp", "yes_sub_title"]})
    if ms: print(ms[0].get("rules_primary", "")[:300])
for u in ["https://mesonet.agron.iastate.edu/cgi-bin/request/mos.py?station=KNYC&model=NBS&sts=2026-01-01T00:00Z&ets=2026-01-02T00:00Z&format=csv",
          "https://mesonet.agron.iastate.edu/api/1/mos.json?station=KNYC&model=NBS",
          "https://mesonet.agron.iastate.edu/cgi-bin/request/mos.py?station=KNYC&model=GFS&sts=2026-01-01T00:00Z&ets=2026-01-02T00:00Z&format=csv"]:
    s, j = get(u)
    print("\n### IEM", s, u); print((j if isinstance(j, str) else json.dumps(j))[:1500])
