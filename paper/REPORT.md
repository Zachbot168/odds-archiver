# Paper trading report, NCAA women's basketball

Updated 2026-12-05 21:58 UTC. Rules: [v1](RULES-2026-11-30.md), [v2](RULES-2026-11-30-v2.md). Paper bankroll $10,000 per rule, not compounded. Interim numbers are informational; a rule's verdict comes at 150 settled bets or season end.

## Tally per rule

| Rule | Bets | Settled | Staked | Profit | Return | Mean CLV (after fees) | t | Beat close | CLV vs Kalshi close | Fillable at ask | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R24-K@v1 | 63 | 40 | $3,842 | $-559 | -14.6% | -1.03% | -0.74 | 47% | -1.03% | 27% of 49 | interim |
| GAP24-K@v1 | 32 | 21 | $2,100 | $-465 | -22.2% | -0.47% | -0.22 | 56% | -0.47% | 22% of 23 | interim |
| R24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| GAP24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| R24-K@v2 | 57 | 39 | $3,654 | $-235 | -6.4% | -2.60% | -1.56 | 45% | -2.60% | 22% of 45 | interim |
| LG24-K@v2 | 25 | 15 | $1,500 | $5 | +0.4% | +3.08% | 1.75 | 71% | +3.08% | 26% of 19 | interim |
| R24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG12-K@v2 | 23 | 19 | $1,900 | $-487 | -25.6% | -0.46% | -0.23 | 50% | -0.46% | 12% of 17 | interim |

## Kalshi rules with the stake capped at the size shown at the ask (live decisions only)

Stake = min(rule stake, contracts shown at the ask x cost). History-rebuilt decisions have no depth and are left out. Informational: the rules and the tally above are unchanged.

| Rule | Live bets settled | Full staked | Capped staked | Capped profit | Capped return | CLV, dollar-weighted (capped) |
|---|---|---|---|---|---|---|
| R24-K@v1 | 20 | $1,914 | $1,003.93 | $57.98 | +5.8% | +3.23% |
| GAP24-K@v1 | 9 | $900 | $375.07 | $21.49 | +5.7% | +5.83% |
| R24-K@v2 | 21 | $1,989 | $861.45 | $-72.10 | -8.4% | +3.27% |
| LG24-K@v2 | 8 | $800 | $347.54 | $-7.41 | -2.1% | +8.73% |
| LG12-K@v2 | 8 | $800 | $379.39 | $-8.57 | -2.3% | -1.91% |

## Kalshi rules split by spread at the decision (tight = 2 cents or less)

| Rule | Tight: bets, CLV, t | Wide: bets, CLV, t |
|---|---|---|
| R24-K@v1 | 7, +0.42%, t 0.12 | 27, -1.41%, t -0.93 |
| GAP24-K@v1 | 4, +5.88%, t 2.03 | 14, -2.28%, t -0.96 |
| R24-K@v2 | 6, -0.00%, t -0.00 | 27, -3.17%, t -1.75 |
| LG24-K@v2 | 3, +3.08%, t 2.96 | 11, +3.09%, t 1.37 |
| LG12-K@v2 | 9, -0.59%, t -0.29 | 5, -0.22%, t -0.05 |

## Is the market still moving toward the model? (all target games with a Kalshi quote at the decision point)

- v1 at 24h: 100 games, slope 0.16 (t 2.2), price moved toward the model in 57%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 24h: 100 games, slope 0.43 (t 5.3), price moved toward the model in 60%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 12h: 100 games, slope 0.30 (t 3.4), price moved toward the model in 58%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.

## Decisions logged

| Model | Hours | Source | Status | Games |
|---|---|---|---|---|
| v1 | 24h | history | ok | 38 |
| v1 | 24h | live | no_valid_quote | 12 |
| v1 | 24h | live | ok | 129 |
| v2 | 12h | history | ok | 27 |
| v2 | 12h | live | no_valid_quote | 18 |
| v2 | 12h | live | ok | 98 |
| v2 | 24h | history | ok | 38 |
| v2 | 24h | live | no_valid_quote | 12 |
| v2 | 24h | live | ok | 129 |

Columns and method: `paper/README.md`. Raw logs: `paper/log/`.
