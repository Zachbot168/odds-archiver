# Pre-registration: are niche Kalshi markets soft enough to bet?

Written 2026-12-02, before any settled-market price data was downloaded or looked at.
Thread: "Find soft niche prediction markets". Data: Kalshi public API (the venue Zach can legally use in Illinois), pulled through GitHub Actions in odds-archiver, branch claude/project-thread-w2fmgy.

## Sample
- Every Kalshi series except multi-leg combos (KXMVE*). Settled binary markets closing 2025-12-01 to 2026-11-30.
- Per series: up to 25 random events, up to 4 random markets per event that traded at least once. Seed 20261202.
- Price taken from hourly candles at the hour ending 24 hours before the market's close time (checkpoint A) and 6 hours before (checkpoint B). Markets with no quote at the checkpoint are dropped and counted.
- Category = Kalshi's own series category. Sports are split out by series where sample size allows.

## Development and holdout
- Development: markets closing 2025-12-01 to 2026-06-30. Holdout: 2026-07-01 to 2026-11-30.
- Every rule is chosen on development only, then scored once on the holdout. No re-tuning after the holdout is seen.

## Measures (per category, and per price bucket 0-5, 5-15, 15-30, 30-50 cents and mirror)
1. Calibration: win rate vs mid price; logistic regression of outcome on logit(mid). Slope above 1 means prices are too timid (cheap contracts win less often than their price says and expensive ones more often), which is the favourite-longshot bias; slope below 1 means prices are too extreme.
2. Tradable return: buy at the ask (YES at yes_ask, NO at 1 - yes_bid), pay Kalshi's taker fee for that series (fee_multiplier x 0.07 x P x (1-P), rounded up to the cent per contract as a conservative stand-in for per-order rounding), hold to settlement. Return per dollar staked.
3. Uncertainty: 95% intervals by bootstrap over events (markets in one event are correlated).
4. Size: traded volume in the 24 hours before the checkpoint, in dollars, as a stand-in for fillable size.

## Pass rule for a category (decided now)
A category is a GO for model building only if, on the HOLDOUT:
- a single simple rule chosen on development (e.g. "buy NO on YES contracts priced under X cents") returns more than 0 after fees, with the bootstrap 95% interval above 0, on at least 200 markets from at least 50 events; and
- median 24-hour traded volume at the checkpoint is at least $500 (enough that a $25-100 stake is a small part of the flow).
A category that shows a bias on development but fails the holdout is a NO-GO for blind rules, and only a lead for an outside-data model.
A category where the market is well calibrated is not automatically a no-go: it is a candidate only if a free outside data source exists that the crowd may not be using well (judged separately, and any such model gets its own pre-registration).
