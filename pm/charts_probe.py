import sys, urllib.request, re, gzip, io
UA = {"User-Agent": "odds-archiver/1.0 (personal research)"}
def raw(u):
    for a in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60) as r:
                return r.status, r.read()
        except Exception as e:
            err = e
    return -1, str(err).encode()
for u in ["https://www.netflix.com/tudum/top10/data/all-weeks-global.tsv", "https://www.netflix.com/tudum/top10/data/all-weeks-countries.tsv",
          "https://www.netflix.com/tudum/top10/data/most-popular.tsv"]:
    s, b = raw(u); print("\n###", s, len(b), u); t = b.decode("utf8", "replace"); print(t[:600]); print("...LAST:", t[-300:])
for u in ["https://kworb.net/spotify/country/us_daily.html", "https://kworb.net/spotify/country/global_daily.html",
          "https://kworb.net/spotify/country/us_weekly.html", "https://kworb.net/spotify/listeners.html",
          "https://kworb.net/spotify/artists.html"]:
    s, b = raw(u); t = b.decode("utf8", "replace"); print("\n###", s, len(b), u)
    i = t.find("<table"); print(t[:400].replace("\n", " ")); print("TABLE:", t[i:i+2500])
