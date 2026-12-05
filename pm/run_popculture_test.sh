set -e
python paper/popculture.py run --test
ls -la paper/.cache/test-popculture
head -5 paper/.cache/test-popculture/decisions.csv || true
python charts_archive.py --force
find data/charts -type f | head -20
cat data/charts/fetch_log.csv
zcat data/charts/spotify/us_daily/*.csv.gz | head -4
zcat data/charts/netflix/global_*.tsv.gz | head -3
