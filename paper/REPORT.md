# Paper trading report, NCAA women's basketball

Updated 2026-12-06 21:01 UTC. Rules: [v1](RULES-2026-11-30.md), [v2](RULES-2026-11-30-v2.md). Paper bankroll $10,000 per rule, not compounded. Interim numbers are informational; a rule's verdict comes at 150 settled bets or season end.

## Tally per rule

| Rule | Bets | Settled | Staked | Profit | Return | Mean CLV (after fees) | t | Beat close | CLV vs Kalshi close | Fillable at ask | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R24-K@v1 | 63 | 59 | $5,708 | $-328 | -5.8% | -2.47% | -1.85 | 41% | -2.47% | 27% of 49 | interim |
| GAP24-K@v1 | 32 | 29 | $2,900 | $-256 | -8.8% | -3.41% | -1.94 | 39% | -3.41% | 22% of 23 | interim |
| R24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| GAP24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| R24-K@v2 | 57 | 53 | $4,994 | $-154 | -3.1% | -2.70% | -1.93 | 41% | -2.70% | 22% of 45 | interim |
| LG24-K@v2 | 25 | 23 | $2,300 | $352 | +15.3% | -1.14% | -0.60 | 50% | -1.14% | 26% of 19 | interim |
| R24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG12-K@v2 | 29 | 28 | $2,800 | $-486 | -17.4% | -1.39% | -0.90 | 48% | -1.39% | 22% of 23 | interim |

## Kalshi rules with the stake capped at the size shown at the ask (live decisions only)

Stake = min(rule stake, contracts shown at the ask x cost). History-rebuilt decisions have no depth and are left out. Informational: the rules and the tally above are unchanged.

| Rule | Live bets settled | Full staked | Capped staked | Capped profit | Capped return | CLV, dollar-weighted (capped) |
|---|---|---|---|---|---|---|
| R24-K@v1 | 42 | $4,065 | $1,709.86 | $216.72 | +12.7% | +1.05% |
| GAP24-K@v1 | 19 | $1,900 | $722.56 | $179.18 | +24.8% | +2.02% |
| R24-K@v2 | 39 | $3,728 | $1,345.50 | $21.31 | +1.6% | +1.46% |
| LG24-K@v2 | 16 | $1,600 | $591.00 | $149.04 | +25.2% | +3.55% |
| LG12-K@v2 | 21 | $2,100 | $922.27 | $-218.39 | -23.7% | -3.51% |

## Kalshi rules split by spread at the decision (tight = 2 cents or less)

| Rule | Tight: bets, CLV, t | Wide: bets, CLV, t |
|---|---|---|
| R24-K@v1 | 12, -1.12%, t -0.25 | 44, -2.83%, t -2.35 |
| GAP24-K@v1 | 6, +1.34%, t 0.34 | 22, -4.70%, t -2.45 |
| R24-K@v2 | 10, +1.76%, t 0.42 | 41, -3.79%, t -2.71 |
| LG24-K@v2 | 6, -0.11%, t -0.04 | 16, -1.53%, t -0.63 |
| LG12-K@v2 | 20, -2.46%, t -1.45 | 7, +1.69%, t 0.50 |

## Is the market still moving toward the model? (all target games with a Kalshi quote at the decision point)

- v1 at 24h: 154 games, slope 0.13 (t 2.4), price moved toward the model in 56%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 24h: 154 games, slope 0.34 (t 5.1), price moved toward the model in 56%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 12h: 154 games, slope 0.24 (t 3.6), price moved toward the model in 58%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.

## Decisions logged

| Model | Hours | Source | Status | Games |
|---|---|---|---|---|
| v1 | 24h | history | ok | 38 |
| v1 | 24h | live | no_valid_quote | 12 |
| v1 | 24h | live | ok | 131 |
| v2 | 12h | history | ok | 27 |
| v2 | 12h | live | no_valid_quote | 22 |
| v2 | 12h | live | ok | 130 |
| v2 | 24h | history | ok | 38 |
| v2 | 24h | live | no_valid_quote | 12 |
| v2 | 24h | live | ok | 131 |

Columns and method: `paper/README.md`. Raw logs: `paper/log/`.
