# Paper trading report, NCAA women's basketball

Updated 2026-12-13 19:00 UTC. Rules: [v1](RULES-2026-11-30.md), [v2](RULES-2026-11-30-v2.md). Paper bankroll $10,000 per rule, not compounded. Interim numbers are informational; a rule's verdict comes at 150 settled bets or season end.

## Tally per rule

| Rule | Bets | Settled | Staked | Profit | Return | Mean CLV (after fees) | t | Beat close | CLV vs Kalshi close | Fillable at ask | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R24-K@v1 | 108 | 96 | $9,378 | $132 | +1.4% | -2.99% | -2.94 | 38% | -2.99% | 28% of 94 | interim |
| GAP24-K@v1 | 58 | 51 | $5,100 | $-121 | -2.4% | -4.48% | -3.54 | 32% | -4.48% | 22% of 49 | interim |
| R24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| GAP24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| R24-K@v2 | 93 | 86 | $8,076 | $428 | +5.3% | -3.22% | -2.94 | 38% | -3.22% | 26% of 81 | interim |
| LG24-K@v2 | 40 | 36 | $3,600 | $380 | +10.5% | -2.27% | -1.42 | 49% | -2.27% | 21% of 34 | interim |
| R24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG12-K@v2 | 43 | 41 | $4,100 | $51 | +1.2% | -2.05% | -1.55 | 50% | -2.05% | 22% of 37 | interim |

## Kalshi rules with the stake capped at the size shown at the ask (live decisions only)

Stake = min(rule stake, contracts shown at the ask x cost). History-rebuilt decisions have no depth and are left out. Informational: the rules and the tally above are unchanged.

| Rule | Live bets settled | Full staked | Capped staked | Capped profit | Capped return | CLV, dollar-weighted (capped) |
|---|---|---|---|---|---|---|
| R24-K@v1 | 81 | $7,935 | $2,809.53 | $176.00 | +6.3% | +0.43% |
| GAP24-K@v1 | 41 | $4,100 | $1,200.97 | $132.16 | +11.0% | -2.29% |
| R24-K@v2 | 73 | $6,910 | $2,480.49 | $222.59 | +9.0% | -0.94% |
| LG24-K@v2 | 29 | $2,900 | $907.53 | $118.46 | +13.1% | +1.20% |
| LG12-K@v2 | 34 | $3,400 | $1,561.47 | $207.30 | +13.3% | -4.51% |

## Kalshi rules split by spread at the decision (tight = 2 cents or less)

| Rule | Tight: bets, CLV, t | Wide: bets, CLV, t |
|---|---|---|
| R24-K@v1 | 25, -1.79%, t -0.72 | 70, -3.41%, t -3.24 |
| GAP24-K@v1 | 15, -3.07%, t -1.25 | 35, -5.09%, t -3.43 |
| R24-K@v2 | 22, -1.65%, t -0.64 | 63, -3.76%, t -3.21 |
| LG24-K@v2 | 11, -3.68%, t -0.99 | 24, -1.63%, t -0.99 |
| LG12-K@v2 | 30, -3.35%, t -2.21 | 10, +1.86%, t 0.79 |

## Is the market still moving toward the model? (all target games with a Kalshi quote at the decision point)

- v1 at 24h: 254 games, slope 0.08 (t 2.1), price moved toward the model in 52%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 24h: 254 games, slope 0.30 (t 5.1), price moved toward the model in 55%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 12h: 254 games, slope 0.18 (t 3.3), price moved toward the model in 54%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.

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
