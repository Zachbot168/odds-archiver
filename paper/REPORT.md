# Paper trading report, NCAA women's basketball

Updated 2026-12-19 15:01 UTC. Rules: [v1](RULES-2026-11-30.md), [v2](RULES-2026-11-30-v2.md). Paper bankroll $10,000 per rule, not compounded. Interim numbers are informational; a rule's verdict comes at 150 settled bets or season end.

## Tally per rule

| Rule | Bets | Settled | Staked | Profit | Return | Mean CLV (after fees) | t | Beat close | CLV vs Kalshi close | Fillable at ask | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R24-K@v1 | 150 | 134 | $13,108 | $753 | +5.7% | -3.06% | -3.74 | 36% | -3.06% | 29% of 136 | interim |
| GAP24-K@v1 | 84 | 72 | $7,200 | $374 | +5.2% | -4.19% | -4.03 | 30% | -4.19% | 21% of 75 | interim |
| R24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| GAP24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| R24-K@v2 | 128 | 113 | $10,562 | $748 | +7.1% | -3.08% | -3.39 | 36% | -3.08% | 25% of 116 | interim |
| LG24-K@v2 | 55 | 47 | $4,700 | $725 | +15.4% | -2.00% | -1.49 | 45% | -2.00% | 22% of 49 | interim |
| R24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG12-K@v2 | 61 | 51 | $5,100 | $-182 | -3.6% | -1.87% | -1.71 | 47% | -1.87% | 27% of 55 | interim |

## Kalshi rules with the stake capped at the size shown at the ask (live decisions only)

Stake = min(rule stake, contracts shown at the ask x cost). History-rebuilt decisions have no depth and are left out. Informational: the rules and the tally above are unchanged.

| Rule | Live bets settled | Full staked | Capped staked | Capped profit | Capped return | CLV, dollar-weighted (capped) |
|---|---|---|---|---|---|---|
| R24-K@v1 | 118 | $11,565 | $4,658.52 | $405.57 | +8.7% | -0.93% |
| GAP24-K@v1 | 61 | $6,100 | $2,090.45 | $253.04 | +12.1% | -1.94% |
| R24-K@v2 | 99 | $9,349 | $3,550.25 | $325.05 | +9.2% | -0.83% |
| LG24-K@v2 | 41 | $4,100 | $1,453.48 | $186.97 | +12.9% | +1.32% |
| LG12-K@v2 | 45 | $4,500 | $2,008.40 | $-202.63 | -10.1% | -4.36% |

## Kalshi rules split by spread at the decision (tight = 2 cents or less)

| Rule | Tight: bets, CLV, t | Wide: bets, CLV, t |
|---|---|---|
| R24-K@v1 | 36, -2.15%, t -1.07 | 96, -3.40%, t -4.05 |
| GAP24-K@v1 | 22, -2.23%, t -1.11 | 48, -5.09%, t -4.25 |
| R24-K@v2 | 33, -1.06%, t -0.55 | 78, -3.93%, t -3.95 |
| LG24-K@v2 | 16, -2.40%, t -0.83 | 31, -1.80%, t -1.26 |
| LG12-K@v2 | 39, -2.90%, t -2.33 | 12, +1.46%, t 0.70 |

## Is the market still moving toward the model? (all target games with a Kalshi quote at the decision point)

- v1 at 24h: 354 games, slope 0.09 (t 2.8), price moved toward the model in 53%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 24h: 354 games, slope 0.26 (t 5.5), price moved toward the model in 56%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 12h: 354 games, slope 0.14 (t 3.5), price moved toward the model in 52%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.

## Decisions logged

| Model | Hours | Source | Status | Games |
|---|---|---|---|---|
| v1 | 24h | history | ok | 38 |
| v1 | 24h | live | no_valid_quote | 37 |
| v1 | 24h | live | ok | 343 |
| v1 | 24h | live | stale_ratings | 8 |
| v2 | 12h | history | ok | 27 |
| v2 | 12h | live | no_valid_quote | 66 |
| v2 | 12h | live | ok | 330 |
| v2 | 24h | history | ok | 38 |
| v2 | 24h | live | no_valid_quote | 37 |
| v2 | 24h | live | ok | 343 |
| v2 | 24h | live | stale_ratings | 8 |

Columns and method: `paper/README.md`. Raw logs: `paper/log/`.
