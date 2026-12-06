# Paper trading report, NCAA women's basketball

Updated 2026-12-06 23:01 UTC. Rules: [v1](RULES-2026-11-30.md), [v2](RULES-2026-11-30-v2.md). Paper bankroll $10,000 per rule, not compounded. Interim numbers are informational; a rule's verdict comes at 150 settled bets or season end.

## Tally per rule

| Rule | Bets | Settled | Staked | Profit | Return | Mean CLV (after fees) | t | Beat close | CLV vs Kalshi close | Fillable at ask | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R24-K@v1 | 63 | 61 | $5,908 | $-376 | -6.4% | -2.83% | -2.23 | 41% | -2.83% | 27% of 49 | interim |
| GAP24-K@v1 | 32 | 30 | $3,000 | $-356 | -11.9% | -3.71% | -2.17 | 40% | -3.71% | 22% of 23 | interim |
| R24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| GAP24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| R24-K@v2 | 57 | 55 | $5,164 | $-173 | -3.3% | -2.86% | -2.14 | 42% | -2.86% | 22% of 45 | interim |
| LG24-K@v2 | 25 | 23 | $2,300 | $352 | +15.3% | -1.03% | -0.56 | 52% | -1.03% | 26% of 19 | interim |
| R24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG12-K@v2 | 29 | 28 | $2,800 | $-486 | -17.4% | -1.29% | -0.86 | 50% | -1.29% | 22% of 23 | interim |

## Kalshi rules with the stake capped at the size shown at the ask (live decisions only)

Stake = min(rule stake, contracts shown at the ask x cost). History-rebuilt decisions have no depth and are left out. Informational: the rules and the tally above are unchanged.

| Rule | Live bets settled | Full staked | Capped staked | Capped profit | Capped return | CLV, dollar-weighted (capped) |
|---|---|---|---|---|---|---|
| R24-K@v1 | 47 | $4,565 | $1,838.07 | $277.56 | +15.1% | +1.06% |
| GAP24-K@v1 | 21 | $2,100 | $824.76 | $263.03 | +31.9% | +1.89% |
| R24-K@v2 | 43 | $4,099 | $1,472.98 | $80.88 | +5.5% | +1.45% |
| LG24-K@v2 | 17 | $1,700 | $691.00 | $235.10 | +34.0% | +3.24% |
| LG12-K@v2 | 22 | $2,200 | $1,022.27 | $-132.34 | -12.9% | -3.03% |

## Kalshi rules split by spread at the decision (tight = 2 cents or less)

| Rule | Tight: bets, CLV, t | Wide: bets, CLV, t |
|---|---|---|
| R24-K@v1 | 12, -1.12%, t -0.25 | 49, -3.25%, t -2.79 |
| GAP24-K@v1 | 6, +1.34%, t 0.34 | 24, -4.98%, t -2.68 |
| R24-K@v2 | 10, +1.76%, t 0.42 | 45, -3.88%, t -2.93 |
| LG24-K@v2 | 6, -0.11%, t -0.04 | 17, -1.36%, t -0.60 |
| LG12-K@v2 | 21, -2.28%, t -1.40 | 7, +1.69%, t 0.50 |

## Is the market still moving toward the model? (all target games with a Kalshi quote at the decision point)

- v1 at 24h: 171 games, slope 0.16 (t 2.8), price moved toward the model in 53%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 24h: 171 games, slope 0.35 (t 5.7), price moved toward the model in 54%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 12h: 171 games, slope 0.26 (t 4.0), price moved toward the model in 56%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.

## Decisions logged

| Model | Hours | Source | Status | Games |
|---|---|---|---|---|
| v1 | 24h | history | ok | 38 |
| v1 | 24h | live | no_valid_quote | 13 |
| v1 | 24h | live | ok | 134 |
| v2 | 12h | history | ok | 27 |
| v2 | 12h | live | no_valid_quote | 22 |
| v2 | 12h | live | ok | 130 |
| v2 | 24h | history | ok | 38 |
| v2 | 24h | live | no_valid_quote | 13 |
| v2 | 24h | live | ok | 134 |

Columns and method: `paper/README.md`. Raw logs: `paper/log/`.
