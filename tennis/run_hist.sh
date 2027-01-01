# Pull OddsPapi history for the dev, test and control queues in order, within one run's time budget.
# Writes data/tennis/REMAINING (number of fixtures still to pull) so the workflow can chain another run.
set -x
start=$(date +%s)
for q in dev test control; do
  used=$(( ($(date +%s) - start) / 60 ))
  left=$(( 280 - used ))
  [ "$left" -le 5 ] && break
  python tennis/oddspapi_tennis.py history --queue data/tennis/oddspapi/queue_$q.csv --budget-min $left | tee -a /tmp/hist.log
done
python - <<'PY'
import csv, glob, gzip, json
done = set()
for p in glob.glob("data/tennis/oddspapi/hist/*.jsonl.gz"):
    try:
        with gzip.open(p, "rt") as fh:
            for l in fh:
                try: done.add(json.loads(l)["fixtureId"])
                except Exception: pass
    except Exception: pass
rem = 0
for q in ("dev", "test", "control"):
    with open(f"data/tennis/oddspapi/queue_{q}.csv") as fh:
        rem += sum(1 for r in csv.DictReader(fh) if r["fixtureId"] not in done)
open("data/tennis/REMAINING", "w").write(str(rem))
print("remaining", rem)
PY
