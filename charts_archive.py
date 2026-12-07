#!/usr/bin/env python3
"""Forward archive of free chart data for future pop culture models.

No free source keeps point-in-time history of these, so we keep our own, timestamped.
Runs inside the archive-odds workflow; does real work at most every 6 hours.

  Netflix Top 10 (netflix.com/tudum/top10, published weekly on Tuesdays):
    data/charts/netflix/global_<week>.tsv.gz      that week's rows of all-weeks-global.tsv
    data/charts/netflix/countries_<week>.tsv.gz   that week's rows of all-weeks-countries.tsv
    data/charts/netflix/all-weeks-global_first.tsv.gz   full global history, saved once
  Spotify charts, as shown on kworb.net (daily and weekly, US and global):
    data/charts/spotify/<chart>/<chart date>.csv.gz   rank, artist, title, streams, ...
  Every saved file gets a fetched_at column or a row in data/charts/fetch_log.csv.

    python charts_archive.py            # respects the 6-hour spacing
    python charts_archive.py --force    # fetch now
"""
from __future__ import annotations

import csv
import datetime as dt
import gzip
import html
import io
import json
import re
import sys
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "data" / "charts"
STATE = OUT / "state.json"
UA = {"User-Agent": "odds-archiver/1.0 (personal research)"}
NETFLIX = "https://www.netflix.com/tudum/top10/data/{}.tsv"
KWORB = {"us_daily": "https://kworb.net/spotify/country/us_daily.html",
         "global_daily": "https://kworb.net/spotify/country/global_daily.html",
         "us_weekly": "https://kworb.net/spotify/country/us_weekly.html",
         "global_weekly": "https://kworb.net/spotify/country/global_weekly.html"}
EVERY_H = 6


def fetch(url: str) -> bytes:
    err = None
    for a in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120) as r:
                return r.read()
        except Exception as e:      # Netflix's big file sometimes arrives cut short
            err = e
            time.sleep(5 * (a + 1))
    raise RuntimeError(f"{url}: {err!r}")


def log(now: str, source: str, saved: str):
    p = OUT / "fetch_log.csv"
    new = not p.exists()
    with p.open("a", newline="") as fh:
        w = csv.writer(fh)
        if new:
            w.writerow(["fetched_at", "source", "saved"])
        w.writerow([now, source, saved])


def netflix(now: str):
    d = OUT / "netflix"
    d.mkdir(parents=True, exist_ok=True)
    for name, key in (("all-weeks-global", "global"), ("all-weeks-countries", "countries")):
        txt = fetch(NETFLIX.format(name)).decode("utf-8")
        lines = txt.splitlines()
        hdr = lines[0].split("\t")
        wi = hdr.index("week")
        weeks = sorted({ln.split("\t")[wi] for ln in lines[1:] if ln.count("\t") >= wi})
        last = weeks[-1]
        p = d / f"{key}_{last}.tsv.gz"
        if key == "global" and not (d / "all-weeks-global_first.tsv.gz").exists():
            with gzip.open(d / "all-weeks-global_first.tsv.gz", "wt", encoding="utf-8") as fh:
                fh.write(txt)
        if p.exists():
            log(now, name, "")
            continue
        with gzip.open(p, "wt", encoding="utf-8") as fh:
            fh.write("\t".join(hdr + ["fetched_at"]) + "\n")
            for ln in lines[1:]:
                f = ln.split("\t")
                if len(f) > wi and f[wi] == last:
                    fh.write(ln + "\t" + now + "\n")
        log(now, name, p.name)
        print("saved", p)


TAG = re.compile(r"<[^>]+>")


def kworb_rows(page: str) -> tuple[str, list[list[str]]]:
    """(chart date, rows) from a kworb Spotify chart page."""
    m = re.search(r"(20\d\d)[/-](\d\d)[/-](\d\d)", page[:6000])
    chart_date = "-".join(m.groups()) if m else ""
    i = page.find("<tbody>")
    j = page.find("</tbody>", i)
    rows = []
    for tr in page[i:j].split("<tr>")[1:]:
        cells = [html.unescape(TAG.sub("", c)).strip() for c in tr.split("<td")[1:]]
        cells = [c.split(">", 1)[1] if ">" in c[:40] else c for c in cells]
        cells = [html.unescape(TAG.sub("", c)).strip() for c in cells]
        if cells:
            rows.append(cells)
    return chart_date, rows


def spotify(now: str):
    for name, url in KWORB.items():
        page = fetch(url).decode("utf-8", "replace")
        hdr = [html.unescape(TAG.sub("", h)).strip() for h in re.findall(r"<th[^>]*>(.*?)</th>", page)]
        chart_date, rows = kworb_rows(page)
        if not rows:
            raise RuntimeError(f"{name}: no rows parsed")
        d = OUT / "spotify" / name
        d.mkdir(parents=True, exist_ok=True)
        p = d / f"{chart_date or now[:10]}.csv.gz"
        if p.exists():
            log(now, name, "")
            continue
        with gzip.open(p, "wt", newline="", encoding="utf-8") as fh:
            w = csv.writer(fh)
            w.writerow(["chart_date", "fetched_at"] + (hdr if len(hdr) == len(rows[0]) else [f"c{i}" for i in range(len(rows[0]))]))
            for r in rows:
                w.writerow([chart_date, now] + r)
        log(now, name, f"{name}/{p.name}")
        print("saved", p, len(rows), "rows")


def main(force: bool):
    OUT.mkdir(parents=True, exist_ok=True)
    state = json.loads(STATE.read_text()) if STATE.exists() else {}
    now_t = dt.datetime.now(dt.timezone.utc)
    now = now_t.strftime("%Y-%m-%dT%H:%M:%SZ")
    last = state.get("last_run")
    if not force and last and (now_t - dt.datetime.fromisoformat(last.replace("Z", "+00:00"))).total_seconds() < EVERY_H * 3600:
        print("charts: fetched less than", EVERY_H, "hours ago")
        return
    ok = True
    for job in (netflix, spotify):
        try:
            job(now)
        except Exception as e:      # one source failing must not stop the other
            ok = False
            print(f"charts {job.__name__} failed: {e!r}")
    state["last_run"] = now
    state["last_ok"] = now if ok else state.get("last_ok")
    STATE.write_text(json.dumps(state, indent=1))


if __name__ == "__main__":
    main("--force" in sys.argv)
