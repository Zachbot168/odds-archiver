# Paper trading: NCAA women's basketball

Rules, fixed before any bet: [RULES-2026-11-30.md](RULES-2026-11-30.md) (model v1) and [RULES-2026-11-30-v2.md](RULES-2026-11-30-v2.md) (model v2). November 2026 replay, not counted: [REPLAY-2026-11.md](REPLAY-2026-11.md).
Daily results: [REPORT.md](REPORT.md). Workflow: `.github/workflows/paper-trade.yml`
(every 2 hours). No money, no accounts: prices come from Kalshi's public API and the
archive's OddsPapi history.

## What each run does

1. Registers open Kalshi NCAAW games and matches them to ESPN (`log/games.csv`).
2. Live decision for target games 23 to 25 hours before tip (and 11 to 13 hours for the
   v2 12-hour rule): model probability, Kalshi
   bid/ask and size at that moment (`log/decisions.csv`, `source = live`), and a row in
   `log/bets.csv` for each Kalshi rule that fires.
3. Three hours after tip: pulls Kalshi's 1-minute history for the 24-hour quote and the
   close (`log/kalshi_quotes.csv`). If no run landed in the live window, the decision is
   rebuilt from that history (`source = history`), the way the backtest decided.
4. Novig rules: decided from OddsPapi's timestamped Novig history once the daily
   oddspapi job has the game (`source = novig_history`).
5. Rebuilds `log/settled.csv` (closes, benchmark, CLV, result, profit per bet) and
   `REPORT.md` (tally per rule, live line-move slope).

`games.csv`, `decisions.csv`, `bets.csv` and `kalshi_quotes.csv` are append-only.
A bet row is never edited after it is written; git history shows when it was written.

## Columns

`bets.csv`: `rule` (name@model), `hours` (decision point), `decided_at` (time of the quote used), `logged_at`
(when the row was written), `source`, `side`, `team`, `p` (model probability of the
side), `price` (ask, before fee), `cost` (price plus Kalshi taker fee; no fee on Novig),
`mid`, `spread` (Kalshi ask minus bid at the decision; Novig overround), `edge` (p / cost - 1), `exp_clv` (GAP rules' expected CLV), `stake` (dollars),
`contracts`, `depth` (contracts offered at the ask, live only), `fillable`.

`settled.csv` adds `close_kalshi`, `close_novig`, `close_polymarket_us` (closing mid
for the side), `close_bench` (their average), `clv` (close_bench / cost - 1),
`clv_kalshi_close`, `won`, `profit`.

## Adding a model version

Model versions live in `models/<version>/predict.py` and must expose
`predict(raw_dir, espn_patch)` returning one row per game with `game_id, start,
home_id, away_id, status, completed, target, home_win, p_home` (see `models/v1`).
To paper trade a new version: copy its code and frozen settings into
`models/v3/`, write a new dated rules file naming its rules (for example
`R24-K@v3`), add its rules to `RULES` and the version to `MODEL_VERSIONS` in `paper_trade.py` **before** its
first decision. Each rule is pinned to one version, so tallies never mix versions.
v1 and v2 both run for the whole season. A model may define `prepare(cache_dir, now)` to download extra data (v2 uses it for player box scores).

## Running by hand

    pip install -r paper/requirements.txt
    python paper/paper_trade.py run --test   # full run, logs to paper/.cache/test
    python paper/paper_trade.py report       # rebuild REPORT.md from the logs only
