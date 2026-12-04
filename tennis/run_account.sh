set -x
python tennis/oddspapi_tennis.py account
python - <<'PY'
import sys; sys.path.insert(0, "tennis")
import oddspapi_tennis as o
try:
    h = o.get("/historical-odds", fixtureId="id1500013472116598", bookmakers="pinnacle")
    print("historical-odds works:", bool(h and h.get("bookmakers")))
except Exception as e:
    print("historical-odds blocked:", str(e)[:200])
PY
