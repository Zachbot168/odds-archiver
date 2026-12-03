# Paper trading report, NCAA women's basketball

Updated 2026-12-03 01:00 UTC. Rules: [v1](RULES-2026-11-30.md), [v2](RULES-2026-11-30-v2.md). Paper bankroll $10,000 per rule, not compounded. Interim numbers are informational; a rule's verdict comes at 150 settled bets or season end.

## Tally per rule

| Rule | Bets | Settled | Staked | Profit | Return | Mean CLV (after fees) | t | Beat close | CLV vs Kalshi close | Fillable at ask | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R24-K@v1 | 21 | 9 | $900 | $-231 | -25.6% | -2.27% | -0.68 | 56% | -2.27% | 38% of 16 | interim |
| GAP24-K@v1 | 13 | 7 | $700 | $-147 | -21.0% | -2.90% | -0.67 | 57% | -2.90% | 22% of 9 | interim |
| R24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| GAP24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| R24-K@v2 | 22 | 9 | $780 | $-227 | -29.1% | -3.12% | -0.91 | 56% | -3.12% | 24% of 17 | interim |
| LG24-K@v2 | 8 | 4 | $400 | $19 | +4.6% | +5.45% | 1.90 | 100% | +5.45% | 33% of 6 | interim |
| R24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG12-K@v2 | 7 | 6 | $600 | $-39 | -6.5% | +2.18% | 0.40 | 75% | +2.18% | 20% of 5 | interim |

## Kalshi rules with the stake capped at the size shown at the ask (live decisions only)

Stake = min(rule stake, contracts shown at the ask x cost). History-rebuilt decisions have no depth and are left out. Informational: the rules and the tally above are unchanged.

| Rule | Live bets settled | Full staked | Capped staked | Capped profit | Capped return | CLV, dollar-weighted (capped) |
|---|---|---|---|---|---|---|
| R24-K@v1 | 4 | $400 | $143.03 | $20.72 | +14.5% | -0.42% |
| GAP24-K@v1 | 3 | $300 | $43.03 | $4.29 | +10.0% | +2.37% |
| R24-K@v2 | 4 | $354 | $44.00 | $3.32 | +7.5% | +2.12% |
| LG24-K@v2 | 2 | $200 | $42.65 | $4.67 | +10.9% | +2.48% |
| LG12-K@v2 | 2 | $200 | $36.28 | $13.72 | +37.8% | +10.45% |

## Kalshi rules split by spread at the decision (tight = 2 cents or less)

| Rule | Tight: bets, CLV, t | Wide: bets, CLV, t |
|---|---|---|
| R24-K@v1 | 3, +0.96%, t 0.67 | 6, -3.89%, t -0.78 |
| GAP24-K@v1 | 2 | 5, -4.95%, t -0.83 |
| R24-K@v2 | 2 | 7, -4.65%, t -1.09 |
| LG24-K@v2 | 2 | 2 |
| LG12-K@v2 | 3, -0.61%, t -0.09 | 1 |

## Is the market still moving toward the model? (all target games with a Kalshi quote at the decision point)

- v1 at 24h: 22 games, slope 0.37 (t 2.3), price moved toward the model in 59%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 24h: 22 games, slope 0.56 (t 3.9), price moved toward the model in 55%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 12h: 22 games, slope 0.47 (t 3.1), price moved toward the model in 59%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.

## Decisions logged

| Model | Hours | Source | Status | Games |
|---|---|---|---|---|
| v1 | 24h | history | ok | 12 |
| v1 | 24h | live | no_valid_quote | 2 |
| v1 | 24h | live | ok | 46 |
| v2 | 12h | history | ok | 12 |
| v2 | 12h | live | no_valid_quote | 7 |
| v2 | 12h | live | ok | 33 |
| v2 | 24h | history | ok | 12 |
| v2 | 24h | live | no_valid_quote | 2 |
| v2 | 24h | live | ok | 46 |

Columns and method: `paper/README.md`. Raw logs: `paper/log/`.
