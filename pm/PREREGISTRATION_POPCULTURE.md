# Pre-registration: recurring pop culture markets on Kalshi

Written 2026-12-04 ~23:00 UTC. The settled-market list and checkpoint prices were downloaded but no price or outcome was looked at yet (only counts of events and volume per series, to pick families).

## Families (series with 15+ settled events Dec 2025-Nov 2026 and quoted checkpoints)
- RT: Rotten Tomatoes score brackets (KXRT)
- NETFLIX: weekly Netflix top-10 #1 and runner-up, US and global, shows and movies (KXNETFLIXRANK*)
- BILLBOARD: Hot 100 #1, runner-up, top 10, Billboard 200 #1 and runner-up, chart positions, album debut #1 (KXTOPSONG, KXBILLBOARDRUNNERUP*, KXRANKLISTSONGTOP10, KXTOPALBUM, KXBBCHARTPOSITION*, KXALBUMDEBUT)
- ALBUMSALES: first-week album units (KXALBUMEQUIV, KXPUREALBUMS)
- SPOTIFY: daily and weekly Spotify chart #1/#2, artist charts, stream counts (KXSPOTIFY*, KXSPOTSTREAMSUSA, KXARTISTSTREAMS*, KXARTISTVS, KXALBUMSTREAMSU)
- YOUTUBE: view-count markets (KXYTVIEWS*, KXYTDAILYTOPVIDEO)

## Data and costs
Kalshi public API through GitHub Actions. Checkpoints 72h, 24h and 6h before close; bid/ask at the last hourly candle; quote must be two-sided with spread at most 10c. Buy at the ask, pay 0.07 x P x (1-P) per contract rounded up to the cent. Development: closes Dec 2025-Jun 2026. Holdout: Jul-Nov 2026, scored once.

## Part A: price-only check (per family, per checkpoint)
Calibration slope and intercept, and return of buying each side at its ask by price band, as in PREREGISTRATION.md. Any rule picked from development is scored once on the holdout under the same pass rule as before: return above 0 with 95% event-bootstrap interval above 0, at least 200 bets and 50 events, median 24h traded volume at least $500. Under-20c sides are never bought (standing project rule).

## Part B: outside-data model (only where a free source can be reached from GitHub Actions)
Planned sources, checked for reachability before use: Netflix's own Top 10 weekly data file; kworb.net Spotify chart pages; Rotten Tomatoes is not usable (no free history of interim scores). A model gets its own short addendum here before its holdout is scored.

## Size
Report median dollars traded in the 24h before each checkpoint for every bet set, plus the 24h-before-close size.

## Addendum 2026-12-04 ~23:20 UTC, Part A rules frozen after development, before holdout
Development (results/popculture/partA_dev.md, rules_dev.md): Rotten Tomatoes, Netflix, Billboard and album-sales markets show a strong longshot bias (calibration slopes 1.1 to 1.8; the cheap side loses 60 to 90%). Spotify markets look fair. Favourites won 96.5% at an average 95c ask.
Frozen for the holdout (all reported):
- PC1 (primary): RT, Netflix, Billboard, album sales; 24h before close; buy whichever side's ask is above 70c and at most 99c. Dev +0.54% [-1.24, 2.02], 692 bets.
- PC2 to PC5: same at 72h and 6h, the 70-95c band, Netflix alone. PC6: Spotify control.
Pass rule unchanged.

## Result (2026-12-04 ~23:40 UTC)
Holdout scored once (results/popculture/rules_holdout.md). PC1 +1.57% after fees [-0.14, 3.05] on 494 bets, 294 events; median 24h volume $455. FAILS the pass rule narrowly (interval touches 0, volume under $500). PC2 to PC5 also fail. Spotify had almost no quoted holdout checkpoints.
Part B (outside-data model) was not run: the free sources that would add information at the 24h checkpoint (daily Netflix ranks by country, live Spotify counts) have no free point-in-time history, so a fair backtest is not possible. Netflix's own weekly file and kworb.net are reachable from GitHub Actions and could be archived forward.
