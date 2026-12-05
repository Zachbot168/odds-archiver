# Pre-registration: Kalshi daily high temperature vs the National Blend of Models

Written 2026-12-03 ~03:30 UTC, before any weather price or forecast data was downloaded.

Question: does a free forecast (the National Weather Service's National Blend of Models, NBM short-range text "NBS", archived by Iowa Environmental Mesonet) price Kalshi's daily high-temperature brackets better than the market, by enough to pay the ask and the fee?

## Data
- Kalshi series and settlement stations: KXHIGHNY (Central Park, KNYC), KXHIGHCHI (Midway, KMDW), KXHIGHMIA (KMIA), KXHIGHAUS (KAUS), KXHIGHDEN (KDEN), KXHIGHLAX (KLAX), KXHIGHPHIL (KPHL). All settled markets for days 2025-12-01 to 2026-11-30. Outcome = Kalshi's result; the settled high (expiration_value) is used to fit the forecast error.
- Prices from hourly candles: checkpoint N = 10 PM local the night before; checkpoint M = 10 AM local on the day. Quote must be two-sided with spread at most 10c.
- Forecast: NBS max temperature (txn at the 00 UTC valid time after the day), from the latest run issued at least 1 hour before the checkpoint.

## Model (fixed now)
- High ~ Normal(forecast + bias, sigma), bias and sigma per station and checkpoint, fitted on development days only. Bracket probability uses integer rounding (P(high = k) = Phi(k+0.5) - Phi(k-0.5)).

## Development and holdout
- Development: days 2025-12-01 to 2026-06-30. Holdout: 2026-07-01 to 2026-11-30, scored once.

## Measures
1. Log loss and Brier of model vs market mid, and of a 50/50 logit blend.
2. Betting rule: buy YES when model probability minus (YES ask + fee) is at least 5c; buy NO when (1 - model) minus (NO ask + fee) is at least 5c. At most one bet per market. Return per dollar at the ask after Kalshi's fee. Thresholds 3c and 8c reported as sensitivity only.
3. 95% interval by bootstrap over days (all brackets of one city-day are one cluster).
4. Size: dollars traded in the 24 hours before the checkpoint.

## Pass rule
GO for paper trading only if on the holdout the 5c rule returns more than 0 with the 95% interval above 0, on at least 200 bets over at least 50 city-days, and median 24-hour traded volume of bet markets is at least $500. Otherwise NO-GO; if the model beats the market on log loss but the rule fails, record it as a lead only.
