# Paper trading report, NCAA women's basketball

Updated 2026-12-20 23:01 UTC. Rules: [v1](RULES-2026-11-30.md), [v2](RULES-2026-11-30-v2.md). Paper bankroll $10,000 per rule, not compounded. Interim numbers are informational; a rule's verdict comes at 150 settled bets or season end.

## Tally per rule

| Rule | Bets | Settled | Staked | Profit | Return | Mean CLV (after fees) | t | Beat close | CLV vs Kalshi close | Fillable at ask | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R24-K@v1 | 166 | 158 | $15,466 | $746 | +4.8% | -3.14% | -4.22 | 32% | -3.14% | 29% of 152 | FAIL |
| GAP24-K@v1 | 95 | 88 | $8,800 | $176 | +2.0% | -4.35% | -4.96 | 26% | -4.35% | 23% of 86 | interim |
| R24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| GAP24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| R24-K@v2 | 140 | 133 | $12,374 | $436 | +3.5% | -3.10% | -3.76 | 33% | -3.10% | 27% of 128 | interim |
| LG24-K@v2 | 60 | 56 | $5,600 | $609 | +10.9% | -1.88% | -1.43 | 42% | -1.88% | 22% of 54 | interim |
| R24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG12-K@v2 | 63 | 63 | $6,300 | $-615 | -9.8% | -1.97% | -1.98 | 44% | -1.97% | 26% of 57 | interim |

## Kalshi rules with the stake capped at the size shown at the ask (live decisions only)

Stake = min(rule stake, contracts shown at the ask x cost). History-rebuilt decisions have no depth and are left out. Informational: the rules and the tally above are unchanged.

| Rule | Live bets settled | Full staked | Capped staked | Capped profit | Capped return | CLV, dollar-weighted (capped) |
|---|---|---|---|---|---|---|
| R24-K@v1 | 139 | $13,623 | $5,658.67 | $575.45 | +10.2% | -1.18% |
| GAP24-K@v1 | 75 | $7,500 | $2,569.41 | $196.99 | +7.7% | -2.76% |
| R24-K@v2 | 118 | $11,061 | $4,323.92 | $297.38 | +6.9% | -0.98% |
| LG24-K@v2 | 49 | $4,900 | $1,797.54 | $157.58 | +8.8% | +1.64% |
| LG12-K@v2 | 56 | $5,600 | $2,611.87 | $-598.86 | -22.9% | -3.53% |

## Kalshi rules split by spread at the decision (tight = 2 cents or less)

| Rule | Tight: bets, CLV, t | Wide: bets, CLV, t |
|---|---|---|
| R24-K@v1 | 44, -2.73%, t -1.63 | 109, -3.31%, t -4.12 |
| GAP24-K@v1 | 28, -2.88%, t -1.76 | 56, -5.09%, t -4.95 |
| R24-K@v2 | 40, -1.67%, t -1.02 | 90, -3.74%, t -3.96 |
| LG24-K@v2 | 21, -3.06%, t -1.35 | 34, -1.15%, t -0.71 |
| LG12-K@v2 | 49, -3.26%, t -3.19 | 13, +2.87%, t 1.20 |

## Is the market still moving toward the model? (all target games with a Kalshi quote at the decision point)

- v1 at 24h: 423 games, slope 0.04 (t 1.9), price moved toward the model in 51%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 24h: 423 games, slope 0.09 (t 2.4), price moved toward the model in 52%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 12h: 423 games, slope 0.05 (t 2.0), price moved toward the model in 49%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.

## Decisions logged

| Model | Hours | Source | Status | Games |
|---|---|---|---|---|
| v1 | 24h | history | ok | 38 |
| v1 | 24h | live | no_valid_quote | 41 |
| v1 | 24h | live | ok | 388 |
| v1 | 24h | live | stale_ratings | 14 |
| v2 | 12h | history | ok | 27 |
| v2 | 12h | live | no_valid_quote | 74 |
| v2 | 12h | live | ok | 350 |
| v2 | 24h | history | ok | 38 |
| v2 | 24h | live | no_valid_quote | 41 |
| v2 | 24h | live | ok | 388 |
| v2 | 24h | live | stale_ratings | 14 |

Columns and method: `paper/README.md`. Raw logs: `paper/log/`.
