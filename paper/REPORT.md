# Paper trading report, NCAA women's basketball

Updated 2026-12-22 07:01 UTC. Rules: [v1](RULES-2026-11-30.md), [v2](RULES-2026-11-30-v2.md). Paper bankroll $10,000 per rule, not compounded. Interim numbers are informational; a rule's verdict comes at 150 settled bets or season end.

## Tally per rule

| Rule | Bets | Settled | Staked | Profit | Return | Mean CLV (after fees) | t | Beat close | CLV vs Kalshi close | Fillable at ask | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R24-K@v1 | 169 | 166 | $16,266 | $500 | +3.1% | -3.24% | -4.58 | 32% | -3.24% | 28% of 155 | FAIL |
| GAP24-K@v1 | 96 | 95 | $9,500 | $29 | +0.3% | -4.50% | -5.49 | 26% | -4.50% | 23% of 87 | interim |
| R24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| GAP24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| R24-K@v2 | 143 | 140 | $13,006 | $227 | +1.7% | -3.46% | -4.33 | 31% | -3.46% | 26% of 131 | interim |
| LG24-K@v2 | 60 | 60 | $6,000 | $379 | +6.3% | -2.37% | -1.88 | 39% | -2.37% | 22% of 54 | interim |
| R24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG12-K@v2 | 67 | 67 | $6,700 | $-1,015 | -15.2% | -1.86% | -1.98 | 44% | -1.86% | 25% of 61 | interim |

## Kalshi rules with the stake capped at the size shown at the ask (live decisions only)

Stake = min(rule stake, contracts shown at the ask x cost). History-rebuilt decisions have no depth and are left out. Informational: the rules and the tally above are unchanged.

| Rule | Live bets settled | Full staked | Capped staked | Capped profit | Capped return | CLV, dollar-weighted (capped) |
|---|---|---|---|---|---|---|
| R24-K@v1 | 149 | $14,623 | $6,104.66 | $418.87 | +6.9% | -1.59% |
| GAP24-K@v1 | 83 | $8,300 | $2,942.43 | $113.29 | +3.9% | -3.39% |
| R24-K@v2 | 125 | $11,693 | $4,638.41 | $228.19 | +4.9% | -1.56% |
| LG24-K@v2 | 53 | $5,300 | $1,981.67 | $143.76 | +7.3% | +0.59% |
| LG12-K@v2 | 60 | $6,000 | $2,686.57 | $-673.56 | -25.1% | -3.41% |

## Kalshi rules split by spread at the decision (tight = 2 cents or less)

| Rule | Tight: bets, CLV, t | Wide: bets, CLV, t |
|---|---|---|
| R24-K@v1 | 49, -2.79%, t -1.85 | 114, -3.43%, t -4.40 |
| GAP24-K@v1 | 32, -3.14%, t -2.17 | 60, -5.23%, t -5.29 |
| R24-K@v2 | 44, -2.37%, t -1.54 | 93, -3.97%, t -4.29 |
| LG24-K@v2 | 23, -3.42%, t -1.65 | 36, -1.69%, t -1.07 |
| LG12-K@v2 | 53, -3.02%, t -3.15 | 13, +2.87%, t 1.20 |

## Is the market still moving toward the model? (all target games with a Kalshi quote at the decision point)

- v1 at 24h: 458 games, slope 0.03 (t 1.4), price moved toward the model in 50%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 24h: 458 games, slope 0.07 (t 2.3), price moved toward the model in 52%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 12h: 458 games, slope 0.04 (t 2.1), price moved toward the model in 50%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.

## Decisions logged

| Model | Hours | Source | Status | Games |
|---|---|---|---|---|
| v1 | 24h | history | ok | 38 |
| v1 | 24h | live | no_valid_quote | 43 |
| v1 | 24h | live | ok | 406 |
| v1 | 24h | live | stale_ratings | 14 |
| v2 | 12h | history | ok | 27 |
| v2 | 12h | live | no_valid_quote | 84 |
| v2 | 12h | live | ok | 383 |
| v2 | 24h | history | ok | 38 |
| v2 | 24h | live | no_valid_quote | 43 |
| v2 | 24h | live | ok | 406 |
| v2 | 24h | live | stale_ratings | 14 |

Columns and method: `paper/README.md`. Raw logs: `paper/log/`.
