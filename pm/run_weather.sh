set -e
python pm/weather_pull.py iem &
python pm/weather_pull.py kalshi
wait
