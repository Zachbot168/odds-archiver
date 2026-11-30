# Odds archiver

Records an early price and a closing price for every game in the candidate
leagues, from Pinnacle plus the Illinois sportsbooks and exchanges, so the
backtest and paper trading can measure closing line value (CLV).

## What it does

Every 30 minutes `archiver.py`:

1. Asks The Odds API which leagues are in season and which games are listed (free calls).
2. **Close:** for games starting in the next 35 minutes that have no close yet, buys one
   `/odds` call per league covering just those games.
3. **Early:** once per UTC day per league (first run after 14:00 UTC), buys one `/odds`
   call covering every game in the next 7 days. A game's first early capture is its
   opening price in this archive; later ones give a daily price path.

Each call asks for 10 named bookmakers (`config.toml`), which The Odds API bills as one
region, so **every capture costs 1 credit** instead of the 4 the snapshot script used.
Default books: Pinnacle, DraftKings, FanDuel, BetMGM, theScore (`espnbet`), BetRivers,
Hard Rock, Kalshi, Novig, ProphetX.

## Free sources (checked 2026-11-30)

| Source | Cost | What it adds | Status |
|---|---|---|---|
| Kalshi public API | free, no key | Bid/ask on 158 open NCAAW games (vs 3 on The Odds API), plus SHL, Liiga, AHL, DEL, KHL, volleyball, EFL L1/L2, Serie B, KBO, NPB, WNBA. Legal in IL. Free hourly and per-minute price history for past games. | **in the archiver** |
| ESPN scoreboard JSON | free, no key | NCAAW start times and final scores | **in the archiver** |
| The Odds API free key | 500 credits/mo | Pinnacle + IL books, 1 credit per capture | in the archiver, priority-1 leagues only |
| OddsPapi free tier | 250 requests/mo, signup | Vendor says every book incl. Pinnacle, Kalshi, ProphetX, and **historical odds per fixture** (up to 3 books per call), NCAA Women listed | not added: needs Zach to sign up |
| TheRundown free | 20k data points/day, signup | DraftKings, FanDuel, BetMGM only; NFL/NBA/MLB/NHL on free; 5 min delay; no Pinnacle, no history | low value |
| SportsGameOdds / SharpAPI free | signup | DK/FD (and a few more) on major leagues only; no Pinnacle, no history | low value |
| OddsPortal | free, scrape | Closing odds for past NCAAW games at US books (bet365, BetMGM, DraftKings, Fanatics from a US IP). No Pinnacle from the US. Needs a headless browser | possible backfill later |
| Polymarket (international) | free | Covers many leagues; not bettable from IL. Polymarket US public API not confirmed | not added |

Not used: Pinnacle's own site/API (blocked for US users), Illinois sportsbook sites (geo-fenced, bot-protected, and scraping them risks the accounts needed later).

## Storage (`data/`)

| Path | What |
|---|---|
| `odds/<league>/YYYY-MM.csv` | one row per price **change**: game, book, outcome, price, the book's own update time, when captured, tier |
| `events/<league>.csv` | every game seen, start time, first seen |
| `captures.csv` | every paid call: time, league, tier, credits, credits left |
| `raw/YYYY-MM-DD/*.json.gz` | exact API responses, kept as the source of truth |
| `state.json` | which games already have early and close captures |

No duplicates: a row is written only when a book's price or update time changed. To get
the price of (game, book, outcome) at time T, take the latest row with
`book_last_update <= T`. The closing line is the latest row before `commence_time`.

## Adding or dropping a league

Edit `config.toml`: add a `[[league]]` block with the Odds API sport key, or set
`enabled = false`. `priority = 1` leagues are captured first when credits are tight.
Leagues out of season cost nothing.

## Credits

On the 2026-11-30 schedule the full league list needs very roughly 30 to 40 credits a
day (one early call per league plus 1 to 7 close calls per league per game day; NCAA
men's basketball alone has about 7 start slots a day). The free tier's 500 a month is
about 16 a day, and part of it is already committed elsewhere, so on the free key the
pacing in `[budget]` keeps priority 1 closes and drops the rest first. The $30 plan
(20,000 credits) covers every league with room for spreads and totals.

The script never lets credits fall below `reserve` (60, kept for the other scripts on
the same key) and spreads the rest evenly to `reset_day`.

## Running it

Locally: `export ODDS_API_KEY=...; python archiver.py --dry-run` (free calls only), then
`python archiver.py`; `python archiver.py --status` summarises the archive.
Offline test: `python tests/test_offline.py` replays the 2026-11-30 snapshot with a fake API.

Scheduled: `.github/workflows/archive.yml` runs it every 30 minutes on GitHub Actions and
commits new data back to the repository. It needs the key saved as the repository secret
`ODDS_API_KEY`. The key is never written to disk or printed.

## Known limits

- Closes are taken 0 to 35 minutes before the start, and GitHub can start scheduled runs
  a few minutes late. Pinnacle moves most in the final hour, so this close is close but
  not exact.
- Moneyline (h2h) only by default. Adding `spreads` and `totals` triples the cost.
- The API lists few NCAA women's basketball games (3 on 2026-11-30), and Pinnacle prices
  few of them.
- Scores are not archived (the scores endpoint costs credits); results come from free sources.
