# Paper trading report, NCAA women's basketball

Updated 2026-12-11 06:01 UTC. Rules: [v1](RULES-2026-11-30.md), [v2](RULES-2026-11-30-v2.md). Paper bankroll $10,000 per rule, not compounded. Interim numbers are informational; a rule's verdict comes at 150 settled bets or season end.

## Tally per rule

| Rule | Bets | Settled | Staked | Profit | Return | Mean CLV (after fees) | t | Beat close | CLV vs Kalshi close | Fillable at ask | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R24-K@v1 | 82 | 77 | $7,508 | $268 | +3.6% | -3.12% | -2.82 | 40% | -3.12% | 26% of 68 | interim |
| GAP24-K@v1 | 43 | 40 | $4,000 | $5 | +0.1% | -4.30% | -3.01 | 35% | -4.30% | 24% of 34 | interim |
| R24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| GAP24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| R24-K@v2 | 77 | 72 | $6,802 | $385 | +5.7% | -3.14% | -2.82 | 39% | -3.14% | 26% of 65 | interim |
| LG24-K@v2 | 31 | 29 | $2,900 | $492 | +17.0% | -1.80% | -1.03 | 52% | -1.80% | 24% of 25 | interim |
| R24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG12-K@v2 | 36 | 34 | $3,400 | $-226 | -6.6% | -1.95% | -1.36 | 47% | -1.95% | 23% of 30 | interim |

## Kalshi rules with the stake capped at the size shown at the ask (live decisions only)

Stake = min(rule stake, contracts shown at the ask x cost). History-rebuilt decisions have no depth and are left out. Informational: the rules and the tally above are unchanged.

| Rule | Live bets settled | Full staked | Capped staked | Capped profit | Capped return | CLV, dollar-weighted (capped) |
|---|---|---|---|---|---|---|
| R24-K@v1 | 63 | $6,165 | $2,223.48 | $394.24 | +17.7% | +1.06% |
| GAP24-K@v1 | 31 | $3,100 | $958.95 | $326.78 | +34.1% | +0.53% |
| R24-K@v2 | 60 | $5,737 | $2,120.15 | $240.12 | +11.3% | +0.37% |
| LG24-K@v2 | 23 | $2,300 | $823.41 | $179.17 | +21.8% | +3.21% |
| LG12-K@v2 | 28 | $2,800 | $1,294.64 | $47.90 | +3.7% | -4.66% |

## Kalshi rules split by spread at the decision (tight = 2 cents or less)

| Rule | Tight: bets, CLV, t | Wide: bets, CLV, t |
|---|---|---|
| R24-K@v1 | 18, -1.68%, t -0.50 | 59, -3.56%, t -3.46 |
| GAP24-K@v1 | 10, -2.36%, t -0.66 | 30, -4.94%, t -3.27 |
| R24-K@v2 | 18, -0.26%, t -0.09 | 54, -4.10%, t -3.65 |
| LG24-K@v2 | 9, -1.62%, t -0.43 | 20, -1.88%, t -0.95 |
| LG12-K@v2 | 26, -3.02%, t -1.87 | 8, +1.54%, t 0.52 |

## Is the market still moving toward the model? (all target games with a Kalshi quote at the decision point)

- v1 at 24h: 217 games, slope 0.12 (t 2.4), price moved toward the model in 53%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 24h: 217 games, slope 0.35 (t 5.6), price moved toward the model in 55%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 12h: 217 games, slope 0.20 (t 3.3), price moved toward the model in 55%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.

## Decisions logged

| Model | Hours | Source | Status | Games |
|---|---|---|---|---|
| v1 | 24h | history | ok | 38 |
| v1 | 24h | live | no_valid_quote | 18 |
| v1 | 24h | live | ok | 178 |
| v2 | 12h | history | ok | 27 |
| v2 | 12h | live | no_valid_quote | 33 |
| v2 | 12h | live | ok | 167 |
| v2 | 24h | history | ok | 38 |
| v2 | 24h | live | no_valid_quote | 18 |
| v2 | 24h | live | ok | 178 |

Columns and method: `paper/README.md`. Raw logs: `paper/log/`.
