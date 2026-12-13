# Paper trading report, NCAA women's basketball

Updated 2026-12-13 21:00 UTC. Rules: [v1](RULES-2026-11-30.md), [v2](RULES-2026-11-30-v2.md). Paper bankroll $10,000 per rule, not compounded. Interim numbers are informational; a rule's verdict comes at 150 settled bets or season end.

## Tally per rule

| Rule | Bets | Settled | Staked | Profit | Return | Mean CLV (after fees) | t | Beat close | CLV vs Kalshi close | Fillable at ask | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R24-K@v1 | 108 | 102 | $9,978 | $522 | +5.2% | -2.72% | -2.81 | 39% | -2.72% | 28% of 94 | interim |
| GAP24-K@v1 | 58 | 54 | $5,400 | $191 | +3.5% | -3.99% | -3.26 | 33% | -3.99% | 22% of 49 | interim |
| R24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| GAP24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| R24-K@v2 | 93 | 91 | $8,576 | $799 | +9.3% | -2.97% | -2.83 | 38% | -2.97% | 26% of 81 | interim |
| LG24-K@v2 | 40 | 39 | $3,900 | $692 | +17.7% | -1.81% | -1.21 | 49% | -1.81% | 21% of 34 | interim |
| R24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG12-K@v2 | 43 | 42 | $4,200 | $97 | +2.3% | -1.94% | -1.52 | 50% | -1.94% | 22% of 37 | interim |

## Kalshi rules with the stake capped at the size shown at the ask (live decisions only)

Stake = min(rule stake, contracts shown at the ask x cost). History-rebuilt decisions have no depth and are left out. Informational: the rules and the tally above are unchanged.

| Rule | Live bets settled | Full staked | Capped staked | Capped profit | Capped return | CLV, dollar-weighted (capped) |
|---|---|---|---|---|---|---|
| R24-K@v1 | 87 | $8,535 | $3,045.23 | $279.53 | +9.2% | +0.84% |
| GAP24-K@v1 | 45 | $4,500 | $1,323.11 | $212.19 | +16.0% | -1.25% |
| R24-K@v2 | 78 | $7,410 | $2,616.19 | $307.06 | +11.7% | -0.49% |
| LG24-K@v2 | 33 | $3,300 | $1,029.67 | $198.48 | +19.3% | +2.12% |
| LG12-K@v2 | 36 | $3,600 | $1,563.83 | $208.94 | +13.4% | -4.51% |

## Kalshi rules split by spread at the decision (tight = 2 cents or less)

| Rule | Tight: bets, CLV, t | Wide: bets, CLV, t |
|---|---|---|
| R24-K@v1 | 27, -1.53%, t -0.64 | 74, -3.16%, t -3.13 |
| GAP24-K@v1 | 17, -2.49%, t -1.08 | 37, -4.67%, t -3.24 |
| R24-K@v2 | 24, -1.36%, t -0.56 | 66, -3.56%, t -3.15 |
| LG24-K@v2 | 13, -2.83%, t -0.85 | 26, -1.30%, t -0.84 |
| LG12-K@v2 | 31, -3.01%, t -2.00 | 11, +1.08%, t 0.48 |

## Is the market still moving toward the model? (all target games with a Kalshi quote at the decision point)

- v1 at 24h: 265 games, slope 0.09 (t 2.3), price moved toward the model in 52%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 24h: 265 games, slope 0.28 (t 5.1), price moved toward the model in 55%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 12h: 265 games, slope 0.17 (t 3.1), price moved toward the model in 54%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.

## Decisions logged

| Model | Hours | Source | Status | Games |
|---|---|---|---|---|
| v1 | 24h | history | ok | 38 |
| v1 | 24h | live | no_valid_quote | 20 |
| v1 | 24h | live | ok | 241 |
| v1 | 24h | live | stale_ratings | 2 |
| v2 | 12h | history | ok | 27 |
| v2 | 12h | live | no_valid_quote | 41 |
| v2 | 12h | live | ok | 233 |
| v2 | 24h | history | ok | 38 |
| v2 | 24h | live | no_valid_quote | 20 |
| v2 | 24h | live | ok | 241 |
| v2 | 24h | live | stale_ratings | 2 |

Columns and method: `paper/README.md`. Raw logs: `paper/log/`.
