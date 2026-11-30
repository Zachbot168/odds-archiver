"""Offline test: replays the 2026-11-30 snapshot through the archiver with a fake API."""
import sys, json, datetime as dt, types, shutil
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import archiver as A
SNAP = Path(sys.argv[1] if len(sys.argv) > 1 else "/mnt/project-files/odds-table/snapshots/20261130T2028Z_s1")
sports = json.loads((SNAP/"sports.json").read_text())
odds = {p.stem: json.loads(p.read_text()) for p in SNAP.glob("*.json") if p.stem not in ("sports","meta")}
calls = []
CLOCK = [None]
class FakeApi:
    def __init__(self, key): self.remaining = 400; self.spent = 0
    def get(self, path, **params):
        calls.append((path, params))
        if path == "/sports": return sports, 0
        sk = path.split("/")[2]
        data = odds.get(sk, [])
        if path.endswith("/events"):
            return [{k: e[k] for k in ("id","commence_time","home_team","away_team")} for e in data], 0
        t0, t1 = A.parse_t(params["commenceTimeFrom"]), A.parse_t(params["commenceTimeTo"])
        out = [e for e in data if t0 <= A.parse_t(e["commence_time"]) <= t1]
        cost = 1 if out else 0
        self.remaining -= cost
        return out, cost
A.Api = FakeApi
A.now_utc = lambda: CLOCK[0]
import os; os.environ["ODDS_API_KEY"] = "fake"
cfg = A.tomllib.loads((Path(__file__).resolve().parents[1] / "config.toml").read_text())
cfg["free"] = {}  # free sources are tested separately (no network here)
import tempfile; data = Path(tempfile.mkdtemp()) / "data"; shutil.rmtree(data, ignore_errors=True)
args = types.SimpleNamespace(data=str(data), dry_run=False)
# find a time 30 min before some SHL game so a close triggers
shl = sorted(A.parse_t(e["commence_time"]) for e in odds["icehockey_sweden_hockey_league"])
t = max(shl[0] - dt.timedelta(minutes=30), A.parse_t("2026-11-30T20:30:00Z"))
for step in range(4):   # 4 consecutive half-hour runs
    CLOCK[0] = t + dt.timedelta(minutes=30*step)
    A.run(args, cfg)
paid = [c for c in calls if c[0].endswith("/odds")]
print("paid calls:", len(paid))
print("bookmakers param:", paid[0][1]["bookmakers"])
A.status(args)
# rerun same moment: must buy nothing new
before = len(paid); A.run(args, cfg)
print("rerun paid calls:", len([c for c in calls if c[0].endswith('/odds')]) - before)
import csv
f = next((data/"odds").rglob("*.csv")); rows = list(csv.DictReader(open(f)))
keys = [(r["event_id"],r["bookmaker"],r["market"],r["outcome"],r["point"],r["book_last_update"]) for r in rows]
print(f.relative_to(data), len(rows), "rows, duplicates:", len(keys)-len(set(keys)))
print(rows[0])
