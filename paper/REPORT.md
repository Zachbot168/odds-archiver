# Paper trading report, NCAA women's basketball

Updated 2026-12-30 02:53 UTC. Rules: [v1](RULES-2026-11-30.md), [v2](RULES-2026-11-30-v2.md). Paper bankroll $10,000 per rule, not compounded. Interim numbers are informational; a rule's verdict comes at 150 settled bets or season end.

## Tally per rule

| Rule | Bets | Settled | Staked | Profit | Return | Mean CLV (after fees) | t | Beat close | CLV vs Kalshi close | Fillable at ask | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R24-K@v1 | 183 | 174 | $17,066 | $551 | +3.2% | -3.22% | -4.68 | 32% | -3.22% | 30% of 169 | FAIL |
| GAP24-K@v1 | 104 | 100 | $10,000 | $253 | +2.5% | -4.50% | -5.66 | 25% | -4.50% | 25% of 95 | interim |
| R24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| GAP24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| R24-K@v2 | 156 | 148 | $13,745 | $384 | +2.8% | -3.46% | -4.51 | 31% | -3.46% | 28% of 144 | interim |
| LG24-K@v2 | 64 | 62 | $6,200 | $550 | +8.9% | -2.37% | -1.92 | 38% | -2.37% | 24% of 58 | interim |
| R24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG12-K@v2 | 69 | 69 | $6,900 | $-860 | -12.5% | -1.87% | -2.02 | 43% | -1.87% | 25% of 63 | interim |

## Kalshi rules with the stake capped at the size shown at the ask (live decisions only)

Stake = min(rule stake, contracts shown at the ask x cost). History-rebuilt decisions have no depth and are left out. Informational: the rules and the tally above are unchanged.

| Rule | Live bets settled | Full staked | Capped staked | Capped profit | Capped return | CLV, dollar-weighted (capped) |
|---|---|---|---|---|---|---|
| R24-K@v1 | 154 | $15,123 | $6,343.52 | $545.50 | +8.6% | -1.69% |
| GAP24-K@v1 | 86 | $8,600 | $3,154.88 | $266.31 | +8.4% | -3.49% |
| R24-K@v2 | 131 | $12,232 | $4,901.07 | $337.53 | +6.9% | -1.77% |
| LG24-K@v2 | 54 | $5,400 | $2,081.67 | $185.61 | +8.9% | +0.43% |
| LG12-K@v2 | 61 | $6,100 | $2,706.72 | $-665.12 | -24.6% | -3.41% |

## Kalshi rules split by spread at the decision (tight = 2 cents or less)

| Rule | Tight: bets, CLV, t | Wide: bets, CLV, t |
|---|---|---|
| R24-K@v1 | 54, -2.76%, t -2.01 | 114, -3.43%, t -4.40 |
| GAP24-K@v1 | 35, -3.24%, t -2.45 | 60, -5.23%, t -5.29 |
| R24-K@v2 | 49, -2.36%, t -1.71 | 94, -4.03%, t -4.39 |
| LG24-K@v2 | 24, -3.40%, t -1.71 | 36, -1.69%, t -1.07 |
| LG12-K@v2 | 54, -3.01%, t -3.21 | 13, +2.87%, t 1.20 |

## Is the market still moving toward the model? (all target games with a Kalshi quote at the decision point)

- v1 at 24h: 494 games, slope 0.02 (t 1.2), price moved toward the model in 49%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 24h: 494 games, slope 0.07 (t 2.3), price moved toward the model in 50%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 12h: 494 games, slope 0.04 (t 2.1), price moved toward the model in 48%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.

## Decisions logged

| Model | Hours | Source | Status | Games |
|---|---|---|---|---|
| v1 | 24h | history | ok | 39 |
| v1 | 24h | live | no_valid_quote | 48 |
| v1 | 24h | live | ok | 452 |
| v1 | 24h | live | stale_ratings | 14 |
| v2 | 12h | history | ok | 27 |
| v2 | 12h | live | no_valid_quote | 90 |
| v2 | 12h | live | ok | 406 |
| v2 | 24h | history | ok | 39 |
| v2 | 24h | live | no_valid_quote | 48 |
| v2 | 24h | live | ok | 452 |
| v2 | 24h | live | stale_ratings | 14 |

Columns and method: `paper/README.md`. Raw logs: `paper/log/`.
