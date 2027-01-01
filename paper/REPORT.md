# Paper trading report, NCAA women's basketball

Updated 2027-01-01 23:01 UTC. Rules: [v1](RULES-2026-11-30.md), [v2](RULES-2026-11-30-v2.md). Paper bankroll $10,000 per rule, not compounded. Interim numbers are informational; a rule's verdict comes at 150 settled bets or season end.

## Tally per rule

| Rule | Bets | Settled | Staked | Profit | Return | Mean CLV (after fees) | t | Beat close | CLV vs Kalshi close | Fillable at ask | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R24-K@v1 | 231 | 201 | $19,721 | $-146 | -0.7% | -3.70% | -6.16 | 27% | -3.70% | 27% of 217 | FAIL |
| GAP24-K@v1 | 130 | 113 | $11,300 | $177 | +1.6% | -4.72% | -6.70 | 22% | -4.72% | 23% of 121 | interim |
| R24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| GAP24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| R24-K@v2 | 192 | 167 | $15,598 | $-40 | -0.3% | -3.85% | -5.61 | 27% | -3.85% | 25% of 180 | FAIL |
| LG24-K@v2 | 87 | 71 | $7,100 | $688 | +9.7% | -2.93% | -2.71 | 33% | -2.93% | 22% of 81 | interim |
| R24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG12-K@v2 | 79 | 79 | $7,900 | $-1,115 | -14.1% | -2.39% | -2.92 | 37% | -2.39% | 23% of 73 | interim |

## Kalshi rules with the stake capped at the size shown at the ask (live decisions only)

Stake = min(rule stake, contracts shown at the ask x cost). History-rebuilt decisions have no depth and are left out. Informational: the rules and the tally above are unchanged.

| Rule | Live bets settled | Full staked | Capped staked | Capped profit | Capped return | CLV, dollar-weighted (capped) |
|---|---|---|---|---|---|---|
| R24-K@v1 | 184 | $18,078 | $7,737.99 | $-27.68 | -0.4% | -2.74% |
| GAP24-K@v1 | 101 | $10,100 | $3,693.23 | $49.19 | +1.3% | -4.31% |
| R24-K@v2 | 152 | $14,285 | $5,750.83 | $-119.99 | -2.1% | -2.87% |
| LG24-K@v2 | 64 | $6,400 | $2,505.33 | $75.19 | +3.0% | -1.00% |
| LG12-K@v2 | 72 | $7,200 | $3,244.06 | $-673.34 | -20.8% | -4.05% |

## Kalshi rules split by spread at the decision (tight = 2 cents or less)

| Rule | Tight: bets, CLV, t | Wide: bets, CLV, t |
|---|---|---|
| R24-K@v1 | 74, -3.57%, t -3.42 | 124, -3.78%, t -5.16 |
| GAP24-K@v1 | 47, -3.84%, t -3.70 | 63, -5.37%, t -5.64 |
| R24-K@v2 | 65, -3.12%, t -2.88 | 99, -4.32%, t -4.88 |
| LG24-K@v2 | 33, -4.29%, t -2.85 | 37, -1.73%, t -1.12 |
| LG12-K@v2 | 64, -3.31%, t -4.10 | 14, +1.81%, t 0.74 |

## Is the market still moving toward the model? (all target games with a Kalshi quote at the decision point)

- v1 at 24h: 581 games, slope 0.02 (t 1.3), price moved toward the model in 47%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 24h: 581 games, slope 0.07 (t 2.4), price moved toward the model in 47%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 12h: 581 games, slope 0.04 (t 2.0), price moved toward the model in 45%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.

## Decisions logged

| Model | Hours | Source | Status | Games |
|---|---|---|---|---|
| v1 | 24h | history | ok | 39 |
| v1 | 24h | live | no_valid_quote | 66 |
| v1 | 24h | live | ok | 580 |
| v1 | 24h | live | stale_ratings | 14 |
| v2 | 12h | history | ok | 27 |
| v2 | 12h | live | no_valid_quote | 113 |
| v2 | 12h | live | ok | 470 |
| v2 | 24h | history | ok | 39 |
| v2 | 24h | live | no_valid_quote | 66 |
| v2 | 24h | live | ok | 580 |
| v2 | 24h | live | stale_ratings | 14 |

Columns and method: `paper/README.md`. Raw logs: `paper/log/`.
