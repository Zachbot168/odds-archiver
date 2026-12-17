# Paper trading report, NCAA women's basketball

Updated 2026-12-17 01:01 UTC. Rules: [v1](RULES-2026-11-30.md), [v2](RULES-2026-11-30-v2.md). Paper bankroll $10,000 per rule, not compounded. Interim numbers are informational; a rule's verdict comes at 150 settled bets or season end.

## Tally per rule

| Rule | Bets | Settled | Staked | Profit | Return | Mean CLV (after fees) | t | Beat close | CLV vs Kalshi close | Fillable at ask | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R24-K@v1 | 129 | 118 | $11,555 | $417 | +3.6% | -2.90% | -3.33 | 38% | -2.90% | 28% of 115 | interim |
| GAP24-K@v1 | 69 | 62 | $6,200 | $-269 | -4.3% | -4.56% | -4.15 | 29% | -4.56% | 23% of 60 | interim |
| R24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| GAP24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| R24-K@v2 | 108 | 98 | $9,226 | $533 | +5.8% | -3.31% | -3.36 | 36% | -3.31% | 25% of 96 | interim |
| LG24-K@v2 | 45 | 42 | $4,200 | $542 | +12.9% | -2.23% | -1.57 | 45% | -2.23% | 23% of 39 | interim |
| R24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG12-K@v2 | 49 | 47 | $4,700 | $-251 | -5.3% | -2.08% | -1.80 | 47% | -2.08% | 23% of 43 | interim |

## Kalshi rules with the stake capped at the size shown at the ask (live decisions only)

Stake = min(rule stake, contracts shown at the ask x cost). History-rebuilt decisions have no depth and are left out. Informational: the rules and the tally above are unchanged.

| Rule | Live bets settled | Full staked | Capped staked | Capped profit | Capped return | CLV, dollar-weighted (capped) |
|---|---|---|---|---|---|---|
| R24-K@v1 | 103 | $10,112 | $3,814.82 | $449.40 | +11.8% | -0.11% |
| GAP24-K@v1 | 53 | $5,300 | $1,733.30 | $101.58 | +5.9% | -2.53% |
| R24-K@v2 | 86 | $8,161 | $2,985.07 | $326.92 | +11.0% | -1.17% |
| LG24-K@v2 | 36 | $3,600 | $1,197.50 | $140.65 | +11.7% | +0.97% |
| LG12-K@v2 | 41 | $4,100 | $1,876.14 | $-84.37 | -4.5% | -4.41% |

## Kalshi rules split by spread at the decision (tight = 2 cents or less)

| Rule | Tight: bets, CLV, t | Wide: bets, CLV, t |
|---|---|---|
| R24-K@v1 | 29, -1.34%, t -0.61 | 88, -3.42%, t -3.78 |
| GAP24-K@v1 | 17, -2.49%, t -1.08 | 45, -5.35%, t -4.32 |
| R24-K@v2 | 25, -1.26%, t -0.54 | 73, -4.02%, t -3.83 |
| LG24-K@v2 | 13, -2.83%, t -0.85 | 29, -1.96%, t -1.33 |
| LG12-K@v2 | 36, -3.05%, t -2.32 | 11, +1.08%, t 0.48 |

## Is the market still moving toward the model? (all target games with a Kalshi quote at the decision point)

- v1 at 24h: 312 games, slope 0.08 (t 2.6), price moved toward the model in 54%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 24h: 312 games, slope 0.25 (t 5.2), price moved toward the model in 55%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 12h: 312 games, slope 0.14 (t 3.3), price moved toward the model in 52%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.

## Decisions logged

| Model | Hours | Source | Status | Games |
|---|---|---|---|---|
| v1 | 24h | history | ok | 38 |
| v1 | 24h | live | no_valid_quote | 29 |
| v1 | 24h | live | ok | 285 |
| v1 | 24h | live | stale_ratings | 2 |
| v2 | 12h | history | ok | 27 |
| v2 | 12h | live | no_valid_quote | 52 |
| v2 | 12h | live | ok | 263 |
| v2 | 24h | history | ok | 38 |
| v2 | 24h | live | no_valid_quote | 29 |
| v2 | 24h | live | ok | 285 |
| v2 | 24h | live | stale_ratings | 2 |

Columns and method: `paper/README.md`. Raw logs: `paper/log/`.
