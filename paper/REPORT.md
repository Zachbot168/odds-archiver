# Paper trading report, NCAA women's basketball

Updated 2026-12-23 02:41 UTC. Rules: [v1](RULES-2026-11-30.md), [v2](RULES-2026-11-30-v2.md). Paper bankroll $10,000 per rule, not compounded. Interim numbers are informational; a rule's verdict comes at 150 settled bets or season end.

## Tally per rule

| Rule | Bets | Settled | Staked | Profit | Return | Mean CLV (after fees) | t | Beat close | CLV vs Kalshi close | Fillable at ask | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R24-K@v1 | 169 | 169 | $16,566 | $200 | +1.2% | -3.20% | -4.59 | 32% | -3.20% | 28% of 155 | FAIL |
| GAP24-K@v1 | 96 | 96 | $9,600 | $-71 | -0.7% | -4.49% | -5.53 | 26% | -4.49% | 23% of 87 | interim |
| R24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| GAP24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| R24-K@v2 | 143 | 143 | $13,306 | $113 | +0.8% | -3.39% | -4.34 | 31% | -3.39% | 26% of 131 | interim |
| LG24-K@v2 | 60 | 60 | $6,000 | $379 | +6.3% | -2.37% | -1.88 | 39% | -2.37% | 22% of 54 | interim |
| R24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG12-K@v2 | 67 | 67 | $6,700 | $-1,015 | -15.2% | -1.86% | -1.98 | 44% | -1.86% | 25% of 61 | interim |

## Kalshi rules with the stake capped at the size shown at the ask (live decisions only)

Stake = min(rule stake, contracts shown at the ask x cost). History-rebuilt decisions have no depth and are left out. Informational: the rules and the tally above are unchanged.

| Rule | Live bets settled | Full staked | Capped staked | Capped profit | Capped return | CLV, dollar-weighted (capped) |
|---|---|---|---|---|---|---|
| R24-K@v1 | 152 | $14,923 | $6,143.52 | $380.01 | +6.2% | -1.58% |
| GAP24-K@v1 | 84 | $8,400 | $2,954.88 | $100.83 | +3.4% | -3.39% |
| R24-K@v2 | 128 | $11,993 | $4,661.95 | $224.65 | +4.8% | -1.56% |
| LG24-K@v2 | 53 | $5,300 | $1,981.67 | $143.76 | +7.3% | +0.59% |
| LG12-K@v2 | 60 | $6,000 | $2,686.57 | $-673.56 | -25.1% | -3.41% |

## Kalshi rules split by spread at the decision (tight = 2 cents or less)

| Rule | Tight: bets, CLV, t | Wide: bets, CLV, t |
|---|---|---|
| R24-K@v1 | 52, -2.68%, t -1.88 | 114, -3.43%, t -4.40 |
| GAP24-K@v1 | 33, -3.14%, t -2.24 | 60, -5.23%, t -5.29 |
| R24-K@v2 | 47, -2.25%, t -1.56 | 93, -3.97%, t -4.29 |
| LG24-K@v2 | 23, -3.42%, t -1.65 | 36, -1.69%, t -1.07 |
| LG12-K@v2 | 53, -3.02%, t -3.15 | 13, +2.87%, t 1.20 |

## Is the market still moving toward the model? (all target games with a Kalshi quote at the decision point)

- v1 at 24h: 474 games, slope 0.03 (t 1.4), price moved toward the model in 50%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 24h: 474 games, slope 0.07 (t 2.3), price moved toward the model in 51%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 12h: 474 games, slope 0.04 (t 2.2), price moved toward the model in 49%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.

## Decisions logged

| Model | Hours | Source | Status | Games |
|---|---|---|---|---|
| v1 | 24h | history | ok | 38 |
| v1 | 24h | live | no_valid_quote | 43 |
| v1 | 24h | live | ok | 407 |
| v1 | 24h | live | stale_ratings | 14 |
| v2 | 12h | history | ok | 27 |
| v2 | 12h | live | no_valid_quote | 85 |
| v2 | 12h | live | ok | 389 |
| v2 | 24h | history | ok | 38 |
| v2 | 24h | live | no_valid_quote | 43 |
| v2 | 24h | live | ok | 407 |
| v2 | 24h | live | stale_ratings | 14 |

Columns and method: `paper/README.md`. Raw logs: `paper/log/`.
