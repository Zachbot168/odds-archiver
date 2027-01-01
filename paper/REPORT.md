# Paper trading report, NCAA women's basketball

Updated 2027-01-01 03:01 UTC. Rules: [v1](RULES-2026-11-30.md), [v2](RULES-2026-11-30-v2.md). Paper bankroll $10,000 per rule, not compounded. Interim numbers are informational; a rule's verdict comes at 150 settled bets or season end.

## Tally per rule

| Rule | Bets | Settled | Staked | Profit | Return | Mean CLV (after fees) | t | Beat close | CLV vs Kalshi close | Fillable at ask | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R24-K@v1 | 202 | 198 | $19,421 | $-168 | -0.9% | -3.63% | -5.95 | 28% | -3.63% | 29% of 188 | FAIL |
| GAP24-K@v1 | 114 | 112 | $11,200 | $112 | +1.0% | -4.76% | -6.64 | 22% | -4.76% | 25% of 105 | interim |
| R24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| GAP24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| R24-K@v2 | 168 | 164 | $15,333 | $-207 | -1.4% | -3.84% | -5.48 | 28% | -3.84% | 27% of 156 | FAIL |
| LG24-K@v2 | 71 | 70 | $7,000 | $623 | +8.9% | -2.95% | -2.64 | 34% | -2.95% | 23% of 65 | interim |
| R24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG12-K@v2 | 77 | 77 | $7,700 | $-1,217 | -15.8% | -2.44% | -2.90 | 38% | -2.44% | 24% of 71 | interim |

## Kalshi rules with the stake capped at the size shown at the ask (live decisions only)

Stake = min(rule stake, contracts shown at the ask x cost). History-rebuilt decisions have no depth and are left out. Informational: the rules and the tally above are unchanged.

| Rule | Live bets settled | Full staked | Capped staked | Capped profit | Capped return | CLV, dollar-weighted (capped) |
|---|---|---|---|---|---|---|
| R24-K@v1 | 180 | $17,678 | $7,685.90 | $-54.60 | -0.7% | -2.69% |
| GAP24-K@v1 | 99 | $9,900 | $3,685.98 | $44.45 | +1.2% | -4.31% |
| R24-K@v2 | 148 | $13,920 | $5,698.58 | $-150.75 | -2.6% | -2.81% |
| LG24-K@v2 | 62 | $6,200 | $2,498.07 | $70.44 | +2.8% | -1.00% |
| LG12-K@v2 | 70 | $7,000 | $3,232.20 | $-677.82 | -21.0% | -4.06% |

## Kalshi rules split by spread at the decision (tight = 2 cents or less)

| Rule | Tight: bets, CLV, t | Wide: bets, CLV, t |
|---|---|---|
| R24-K@v1 | 72, -3.46%, t -3.25 | 122, -3.73%, t -5.02 |
| GAP24-K@v1 | 46, -3.88%, t -3.66 | 62, -5.41%, t -5.59 |
| R24-K@v2 | 63, -3.19%, t -2.85 | 97, -4.26%, t -4.73 |
| LG24-K@v2 | 32, -4.36%, t -2.81 | 36, -1.69%, t -1.07 |
| LG12-K@v2 | 62, -3.40%, t -4.08 | 14, +1.81%, t 0.74 |

## Is the market still moving toward the model? (all target games with a Kalshi quote at the decision point)

- v1 at 24h: 566 games, slope 0.02 (t 1.3), price moved toward the model in 47%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 24h: 566 games, slope 0.07 (t 2.4), price moved toward the model in 48%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 12h: 566 games, slope 0.04 (t 2.0), price moved toward the model in 46%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.

## Decisions logged

| Model | Hours | Source | Status | Games |
|---|---|---|---|---|
| v1 | 24h | history | ok | 39 |
| v1 | 24h | live | no_valid_quote | 57 |
| v1 | 24h | live | ok | 500 |
| v1 | 24h | live | stale_ratings | 14 |
| v2 | 12h | history | ok | 27 |
| v2 | 12h | live | no_valid_quote | 111 |
| v2 | 12h | live | ok | 459 |
| v2 | 24h | history | ok | 39 |
| v2 | 24h | live | no_valid_quote | 57 |
| v2 | 24h | live | ok | 500 |
| v2 | 24h | live | stale_ratings | 14 |

Columns and method: `paper/README.md`. Raw logs: `paper/log/`.
