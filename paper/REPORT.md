# Paper trading report, NCAA women's basketball

Updated 2026-12-04 03:01 UTC. Rules: [v1](RULES-2026-11-30.md), [v2](RULES-2026-11-30-v2.md). Paper bankroll $10,000 per rule, not compounded. Interim numbers are informational; a rule's verdict comes at 150 settled bets or season end.

## Tally per rule

| Rule | Bets | Settled | Staked | Profit | Return | Mean CLV (after fees) | t | Beat close | CLV vs Kalshi close | Fillable at ask | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R24-K@v1 | 31 | 28 | $2,657 | $-438 | -16.5% | -1.88% | -1.25 | 46% | -1.88% | 41% of 17 | interim |
| GAP24-K@v1 | 18 | 17 | $1,700 | $-374 | -22.0% | -1.16% | -0.54 | 56% | -1.16% | 22% of 9 | interim |
| R24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| GAP24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| R24-K@v2 | 30 | 26 | $2,420 | $-146 | -6.1% | -3.53% | -1.82 | 46% | -3.53% | 28% of 18 | interim |
| LG24-K@v2 | 13 | 9 | $900 | $-77 | -8.6% | +3.81% | 2.39 | 78% | +3.81% | 43% of 7 | interim |
| R24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG12-K@v2 | 9 | 9 | $900 | $-115 | -12.8% | -0.70% | -0.24 | 67% | -0.70% | 14% of 7 | interim |

## Kalshi rules with the stake capped at the size shown at the ask (live decisions only)

Stake = min(rule stake, contracts shown at the ask x cost). History-rebuilt decisions have no depth and are left out. Informational: the rules and the tally above are unchanged.

| Rule | Live bets settled | Full staked | Capped staked | Capped profit | Capped return | CLV, dollar-weighted (capped) |
|---|---|---|---|---|---|---|
| R24-K@v1 | 12 | $1,169 | $560.56 | $58.55 | +10.4% | +2.26% |
| GAP24-K@v1 | 7 | $700 | $296.21 | $-54.65 | -18.5% | +3.75% |
| R24-K@v2 | 12 | $1,154 | $380.03 | $-34.47 | -9.1% | +3.59% |
| LG24-K@v2 | 3 | $300 | $142.65 | $-95.33 | -66.8% | +6.31% |
| LG12-K@v2 | 7 | $700 | $360.38 | $-29.38 | -8.2% | -1.98% |

## Kalshi rules split by spread at the decision (tight = 2 cents or less)

| Rule | Tight: bets, CLV, t | Wide: bets, CLV, t |
|---|---|---|
| R24-K@v1 | 5, -1.90%, t -0.48 | 21, -1.88%, t -1.13 |
| GAP24-K@v1 | 3, +3.08%, t 2.96 | 13, -2.14%, t -0.84 |
| R24-K@v2 | 4, -1.97%, t -0.39 | 20, -3.85%, t -1.79 |
| LG24-K@v2 | 3, +3.08%, t 2.96 | 6, +4.17%, t 1.73 |
| LG12-K@v2 | 5, +0.43%, t 0.12 | 4, -2.12%, t -0.40 |

## Is the market still moving toward the model? (all target games with a Kalshi quote at the decision point)

- v1 at 24h: 72 games, slope 0.13 (t 1.5), price moved toward the model in 56%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 24h: 72 games, slope 0.25 (t 2.0), price moved toward the model in 58%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 12h: 72 games, slope 0.20 (t 1.6), price moved toward the model in 54%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.

## Decisions logged

| Model | Hours | Source | Status | Games |
|---|---|---|---|---|
| v1 | 24h | history | ok | 38 |
| v1 | 24h | live | no_valid_quote | 4 |
| v1 | 24h | live | ok | 54 |
| v2 | 12h | history | ok | 12 |
| v2 | 12h | live | no_valid_quote | 7 |
| v2 | 12h | live | ok | 54 |
| v2 | 24h | history | ok | 38 |
| v2 | 24h | live | no_valid_quote | 4 |
| v2 | 24h | live | ok | 54 |

Columns and method: `paper/README.md`. Raw logs: `paper/log/`.
