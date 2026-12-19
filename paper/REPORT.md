# Paper trading report, NCAA women's basketball

Updated 2026-12-19 21:01 UTC. Rules: [v1](RULES-2026-11-30.md), [v2](RULES-2026-11-30-v2.md). Paper bankroll $10,000 per rule, not compounded. Interim numbers are informational; a rule's verdict comes at 150 settled bets or season end.

## Tally per rule

| Rule | Bets | Settled | Staked | Profit | Return | Mean CLV (after fees) | t | Beat close | CLV vs Kalshi close | Fillable at ask | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R24-K@v1 | 158 | 141 | $13,808 | $775 | +5.6% | -2.91% | -3.47 | 36% | -2.91% | 29% of 144 | interim |
| GAP24-K@v1 | 88 | 78 | $7,800 | $286 | +3.7% | -4.34% | -4.26 | 29% | -4.34% | 23% of 79 | interim |
| R24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| GAP24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| R24-K@v2 | 133 | 121 | $11,280 | $603 | +5.3% | -2.90% | -3.10 | 36% | -2.90% | 26% of 121 | interim |
| LG24-K@v2 | 56 | 53 | $5,300 | $628 | +11.8% | -1.66% | -1.16 | 44% | -1.66% | 22% of 50 | interim |
| R24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG12-K@v2 | 61 | 58 | $5,800 | $-389 | -6.7% | -1.59% | -1.43 | 46% | -1.59% | 27% of 55 | interim |

## Kalshi rules with the stake capped at the size shown at the ask (live decisions only)

Stake = min(rule stake, contracts shown at the ask x cost). History-rebuilt decisions have no depth and are left out. Informational: the rules and the tally above are unchanged.

| Rule | Live bets settled | Full staked | Capped staked | Capped profit | Capped return | CLV, dollar-weighted (capped) |
|---|---|---|---|---|---|---|
| R24-K@v1 | 121 | $11,865 | $4,897.48 | $481.19 | +9.8% | -0.55% |
| GAP24-K@v1 | 63 | $6,300 | $2,229.41 | $219.18 | +9.8% | -2.42% |
| R24-K@v2 | 102 | $9,649 | $3,789.21 | $400.66 | +10.6% | -0.34% |
| LG24-K@v2 | 44 | $4,400 | $1,692.44 | $262.58 | +15.5% | +2.11% |
| LG12-K@v2 | 48 | $4,800 | $2,213.42 | $-205.41 | -9.3% | -3.34% |

## Kalshi rules split by spread at the decision (tight = 2 cents or less)

| Rule | Tight: bets, CLV, t | Wide: bets, CLV, t |
|---|---|---|
| R24-K@v1 | 37, -2.40%, t -1.22 | 98, -3.10%, t -3.48 |
| GAP24-K@v1 | 23, -2.63%, t -1.34 | 49, -5.14%, t -4.37 |
| R24-K@v2 | 34, -1.36%, t -0.72 | 80, -3.55%, t -3.35 |
| LG24-K@v2 | 17, -2.93%, t -1.06 | 33, -1.01%, t -0.61 |
| LG12-K@v2 | 41, -3.00%, t -2.53 | 13, +2.87%, t 1.20 |

## Is the market still moving toward the model? (all target games with a Kalshi quote at the decision point)

- v1 at 24h: 364 games, slope 0.09 (t 2.9), price moved toward the model in 53%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 24h: 364 games, slope 0.26 (t 5.6), price moved toward the model in 55%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 12h: 364 games, slope 0.15 (t 3.8), price moved toward the model in 52%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.

## Decisions logged

| Model | Hours | Source | Status | Games |
|---|---|---|---|---|
| v1 | 24h | history | ok | 38 |
| v1 | 24h | live | no_valid_quote | 39 |
| v1 | 24h | live | ok | 364 |
| v1 | 24h | live | stale_ratings | 9 |
| v2 | 12h | history | ok | 27 |
| v2 | 12h | live | no_valid_quote | 66 |
| v2 | 12h | live | ok | 330 |
| v2 | 24h | history | ok | 38 |
| v2 | 24h | live | no_valid_quote | 39 |
| v2 | 24h | live | ok | 364 |
| v2 | 24h | live | stale_ratings | 9 |

Columns and method: `paper/README.md`. Raw logs: `paper/log/`.
