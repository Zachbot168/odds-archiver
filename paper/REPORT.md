# Paper trading report, NCAA women's basketball

Updated 2026-12-21 21:01 UTC. Rules: [v1](RULES-2026-11-30.md), [v2](RULES-2026-11-30-v2.md). Paper bankroll $10,000 per rule, not compounded. Interim numbers are informational; a rule's verdict comes at 150 settled bets or season end.

## Tally per rule

| Rule | Bets | Settled | Staked | Profit | Return | Mean CLV (after fees) | t | Beat close | CLV vs Kalshi close | Fillable at ask | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R24-K@v1 | 168 | 162 | $15,866 | $599 | +3.8% | -3.12% | -4.28 | 32% | -3.12% | 29% of 154 | FAIL |
| GAP24-K@v1 | 96 | 92 | $9,200 | $28 | +0.3% | -4.33% | -5.08 | 26% | -4.33% | 23% of 87 | interim |
| R24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| GAP24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| R24-K@v2 | 143 | 138 | $12,806 | $256 | +2.0% | -3.27% | -4.02 | 32% | -3.27% | 26% of 131 | interim |
| LG24-K@v2 | 60 | 59 | $5,900 | $309 | +5.2% | -2.07% | -1.62 | 40% | -2.07% | 22% of 54 | interim |
| R24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG12-K@v2 | 67 | 66 | $6,600 | $-915 | -13.9% | -1.93% | -2.03 | 43% | -1.93% | 25% of 61 | interim |

## Kalshi rules with the stake capped at the size shown at the ask (live decisions only)

Stake = min(rule stake, contracts shown at the ask x cost). History-rebuilt decisions have no depth and are left out. Informational: the rules and the tally above are unchanged.

| Rule | Live bets settled | Full staked | Capped staked | Capped profit | Capped return | CLV, dollar-weighted (capped) |
|---|---|---|---|---|---|---|
| R24-K@v1 | 143 | $14,023 | $5,708.03 | $526.19 | +9.2% | -1.19% |
| GAP24-K@v1 | 78 | $7,800 | $2,618.70 | $147.70 | +5.6% | -2.75% |
| R24-K@v2 | 121 | $11,293 | $4,348.26 | $273.03 | +6.3% | -1.02% |
| LG24-K@v2 | 51 | $5,100 | $1,821.26 | $133.87 | +7.4% | +1.50% |
| LG12-K@v2 | 59 | $5,900 | $2,684.02 | $-671.01 | -25.0% | -3.42% |

## Kalshi rules split by spread at the decision (tight = 2 cents or less)

| Rule | Tight: bets, CLV, t | Wide: bets, CLV, t |
|---|---|---|
| R24-K@v1 | 47, -2.80%, t -1.78 | 110, -3.25%, t -4.07 |
| GAP24-K@v1 | 30, -3.18%, t -2.06 | 57, -4.94%, t -4.84 |
| R24-K@v2 | 43, -2.29%, t -1.46 | 90, -3.74%, t -3.96 |
| LG24-K@v2 | 23, -3.42%, t -1.65 | 34, -1.15%, t -0.71 |
| LG12-K@v2 | 52, -3.13%, t -3.23 | 13, +2.87%, t 1.20 |

## Is the market still moving toward the model? (all target games with a Kalshi quote at the decision point)

- v1 at 24h: 441 games, slope 0.03 (t 1.5), price moved toward the model in 51%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 24h: 441 games, slope 0.08 (t 2.3), price moved toward the model in 52%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 12h: 441 games, slope 0.05 (t 2.2), price moved toward the model in 50%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.

## Decisions logged

| Model | Hours | Source | Status | Games |
|---|---|---|---|---|
| v1 | 24h | history | ok | 38 |
| v1 | 24h | live | no_valid_quote | 43 |
| v1 | 24h | live | ok | 403 |
| v1 | 24h | live | stale_ratings | 14 |
| v2 | 12h | history | ok | 27 |
| v2 | 12h | live | no_valid_quote | 82 |
| v2 | 12h | live | ok | 373 |
| v2 | 24h | history | ok | 38 |
| v2 | 24h | live | no_valid_quote | 43 |
| v2 | 24h | live | ok | 403 |
| v2 | 24h | live | stale_ratings | 14 |

Columns and method: `paper/README.md`. Raw logs: `paper/log/`.
