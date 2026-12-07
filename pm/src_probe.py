import sys; sys.path.insert(0,"pm")
from probe import get
for u in ["https://www.netflix.com/tudum/top10/data/all-weeks-global.tsv","https://www.netflix.com/tudum/top10/data/all-weeks-countries.tsv",
          "https://kworb.net/spotify/country/us_daily.html","https://kworb.net/spotify/country/us_weekly_totals.html",
          "https://kworb.net/youtube/","https://www.billboard.com/charts/hot-100/2026-11-28/","https://www.boxofficemojo.com/weekend/2026W47/",
          "https://www.the-numbers.com/box-office-chart/weekend/2026/11/21","https://web.archive.org/web/2026/https://kworb.net/spotify/country/us_daily.html"]:
    s,j=get(u); print("\n###",s,u); print(str(j)[:400])
