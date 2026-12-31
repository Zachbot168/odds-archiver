# Paper trading report, NCAA women's basketball

Updated 2026-12-31 21:01 UTC. Rules: [v1](RULES-2026-11-30.md), [v2](RULES-2026-11-30-v2.md). Paper bankroll $10,000 per rule, not compounded. Interim numbers are informational; a rule's verdict comes at 150 settled bets or season end.

## Tally per rule

| Rule | Bets | Settled | Staked | Profit | Return | Mean CLV (after fees) | t | Beat close | CLV vs Kalshi close | Fillable at ask | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R24-K@v1 | 201 | 190 | $18,623 | $-278 | -1.5% | -3.48% | -5.48 | 29% | -3.48% | 28% of 187 | FAIL |
| GAP24-K@v1 | 113 | 107 | $10,700 | $5 | +0.0% | -4.68% | -6.27 | 23% | -4.68% | 24% of 104 | interim |
| R24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| GAP24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| R24-K@v2 | 167 | 159 | $14,833 | $-314 | -2.1% | -3.69% | -5.10 | 29% | -3.69% | 26% of 155 | FAIL |
| LG24-K@v2 | 71 | 66 | $6,600 | $416 | +6.3% | -2.71% | -2.31 | 36% | -2.71% | 23% of 65 | interim |
| R24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG12-K@v2 | 77 | 73 | $7,300 | $-1,260 | -17.3% | -2.20% | -2.51 | 40% | -2.20% | 24% of 71 | interim |

## Kalshi rules with the stake capped at the size shown at the ask (live decisions only)

Stake = min(rule stake, contracts shown at the ask x cost). History-rebuilt decisions have no depth and are left out. Informational: the rules and the tally above are unchanged.

| Rule | Live bets settled | Full staked | Capped staked | Capped profit | Capped return | CLV, dollar-weighted (capped) |
|---|---|---|---|---|---|---|
| R24-K@v1 | 171 | $16,780 | $7,081.99 | $88.84 | +1.3% | -2.33% |
| GAP24-K@v1 | 94 | $9,400 | $3,431.48 | $139.71 | +4.1% | -4.06% |
| R24-K@v2 | 142 | $13,320 | $5,364.29 | $24.32 | +0.5% | -2.47% |
| LG24-K@v2 | 58 | $5,800 | $2,244.41 | $164.88 | +7.3% | -0.24% |
| LG12-K@v2 | 66 | $6,600 | $2,995.39 | $-739.82 | -24.7% | -3.76% |

## Kalshi rules split by spread at the decision (tight = 2 cents or less)

| Rule | Tight: bets, CLV, t | Wide: bets, CLV, t |
|---|---|---|
| R24-K@v1 | 65, -3.04%, t -2.62 | 120, -3.72%, t -4.93 |
| GAP24-K@v1 | 41, -3.56%, t -3.06 | 62, -5.41%, t -5.59 |
| R24-K@v2 | 57, -2.71%, t -2.24 | 97, -4.26%, t -4.73 |
| LG24-K@v2 | 28, -4.02%, t -2.31 | 36, -1.69%, t -1.07 |
| LG12-K@v2 | 59, -3.32%, t -3.79 | 13, +2.87%, t 1.20 |

## Is the market still moving toward the model? (all target games with a Kalshi quote at the decision point)

- v1 at 24h: 537 games, slope 0.02 (t 1.3), price moved toward the model in 48%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 24h: 537 games, slope 0.07 (t 2.3), price moved toward the model in 49%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 12h: 537 games, slope 0.04 (t 2.1), price moved toward the model in 47%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.

## Decisions logged

| Model | Hours | Source | Status | Games |
|---|---|---|---|---|
| v1 | 24h | history | ok | 39 |
| v1 | 24h | live | no_valid_quote | 57 |
| v1 | 24h | live | ok | 498 |
| v1 | 24h | live | stale_ratings | 14 |
| v2 | 12h | history | ok | 27 |
| v2 | 12h | live | no_valid_quote | 111 |
| v2 | 12h | live | ok | 459 |
| v2 | 24h | history | ok | 39 |
| v2 | 24h | live | no_valid_quote | 57 |
| v2 | 24h | live | ok | 498 |
| v2 | 24h | live | stale_ratings | 14 |

Columns and method: `paper/README.md`. Raw logs: `paper/log/`.
