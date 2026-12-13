# Paper trading report, NCAA women's basketball

Updated 2026-12-13 01:01 UTC. Rules: [v1](RULES-2026-11-30.md), [v2](RULES-2026-11-30-v2.md). Paper bankroll $10,000 per rule, not compounded. Interim numbers are informational; a rule's verdict comes at 150 settled bets or season end.

## Tally per rule

| Rule | Bets | Settled | Staked | Profit | Return | Mean CLV (after fees) | t | Beat close | CLV vs Kalshi close | Fillable at ask | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R24-K@v1 | 108 | 95 | $9,278 | $53 | +0.6% | -3.01% | -2.94 | 38% | -3.01% | 28% of 94 | interim |
| GAP24-K@v1 | 58 | 50 | $5,000 | $-200 | -4.0% | -4.56% | -3.54 | 33% | -4.56% | 22% of 49 | interim |
| R24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| GAP24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| R24-K@v2 | 93 | 85 | $7,976 | $349 | +4.4% | -3.25% | -2.93 | 38% | -3.25% | 26% of 81 | interim |
| LG24-K@v2 | 40 | 35 | $3,500 | $300 | +8.6% | -2.32% | -1.41 | 50% | -2.32% | 21% of 34 | interim |
| R24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG12-K@v2 | 40 | 40 | $4,000 | $-28 | -0.7% | -2.14% | -1.59 | 49% | -2.14% | 24% of 34 | interim |

## Kalshi rules with the stake capped at the size shown at the ask (live decisions only)

Stake = min(rule stake, contracts shown at the ask x cost). History-rebuilt decisions have no depth and are left out. Informational: the rules and the tally above are unchanged.

| Rule | Live bets settled | Full staked | Capped staked | Capped profit | Capped return | CLV, dollar-weighted (capped) |
|---|---|---|---|---|---|---|
| R24-K@v1 | 80 | $7,835 | $2,803.80 | $181.73 | +6.5% | +0.43% |
| GAP24-K@v1 | 40 | $4,000 | $1,195.24 | $137.89 | +11.5% | -2.30% |
| R24-K@v2 | 72 | $6,810 | $2,474.76 | $228.32 | +9.2% | -0.94% |
| LG24-K@v2 | 28 | $2,800 | $901.80 | $124.19 | +13.8% | +1.21% |
| LG12-K@v2 | 33 | $3,300 | $1,543.71 | $225.06 | +14.6% | -4.58% |

## Kalshi rules split by spread at the decision (tight = 2 cents or less)

| Rule | Tight: bets, CLV, t | Wide: bets, CLV, t |
|---|---|---|
| R24-K@v1 | 25, -1.79%, t -0.72 | 69, -3.45%, t -3.23 |
| GAP24-K@v1 | 15, -3.07%, t -1.25 | 34, -5.22%, t -3.43 |
| R24-K@v2 | 22, -1.65%, t -0.64 | 62, -3.81%, t -3.21 |
| LG24-K@v2 | 11, -3.68%, t -0.99 | 23, -1.68%, t -0.97 |
| LG12-K@v2 | 30, -3.35%, t -2.21 | 9, +1.89%, t 0.72 |

## Is the market still moving toward the model? (all target games with a Kalshi quote at the decision point)

- v1 at 24h: 253 games, slope 0.08 (t 2.1), price moved toward the model in 52%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 24h: 253 games, slope 0.28 (t 4.8), price moved toward the model in 54%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 12h: 253 games, slope 0.16 (t 3.0), price moved toward the model in 53%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.

## Decisions logged

| Model | Hours | Source | Status | Games |
|---|---|---|---|---|
| v1 | 24h | history | ok | 38 |
| v1 | 24h | live | no_valid_quote | 20 |
| v1 | 24h | live | ok | 241 |
| v1 | 24h | live | stale_ratings | 2 |
| v2 | 12h | history | ok | 27 |
| v2 | 12h | live | no_valid_quote | 38 |
| v2 | 12h | live | ok | 197 |
| v2 | 24h | history | ok | 38 |
| v2 | 24h | live | no_valid_quote | 20 |
| v2 | 24h | live | ok | 241 |
| v2 | 24h | live | stale_ratings | 2 |

Columns and method: `paper/README.md`. Raw logs: `paper/log/`.
