# Paper trading report, NCAA women's basketball

Updated 2027-01-01 19:01 UTC. Rules: [v1](RULES-2026-11-30.md), [v2](RULES-2026-11-30-v2.md). Paper bankroll $10,000 per rule, not compounded. Interim numbers are informational; a rule's verdict comes at 150 settled bets or season end.

## Tally per rule

| Rule | Bets | Settled | Staked | Profit | Return | Mean CLV (after fees) | t | Beat close | CLV vs Kalshi close | Fillable at ask | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R24-K@v1 | 225 | 198 | $19,421 | $-168 | -0.9% | -3.63% | -5.97 | 28% | -3.63% | 27% of 211 | FAIL |
| GAP24-K@v1 | 128 | 112 | $11,200 | $112 | +1.0% | -4.74% | -6.68 | 22% | -4.74% | 24% of 119 | interim |
| R24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| GAP24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| R24-K@v2 | 186 | 165 | $15,398 | $-162 | -1.0% | -3.81% | -5.51 | 28% | -3.81% | 25% of 174 | FAIL |
| LG24-K@v2 | 84 | 70 | $7,000 | $623 | +8.9% | -2.95% | -2.68 | 33% | -2.95% | 22% of 78 | interim |
| R24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG12-K@v2 | 79 | 77 | $7,700 | $-1,217 | -15.8% | -2.44% | -2.90 | 38% | -2.44% | 23% of 73 | interim |

## Kalshi rules with the stake capped at the size shown at the ask (live decisions only)

Stake = min(rule stake, contracts shown at the ask x cost). History-rebuilt decisions have no depth and are left out. Informational: the rules and the tally above are unchanged.

| Rule | Live bets settled | Full staked | Capped staked | Capped profit | Capped return | CLV, dollar-weighted (capped) |
|---|---|---|---|---|---|---|
| R24-K@v1 | 181 | $17,778 | $7,686.48 | $-54.18 | -0.7% | -2.69% |
| GAP24-K@v1 | 100 | $10,000 | $3,686.56 | $44.87 | +1.2% | -4.31% |
| R24-K@v2 | 150 | $14,085 | $5,701.51 | $-148.67 | -2.6% | -2.81% |
| LG24-K@v2 | 63 | $6,300 | $2,498.65 | $70.87 | +2.8% | -1.00% |
| LG12-K@v2 | 70 | $7,000 | $3,232.20 | $-677.82 | -21.0% | -4.06% |

## Kalshi rules split by spread at the decision (tight = 2 cents or less)

| Rule | Tight: bets, CLV, t | Wide: bets, CLV, t |
|---|---|---|
| R24-K@v1 | 72, -3.46%, t -3.25 | 123, -3.72%, t -5.05 |
| GAP24-K@v1 | 46, -3.88%, t -3.66 | 63, -5.37%, t -5.64 |
| R24-K@v2 | 64, -3.14%, t -2.85 | 98, -4.25%, t -4.77 |
| LG24-K@v2 | 32, -4.36%, t -2.81 | 37, -1.73%, t -1.12 |
| LG12-K@v2 | 62, -3.40%, t -4.08 | 14, +1.81%, t 0.74 |

## Is the market still moving toward the model? (all target games with a Kalshi quote at the decision point)

- v1 at 24h: 570 games, slope 0.02 (t 1.3), price moved toward the model in 47%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 24h: 570 games, slope 0.07 (t 2.4), price moved toward the model in 47%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 12h: 570 games, slope 0.04 (t 2.0), price moved toward the model in 46%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.

## Decisions logged

| Model | Hours | Source | Status | Games |
|---|---|---|---|---|
| v1 | 24h | history | ok | 39 |
| v1 | 24h | live | no_valid_quote | 61 |
| v1 | 24h | live | ok | 560 |
| v1 | 24h | live | stale_ratings | 14 |
| v2 | 12h | history | ok | 27 |
| v2 | 12h | live | no_valid_quote | 113 |
| v2 | 12h | live | ok | 470 |
| v2 | 24h | history | ok | 39 |
| v2 | 24h | live | no_valid_quote | 61 |
| v2 | 24h | live | ok | 560 |
| v2 | 24h | live | stale_ratings | 14 |

Columns and method: `paper/README.md`. Raw logs: `paper/log/`.
