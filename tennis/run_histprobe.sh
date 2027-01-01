set -x
head -21 data/tennis/oddspapi/queue_dev.csv > data/tennis/oddspapi/queue_probe.csv
python tennis/oddspapi_tennis.py history --queue data/tennis/oddspapi/queue_probe.csv --budget-min 5
python tennis/oddspapi_tennis.py account | head -c 300 >/dev/null
