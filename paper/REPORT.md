# Paper trading report, NCAA women's basketball

Updated 2026-12-03 21:01 UTC. Rules: [v1](RULES-2026-11-30.md), [v2](RULES-2026-11-30-v2.md). Paper bankroll $10,000 per rule, not compounded. Interim numbers are informational; a rule's verdict comes at 150 settled bets or season end.

## Tally per rule

| Rule | Bets | Settled | Staked | Profit | Return | Mean CLV (after fees) | t | Beat close | CLV vs Kalshi close | Fillable at ask | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R24-K@v1 | 30 | 23 | $2,212 | $-492 | -22.3% | -2.66% | -1.64 | 39% | -2.66% | 38% of 16 | interim |
| GAP24-K@v1 | 18 | 13 | $1,300 | $-474 | -36.4% | -2.38% | -0.96 | 46% | -2.38% | 22% of 9 | interim |
| R24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| GAP24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| R24-K@v2 | 29 | 18 | $1,620 | $-503 | -31.0% | -3.28% | -1.64 | 39% | -3.28% | 24% of 17 | interim |
| LG24-K@v2 | 12 | 8 | $800 | $23 | +2.9% | +3.29% | 1.93 | 75% | +3.29% | 33% of 6 | interim |
| R24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG12-K@v2 | 9 | 8 | $800 | $-239 | -29.8% | +1.09% | 0.41 | 75% | +1.09% | 14% of 7 | interim |

## Kalshi rules with the stake capped at the size shown at the ask (live decisions only)

Stake = min(rule stake, contracts shown at the ask x cost). History-rebuilt decisions have no depth and are left out. Informational: the rules and the tally above are unchanged.

| Rule | Live bets settled | Full staked | Capped staked | Capped profit | Capped return | CLV, dollar-weighted (capped) |
|---|---|---|---|---|---|---|
| R24-K@v1 | 9 | $869 | $359.65 | $65.22 | +18.1% | +0.37% |
| GAP24-K@v1 | 4 | $400 | $95.30 | $-47.98 | -50.3% | -0.25% |
| R24-K@v2 | 6 | $554 | $96.90 | $-48.58 | -50.1% | -0.35% |
| LG24-K@v2 | 2 | $200 | $42.65 | $4.67 | +10.9% | +2.48% |
| LG12-K@v2 | 6 | $600 | $300.46 | $-103.46 | -34.4% | +0.62% |

## Kalshi rules split by spread at the decision (tight = 2 cents or less)

| Rule | Tight: bets, CLV, t | Wide: bets, CLV, t |
|---|---|---|
| R24-K@v1 | 5, -1.90%, t -0.48 | 18, -2.88%, t -1.58 |
| GAP24-K@v1 | 3, +3.08%, t 2.96 | 10, -4.02%, t -1.31 |
| R24-K@v2 | 4, -1.97%, t -0.39 | 14, -3.66%, t -1.64 |
| LG24-K@v2 | 3, +3.08%, t 2.96 | 5, +3.42%, t 1.22 |
| LG12-K@v2 | 5, +0.43%, t 0.12 | 3, +2.18%, t 0.49 |

## Is the market still moving toward the model? (all target games with a Kalshi quote at the decision point)

- v1 at 24h: 56 games, slope 0.16 (t 1.6), price moved toward the model in 57%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 24h: 56 games, slope 0.29 (t 2.0), price moved toward the model in 61%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 12h: 56 games, slope 0.16 (t 1.0), price moved toward the model in 55%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.

## Decisions logged

| Model | Hours | Source | Status | Games |
|---|---|---|---|---|
| v1 | 24h | history | ok | 38 |
| v1 | 24h | live | no_valid_quote | 2 |
| v1 | 24h | live | ok | 48 |
| v2 | 12h | history | ok | 12 |
| v2 | 12h | live | no_valid_quote | 7 |
| v2 | 12h | live | ok | 54 |
| v2 | 24h | history | ok | 38 |
| v2 | 24h | live | no_valid_quote | 2 |
| v2 | 24h | live | ok | 48 |

Columns and method: `paper/README.md`. Raw logs: `paper/log/`.
