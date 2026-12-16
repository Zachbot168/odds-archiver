# Paper trading report, NCAA women's basketball

Updated 2026-12-16 09:01 UTC. Rules: [v1](RULES-2026-11-30.md), [v2](RULES-2026-11-30-v2.md). Paper bankroll $10,000 per rule, not compounded. Interim numbers are informational; a rule's verdict comes at 150 settled bets or season end.

## Tally per rule

| Rule | Bets | Settled | Staked | Profit | Return | Mean CLV (after fees) | t | Beat close | CLV vs Kalshi close | Fillable at ask | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R24-K@v1 | 123 | 115 | $11,255 | $432 | +3.8% | -2.81% | -3.21 | 37% | -2.81% | 28% of 109 | interim |
| GAP24-K@v1 | 65 | 61 | $6,100 | $-169 | -2.8% | -4.37% | -3.97 | 30% | -4.37% | 21% of 56 | interim |
| R24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| GAP24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| R24-K@v2 | 102 | 97 | $9,137 | $622 | +6.8% | -3.18% | -3.22 | 36% | -3.18% | 24% of 90 | interim |
| LG24-K@v2 | 44 | 42 | $4,200 | $542 | +12.9% | -2.23% | -1.57 | 45% | -2.23% | 21% of 38 | interim |
| R24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG12-K@v2 | 47 | 47 | $4,700 | $-251 | -5.3% | -2.08% | -1.80 | 47% | -2.08% | 24% of 41 | interim |

## Kalshi rules with the stake capped at the size shown at the ask (live decisions only)

Stake = min(rule stake, contracts shown at the ask x cost). History-rebuilt decisions have no depth and are left out. Informational: the rules and the tally above are unchanged.

| Rule | Live bets settled | Full staked | Capped staked | Capped profit | Capped return | CLV, dollar-weighted (capped) |
|---|---|---|---|---|---|---|
| R24-K@v1 | 101 | $9,912 | $3,799.45 | $455.78 | +12.0% | -0.08% |
| GAP24-K@v1 | 52 | $5,200 | $1,725.40 | $109.48 | +6.3% | -2.46% |
| R24-K@v2 | 85 | $8,072 | $2,977.17 | $334.82 | +11.2% | -1.13% |
| LG24-K@v2 | 36 | $3,600 | $1,197.50 | $140.65 | +11.7% | +0.97% |
| LG12-K@v2 | 41 | $4,100 | $1,876.14 | $-84.37 | -4.5% | -4.41% |

## Kalshi rules split by spread at the decision (tight = 2 cents or less)

| Rule | Tight: bets, CLV, t | Wide: bets, CLV, t |
|---|---|---|
| R24-K@v1 | 29, -1.34%, t -0.61 | 86, -3.31%, t -3.64 |
| GAP24-K@v1 | 17, -2.49%, t -1.08 | 44, -5.10%, t -4.11 |
| R24-K@v2 | 25, -1.26%, t -0.54 | 72, -3.85%, t -3.67 |
| LG24-K@v2 | 13, -2.83%, t -0.85 | 29, -1.96%, t -1.33 |
| LG12-K@v2 | 36, -3.05%, t -2.32 | 11, +1.08%, t 0.48 |

## Is the market still moving toward the model? (all target games with a Kalshi quote at the decision point)

- v1 at 24h: 308 games, slope 0.08 (t 2.6), price moved toward the model in 54%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 24h: 308 games, slope 0.25 (t 5.2), price moved toward the model in 56%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 12h: 308 games, slope 0.15 (t 3.3), price moved toward the model in 53%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.

## Decisions logged

| Model | Hours | Source | Status | Games |
|---|---|---|---|---|
| v1 | 24h | history | ok | 38 |
| v1 | 24h | live | no_valid_quote | 28 |
| v1 | 24h | live | ok | 274 |
| v1 | 24h | live | stale_ratings | 2 |
| v2 | 12h | history | ok | 27 |
| v2 | 12h | live | no_valid_quote | 47 |
| v2 | 12h | live | ok | 250 |
| v2 | 24h | history | ok | 38 |
| v2 | 24h | live | no_valid_quote | 28 |
| v2 | 24h | live | ok | 274 |
| v2 | 24h | live | stale_ratings | 2 |

Columns and method: `paper/README.md`. Raw logs: `paper/log/`.
