"""Probe public endpoints for the prediction-market survey. Prints shapes only."""
import json, sys, time, urllib.request, urllib.parse
UA = {"User-Agent": "odds-archiver/1.0 (personal research)", "Accept": "application/json"}
K = "https://api.elections.kalshi.com/trade-api/v2"
def get(url, p=None):
    if p: url += "?" + urllib.parse.urlencode(p)
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r:
            b = r.read()
        try: return r.status, json.loads(b)
        except Exception: return r.status, b[:300].decode("utf8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, e.read()[:300].decode("utf8", "replace")
    except Exception as e:
        return -1, str(e)[:300]
def show(name, url, p=None, n=1500):
    s, j = get(url, p)
    txt = json.dumps(j)[:n] if not isinstance(j, str) else j
    print(f"\n### {name} [{s}] {url} {p or ''}\n{txt}")
    return j
def main():
    now = int(time.time())
    show("series", f"{K}/series", {"limit": 2})
    show("historical cutoff", f"{K}/historical/cutoff")
    show("markets settled", f"{K}/markets", {"status": "settled", "limit": 2, "series_ticker": "KXHIGHNY"})
    j = show("events open nested", f"{K}/events", {"status": "open", "limit": 2, "with_nested_markets": "true"}, 3000)
    show("batch candles", f"{K}/markets/candlesticks", {"market_tickers": "KXHIGHNY-25DEC01-B45.5", "start_ts": now-86400*400, "end_ts": now, "period_interval": 1440})
    show("hist markets", f"{K}/historical/markets", {"limit": 2, "series_ticker": "KXHIGHNY"})
    # Polymarket international (data only) and Polymarket US
    G = "https://gamma-api.polymarket.com"
    show("pm gamma markets closed", f"{G}/markets", {"closed": "true", "limit": 1, "order": "volumeNum", "ascending": "false"}, 2500)
    show("pm gamma tags", f"{G}/tags", {"limit": 5})
    show("pm clob prices-history", "https://clob.polymarket.com/prices-history", {"market": "0", "interval": "1d"})
    for u in ["https://api.polymarket.us/v1/markets", "https://gateway.polymarket.us/v1/markets", "https://polymarket.us/api/markets", "https://api.polymarket.us/", "https://gateway.polymarket.us/", "https://polymarket.us/"]:
        show("pmus " + u, u, None, 600)

if __name__ == "__main__":
    main()
