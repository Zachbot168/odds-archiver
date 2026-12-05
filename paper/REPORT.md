# Paper trading report, NCAA women's basketball

Updated 2026-12-05 19:00 UTC. Rules: [v1](RULES-2026-11-30.md), [v2](RULES-2026-11-30-v2.md). Paper bankroll $10,000 per rule, not compounded. Interim numbers are informational; a rule's verdict comes at 150 settled bets or season end.

## Tally per rule

| Rule | Bets | Settled | Staked | Profit | Return | Mean CLV (after fees) | t | Beat close | CLV vs Kalshi close | Fillable at ask | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R24-K@v1 | 61 | 31 | $2,957 | $-269 | -9.1% | -0.88% | -0.58 | 48% | -0.88% | 28% of 47 | interim |
| GAP24-K@v1 | 30 | 18 | $1,800 | $-292 | -16.2% | -0.47% | -0.22 | 56% | -0.47% | 24% of 21 | interim |
| R24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| GAP24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| R24-K@v2 | 55 | 31 | $2,854 | $-30 | -1.1% | -2.57% | -1.45 | 45% | -2.57% | 23% of 43 | interim |
| LG24-K@v2 | 23 | 13 | $1,300 | $-9 | -0.7% | +3.19% | 1.68 | 69% | +3.19% | 29% of 17 | interim |
| R24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG12-K@v2 | 23 | 13 | $1,300 | $-332 | -25.6% | -0.45% | -0.21 | 54% | -0.45% | 12% of 17 | interim |

## Kalshi rules with the stake capped at the size shown at the ask (live decisions only)

Stake = min(rule stake, contracts shown at the ask x cost). History-rebuilt decisions have no depth and are left out. Informational: the rules and the tally above are unchanged.

| Rule | Live bets settled | Full staked | Capped staked | Capped profit | Capped return | CLV, dollar-weighted (capped) |
|---|---|---|---|---|---|---|
| R24-K@v1 | 17 | $1,614 | $884.19 | $175.72 | +19.9% | +4.58% |
| GAP24-K@v1 | 9 | $900 | $375.07 | $21.49 | +5.7% | +5.83% |
| R24-K@v2 | 19 | $1,789 | $760.52 | $26.84 | +3.5% | +4.72% |
| LG24-K@v2 | 7 | $700 | $346.60 | $-8.48 | -2.4% | +8.75% |
| LG12-K@v2 | 7 | $700 | $360.38 | $-29.38 | -8.2% | -1.98% |

## Kalshi rules split by spread at the decision (tight = 2 cents or less)

| Rule | Tight: bets, CLV, t | Wide: bets, CLV, t |
|---|---|---|
| R24-K@v1 | 6, +0.80%, t 0.19 | 25, -1.28%, t -0.79 |
| GAP24-K@v1 | 4, +5.88%, t 2.03 | 14, -2.28%, t -0.96 |
| R24-K@v2 | 6, -0.00%, t -0.00 | 25, -3.18%, t -1.63 |
| LG24-K@v2 | 3, +3.08%, t 2.96 | 10, +3.23%, t 1.30 |
| LG12-K@v2 | 8, -0.60%, t -0.26 | 5, -0.22%, t -0.05 |

## Is the market still moving toward the model? (all target games with a Kalshi quote at the decision point)

- v1 at 24h: 95 games, slope 0.15 (t 2.1), price moved toward the model in 56%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 24h: 95 games, slope 0.43 (t 5.2), price moved toward the model in 61%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 12h: 95 games, slope 0.29 (t 3.1), price moved toward the model in 58%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.

## Decisions logged

| Model | Hours | Source | Status | Games |
|---|---|---|---|---|
| v1 | 24h | history | ok | 38 |
| v1 | 24h | live | no_valid_quote | 12 |
| v1 | 24h | live | ok | 127 |
| v2 | 12h | history | ok | 27 |
| v2 | 12h | live | no_valid_quote | 18 |
| v2 | 12h | live | ok | 98 |
| v2 | 24h | history | ok | 38 |
| v2 | 24h | live | no_valid_quote | 12 |
| v2 | 24h | live | ok | 127 |

Columns and method: `paper/README.md`. Raw logs: `paper/log/`.
