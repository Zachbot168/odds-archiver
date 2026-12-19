# Paper trading report, NCAA women's basketball

Updated 2026-12-19 23:15 UTC. Rules: [v1](RULES-2026-11-30.md), [v2](RULES-2026-11-30-v2.md). Paper bankroll $10,000 per rule, not compounded. Interim numbers are informational; a rule's verdict comes at 150 settled bets or season end.

## Tally per rule

| Rule | Bets | Settled | Staked | Profit | Return | Mean CLV (after fees) | t | Beat close | CLV vs Kalshi close | Fillable at ask | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R24-K@v1 | 158 | 150 | $14,675 | $687 | +4.7% | -3.05% | -3.89 | 34% | -3.05% | 29% of 144 | interim |
| GAP24-K@v1 | 88 | 84 | $8,400 | $183 | +2.2% | -4.36% | -4.68 | 28% | -4.36% | 23% of 79 | interim |
| R24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| GAP24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| R24-K@v2 | 133 | 128 | $11,894 | $217 | +1.8% | -3.02% | -3.47 | 35% | -3.02% | 26% of 121 | interim |
| LG24-K@v2 | 56 | 55 | $5,500 | $428 | +7.8% | -1.83% | -1.34 | 43% | -1.83% | 22% of 50 | interim |
| R24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG12-K@v2 | 61 | 61 | $6,100 | $-689 | -11.3% | -1.83% | -1.76 | 46% | -1.83% | 27% of 55 | interim |

## Kalshi rules with the stake capped at the size shown at the ask (live decisions only)

Stake = min(rule stake, contracts shown at the ask x cost). History-rebuilt decisions have no depth and are left out. Informational: the rules and the tally above are unchanged.

| Rule | Live bets settled | Full staked | Capped staked | Capped profit | Capped return | CLV, dollar-weighted (capped) |
|---|---|---|---|---|---|---|
| R24-K@v1 | 131 | $12,832 | $5,291.31 | $550.92 | +10.4% | -0.90% |
| GAP24-K@v1 | 70 | $7,000 | $2,356.08 | $274.72 | +11.7% | -2.55% |
| R24-K@v2 | 111 | $10,433 | $3,949.39 | $265.58 | +6.7% | -0.58% |
| LG24-K@v2 | 47 | $4,700 | $1,795.43 | $159.60 | +8.9% | +1.64% |
| LG12-K@v2 | 53 | $5,300 | $2,509.04 | $-501.03 | -20.0% | -3.55% |

## Kalshi rules split by spread at the decision (tight = 2 cents or less)

| Rule | Tight: bets, CLV, t | Wide: bets, CLV, t |
|---|---|---|
| R24-K@v1 | 43, -2.78%, t -1.63 | 102, -3.16%, t -3.69 |
| GAP24-K@v1 | 27, -2.97%, t -1.76 | 52, -5.08%, t -4.59 |
| R24-K@v2 | 39, -1.70%, t -1.02 | 84, -3.63%, t -3.59 |
| LG24-K@v2 | 20, -3.19%, t -1.34 | 33, -1.01%, t -0.61 |
| LG12-K@v2 | 46, -3.16%, t -2.91 | 13, +2.87%, t 1.20 |

## Is the market still moving toward the model? (all target games with a Kalshi quote at the decision point)

- v1 at 24h: 391 games, slope 0.08 (t 2.9), price moved toward the model in 53%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 24h: 391 games, slope 0.23 (t 5.0), price moved toward the model in 55%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 12h: 391 games, slope 0.13 (t 3.5), price moved toward the model in 51%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.

## Decisions logged

| Model | Hours | Source | Status | Games |
|---|---|---|---|---|
| v1 | 24h | history | ok | 38 |
| v1 | 24h | live | no_valid_quote | 39 |
| v1 | 24h | live | ok | 365 |
| v1 | 24h | live | stale_ratings | 9 |
| v2 | 12h | history | ok | 27 |
| v2 | 12h | live | no_valid_quote | 66 |
| v2 | 12h | live | ok | 330 |
| v2 | 24h | history | ok | 38 |
| v2 | 24h | live | no_valid_quote | 39 |
| v2 | 24h | live | ok | 365 |
| v2 | 24h | live | stale_ratings | 9 |

Columns and method: `paper/README.md`. Raw logs: `paper/log/`.
