# Paper trading report, NCAA women's basketball

Updated 2026-12-30 21:01 UTC. Rules: [v1](RULES-2026-11-30.md), [v2](RULES-2026-11-30-v2.md). Paper bankroll $10,000 per rule, not compounded. Interim numbers are informational; a rule's verdict comes at 150 settled bets or season end.

## Tally per rule

| Rule | Bets | Settled | Staked | Profit | Return | Mean CLV (after fees) | t | Beat close | CLV vs Kalshi close | Fillable at ask | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R24-K@v1 | 196 | 175 | $17,166 | $451 | +2.6% | -3.19% | -4.74 | 31% | -3.19% | 29% of 182 | FAIL |
| GAP24-K@v1 | 110 | 100 | $10,000 | $253 | +2.5% | -4.47% | -5.73 | 25% | -4.47% | 24% of 101 | interim |
| R24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| GAP24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| R24-K@v2 | 162 | 149 | $13,845 | $284 | +2.1% | -3.42% | -4.54 | 31% | -3.42% | 27% of 150 | interim |
| LG24-K@v2 | 68 | 62 | $6,200 | $550 | +8.9% | -2.42% | -1.99 | 38% | -2.42% | 23% of 62 | interim |
| R24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG12-K@v2 | 73 | 69 | $6,900 | $-860 | -12.5% | -2.01% | -2.18 | 43% | -2.01% | 24% of 67 | interim |

## Kalshi rules with the stake capped at the size shown at the ask (live decisions only)

Stake = min(rule stake, contracts shown at the ask x cost). History-rebuilt decisions have no depth and are left out. Informational: the rules and the tally above are unchanged.

| Rule | Live bets settled | Full staked | Capped staked | Capped profit | Capped return | CLV, dollar-weighted (capped) |
|---|---|---|---|---|---|---|
| R24-K@v1 | 158 | $15,523 | $6,507.19 | $644.64 | +9.9% | -1.74% |
| GAP24-K@v1 | 88 | $8,800 | $3,216.23 | $339.96 | +10.6% | -3.52% |
| R24-K@v2 | 134 | $12,532 | $4,964.74 | $408.86 | +8.2% | -1.80% |
| LG24-K@v2 | 55 | $5,500 | $2,137.62 | $257.67 | +12.1% | +0.29% |
| LG12-K@v2 | 62 | $6,200 | $2,806.72 | $-551.14 | -19.6% | -3.69% |

## Kalshi rules split by spread at the decision (tight = 2 cents or less)

| Rule | Tight: bets, CLV, t | Wide: bets, CLV, t |
|---|---|---|
| R24-K@v1 | 57, -2.70%, t -2.07 | 115, -3.43%, t -4.44 |
| GAP24-K@v1 | 37, -3.23%, t -2.57 | 60, -5.23%, t -5.29 |
| R24-K@v2 | 52, -2.31%, t -1.77 | 94, -4.03%, t -4.39 |
| LG24-K@v2 | 25, -3.47%, t -1.81 | 36, -1.69%, t -1.07 |
| LG12-K@v2 | 55, -3.16%, t -3.38 | 13, +2.87%, t 1.20 |

## Is the market still moving toward the model? (all target games with a Kalshi quote at the decision point)

- v1 at 24h: 501 games, slope 0.02 (t 1.2), price moved toward the model in 49%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 24h: 501 games, slope 0.07 (t 2.3), price moved toward the model in 50%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 12h: 501 games, slope 0.04 (t 2.1), price moved toward the model in 48%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.

## Decisions logged

| Model | Hours | Source | Status | Games |
|---|---|---|---|---|
| v1 | 24h | history | ok | 39 |
| v1 | 24h | live | no_valid_quote | 53 |
| v1 | 24h | live | ok | 484 |
| v1 | 24h | live | stale_ratings | 14 |
| v2 | 12h | history | ok | 27 |
| v2 | 12h | live | no_valid_quote | 100 |
| v2 | 12h | live | ok | 427 |
| v2 | 24h | history | ok | 39 |
| v2 | 24h | live | no_valid_quote | 53 |
| v2 | 24h | live | ok | 484 |
| v2 | 24h | live | stale_ratings | 14 |

Columns and method: `paper/README.md`. Raw logs: `paper/log/`.
