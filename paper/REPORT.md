# Paper trading report, NCAA women's basketball

Updated 2026-12-03 05:00 UTC. Rules: [v1](RULES-2026-11-30.md), [v2](RULES-2026-11-30-v2.md). Paper bankroll $10,000 per rule, not compounded. Interim numbers are informational; a rule's verdict comes at 150 settled bets or season end.

## Tally per rule

| Rule | Bets | Settled | Staked | Profit | Return | Mean CLV (after fees) | t | Beat close | CLV vs Kalshi close | Fillable at ask | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R24-K@v1 | 30 | 20 | $1,912 | $-474 | -24.8% | -3.25% | -1.80 | 35% | -3.25% | 38% of 16 | interim |
| GAP24-K@v1 | 18 | 12 | $1,200 | $-374 | -31.1% | -2.38% | -0.88 | 50% | -2.38% | 22% of 9 | interim |
| R24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| GAP24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| R24-K@v2 | 29 | 17 | $1,520 | $-403 | -26.5% | -3.33% | -1.57 | 41% | -3.33% | 24% of 17 | interim |
| LG24-K@v2 | 12 | 8 | $800 | $23 | +2.9% | +3.29% | 1.93 | 75% | +3.29% | 33% of 6 | interim |
| R24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG12-K@v2 | 8 | 7 | $700 | $-139 | -19.8% | +1.03% | 0.33 | 71% | +1.03% | 17% of 6 | interim |

## Kalshi rules with the stake capped at the size shown at the ask (live decisions only)

Stake = min(rule stake, contracts shown at the ask x cost). History-rebuilt decisions have no depth and are left out. Informational: the rules and the tally above are unchanged.

| Rule | Live bets settled | Full staked | Capped staked | Capped profit | Capped return | CLV, dollar-weighted (capped) |
|---|---|---|---|---|---|---|
| R24-K@v1 | 6 | $569 | $205.70 | $55.04 | +26.8% | -1.76% |
| GAP24-K@v1 | 3 | $300 | $43.03 | $4.29 | +10.0% | +2.37% |
| R24-K@v2 | 5 | $454 | $44.63 | $3.69 | +8.3% | +2.07% |
| LG24-K@v2 | 2 | $200 | $42.65 | $4.67 | +10.9% | +2.48% |
| LG12-K@v2 | 5 | $500 | $210.91 | $-13.91 | -6.6% | +0.24% |

## Kalshi rules split by spread at the decision (tight = 2 cents or less)

| Rule | Tight: bets, CLV, t | Wide: bets, CLV, t |
|---|---|---|
| R24-K@v1 | 5, -1.90%, t -0.48 | 15, -3.71%, t -1.77 |
| GAP24-K@v1 | 3, +3.08%, t 2.96 | 9, -4.19%, t -1.23 |
| R24-K@v2 | 4, -1.97%, t -0.39 | 13, -3.76%, t -1.56 |
| LG24-K@v2 | 3, +3.08%, t 2.96 | 5, +3.42%, t 1.22 |
| LG12-K@v2 | 4, +0.17%, t 0.03 | 3, +2.18%, t 0.49 |

## Is the market still moving toward the model? (all target games with a Kalshi quote at the decision point)

- v1 at 24h: 50 games, slope 0.15 (t 1.4), price moved toward the model in 54%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 24h: 50 games, slope 0.28 (t 1.7), price moved toward the model in 56%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 12h: 50 games, slope 0.15 (t 0.9), price moved toward the model in 52%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.

## Decisions logged

| Model | Hours | Source | Status | Games |
|---|---|---|---|---|
| v1 | 24h | history | ok | 38 |
| v1 | 24h | live | no_valid_quote | 2 |
| v1 | 24h | live | ok | 48 |
| v2 | 12h | history | ok | 12 |
| v2 | 12h | live | no_valid_quote | 7 |
| v2 | 12h | live | ok | 38 |
| v2 | 24h | history | ok | 38 |
| v2 | 24h | live | no_valid_quote | 2 |
| v2 | 24h | live | ok | 48 |

Columns and method: `paper/README.md`. Raw logs: `paper/log/`.
