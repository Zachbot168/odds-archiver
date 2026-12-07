set -e
python pm/pmus_probe.py || true
python pm/kalshi_survey.py open
