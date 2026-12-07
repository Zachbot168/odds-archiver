# Paper trading report, NCAA women's basketball

Updated 2026-12-07 07:01 UTC. Rules: [v1](RULES-2026-11-30.md), [v2](RULES-2026-11-30-v2.md). Paper bankroll $10,000 per rule, not compounded. Interim numbers are informational; a rule's verdict comes at 150 settled bets or season end.

## Tally per rule

| Rule | Bets | Settled | Staked | Profit | Return | Mean CLV (after fees) | t | Beat close | CLV vs Kalshi close | Fillable at ask | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R24-K@v1 | 64 | 63 | $6,108 | $-347 | -5.7% | -3.24% | -2.52 | 40% | -3.24% | 28% of 50 | interim |
| GAP24-K@v1 | 33 | 32 | $3,200 | $-328 | -10.2% | -4.47% | -2.56 | 38% | -4.47% | 25% of 24 | interim |
| R24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| GAP24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| R24-K@v2 | 58 | 57 | $5,364 | $-144 | -2.7% | -3.31% | -2.45 | 40% | -3.31% | 24% of 46 | interim |
| LG24-K@v2 | 25 | 25 | $2,500 | $381 | +15.2% | -2.21% | -1.13 | 48% | -2.21% | 26% of 19 | interim |
| R24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG12-K@v2 | 29 | 29 | $2,900 | $-357 | -12.3% | -2.13% | -1.28 | 48% | -2.13% | 22% of 23 | interim |

## Kalshi rules with the stake capped at the size shown at the ask (live decisions only)

Stake = min(rule stake, contracts shown at the ask x cost). History-rebuilt decisions have no depth and are left out. Informational: the rules and the tally above are unchanged.

| Rule | Live bets settled | Full staked | Capped staked | Capped profit | Capped return | CLV, dollar-weighted (capped) |
|---|---|---|---|---|---|---|
| R24-K@v1 | 49 | $4,765 | $1,856.47 | $299.64 | +16.1% | +0.80% |
| GAP24-K@v1 | 23 | $2,300 | $843.17 | $285.11 | +33.8% | +1.30% |
| R24-K@v2 | 45 | $4,299 | $1,491.38 | $102.96 | +6.9% | +1.12% |
| LG24-K@v2 | 19 | $1,900 | $709.41 | $257.18 | +36.3% | +2.51% |
| LG12-K@v2 | 23 | $2,300 | $1,122.27 | $-3.53 | -0.3% | -5.05% |

## Kalshi rules split by spread at the decision (tight = 2 cents or less)

| Rule | Tight: bets, CLV, t | Wide: bets, CLV, t |
|---|---|---|
| R24-K@v1 | 13, -3.01%, t -0.66 | 50, -3.30%, t -2.89 |
| GAP24-K@v1 | 7, -2.52%, t -0.50 | 25, -5.01%, t -2.81 |
| R24-K@v2 | 11, -0.73%, t -0.16 | 46, -3.92%, t -3.03 |
| LG24-K@v2 | 7, -3.76%, t -0.83 | 18, -1.60%, t -0.74 |
| LG12-K@v2 | 22, -3.34%, t -1.78 | 7, +1.69%, t 0.50 |

## Is the market still moving toward the model? (all target games with a Kalshi quote at the decision point)

- v1 at 24h: 173 games, slope 0.15 (t 2.7), price moved toward the model in 53%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 24h: 173 games, slope 0.35 (t 5.7), price moved toward the model in 54%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 12h: 173 games, slope 0.26 (t 3.9), price moved toward the model in 55%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.

## Decisions logged

| Model | Hours | Source | Status | Games |
|---|---|---|---|---|
| v1 | 24h | history | ok | 38 |
| v1 | 24h | live | no_valid_quote | 13 |
| v1 | 24h | live | ok | 136 |
| v2 | 12h | history | ok | 27 |
| v2 | 12h | live | no_valid_quote | 22 |
| v2 | 12h | live | ok | 132 |
| v2 | 24h | history | ok | 38 |
| v2 | 24h | live | no_valid_quote | 13 |
| v2 | 24h | live | ok | 136 |

Columns and method: `paper/README.md`. Raw logs: `paper/log/`.
