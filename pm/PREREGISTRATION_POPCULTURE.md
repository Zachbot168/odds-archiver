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
