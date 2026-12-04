# Paper trading report, NCAA women's basketball

Updated 2026-12-04 21:01 UTC. Rules: [v1](RULES-2026-11-30.md), [v2](RULES-2026-11-30-v2.md). Paper bankroll $10,000 per rule, not compounded. Interim numbers are informational; a rule's verdict comes at 150 settled bets or season end.

## Tally per rule

| Rule | Bets | Settled | Staked | Profit | Return | Mean CLV (after fees) | t | Beat close | CLV vs Kalshi close | Fillable at ask | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R24-K@v1 | 51 | 30 | $2,857 | $-309 | -10.8% | -1.14% | -0.74 | 47% | -1.14% | 32% of 37 | interim |
| GAP24-K@v1 | 25 | 18 | $1,800 | $-292 | -16.2% | -0.47% | -0.22 | 56% | -0.47% | 25% of 16 | interim |
| R24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| GAP24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| R24-K@v2 | 47 | 29 | $2,720 | $-118 | -4.3% | -2.77% | -1.49 | 45% | -2.77% | 26% of 35 | interim |
| LG24-K@v2 | 19 | 12 | $1,200 | $-49 | -4.0% | +2.87% | 1.41 | 67% | +2.87% | 31% of 13 | interim |
| R24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG12-K@v2 | 13 | 13 | $1,300 | $-332 | -25.6% | -0.45% | -0.21 | 54% | -0.45% | 14% of 7 | interim |

## Kalshi rules with the stake capped at the size shown at the ask (live decisions only)

Stake = min(rule stake, contracts shown at the ask x cost). History-rebuilt decisions have no depth and are left out. Informational: the rules and the tally above are unchanged.

| Rule | Live bets settled | Full staked | Capped staked | Capped profit | Capped return | CLV, dollar-weighted (capped) |
|---|---|---|---|---|---|---|
| R24-K@v1 | 16 | $1,514 | $784.19 | $135.80 | +17.3% | +4.27% |
| GAP24-K@v1 | 9 | $900 | $375.07 | $21.49 | +5.7% | +5.83% |
| R24-K@v2 | 17 | $1,654 | $660.10 | $-13.66 | -2.1% | +4.37% |
| LG24-K@v2 | 6 | $600 | $246.60 | $-48.40 | -19.6% | +9.44% |
| LG12-K@v2 | 7 | $700 | $360.38 | $-29.38 | -8.2% | -1.98% |

## Kalshi rules split by spread at the decision (tight = 2 cents or less)

| Rule | Tight: bets, CLV, t | Wide: bets, CLV, t |
|---|---|---|
| R24-K@v1 | 6, +0.80%, t 0.19 | 24, -1.62%, t -0.98 |
| GAP24-K@v1 | 4, +5.88%, t 2.03 | 14, -2.28%, t -0.96 |
| R24-K@v2 | 5, +1.29%, t 0.25 | 24, -3.61%, t -1.82 |
| LG24-K@v2 | 3, +3.08%, t 2.96 | 9, +2.81%, t 1.03 |
| LG12-K@v2 | 8, -0.60%, t -0.26 | 5, -0.22%, t -0.05 |

## Is the market still moving toward the model? (all target games with a Kalshi quote at the decision point)

- v1 at 24h: 87 games, slope 0.14 (t 1.8), price moved toward the model in 55%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 24h: 87 games, slope 0.42 (t 4.4), price moved toward the model in 63%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 12h: 87 games, slope 0.28 (t 2.8), price moved toward the model in 56%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.

## Decisions logged

| Model | Hours | Source | Status | Games |
|---|---|---|---|---|
| v1 | 24h | history | ok | 38 |
| v1 | 24h | live | no_valid_quote | 10 |
| v1 | 24h | live | ok | 93 |
| v2 | 12h | history | ok | 27 |
| v2 | 12h | live | no_valid_quote | 9 |
| v2 | 12h | live | ok | 60 |
| v2 | 24h | history | ok | 38 |
| v2 | 24h | live | no_valid_quote | 10 |
| v2 | 24h | live | ok | 93 |

Columns and method: `paper/README.md`. Raw logs: `paper/log/`.
