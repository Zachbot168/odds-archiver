# Paper trading report, NCAA women's basketball

Updated 2026-12-17 17:01 UTC. Rules: [v1](RULES-2026-11-30.md), [v2](RULES-2026-11-30-v2.md). Paper bankroll $10,000 per rule, not compounded. Interim numbers are informational; a rule's verdict comes at 150 settled bets or season end.

## Tally per rule

| Rule | Bets | Settled | Staked | Profit | Return | Mean CLV (after fees) | t | Beat close | CLV vs Kalshi close | Fillable at ask | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R24-K@v1 | 129 | 123 | $12,008 | $656 | +5.5% | -3.06% | -3.56 | 37% | -3.06% | 28% of 115 | interim |
| GAP24-K@v1 | 69 | 65 | $6,500 | $123 | +1.9% | -4.34% | -4.06 | 29% | -4.34% | 23% of 60 | interim |
| R24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| GAP24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| R24-K@v2 | 108 | 102 | $9,606 | $865 | +9.0% | -3.00% | -3.11 | 37% | -3.00% | 25% of 96 | interim |
| LG24-K@v2 | 45 | 44 | $4,400 | $820 | +18.6% | -2.00% | -1.45 | 45% | -2.00% | 23% of 39 | interim |
| R24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG12-K@v2 | 50 | 49 | $4,900 | $18 | +0.4% | -1.95% | -1.74 | 47% | -1.95% | 25% of 44 | interim |

## Kalshi rules with the stake capped at the size shown at the ask (live decisions only)

Stake = min(rule stake, contracts shown at the ask x cost). History-rebuilt decisions have no depth and are left out. Informational: the rules and the tally above are unchanged.

| Rule | Live bets settled | Full staked | Capped staked | Capped profit | Capped return | CLV, dollar-weighted (capped) |
|---|---|---|---|---|---|---|
| R24-K@v1 | 109 | $10,665 | $4,237.96 | $651.88 | +15.4% | -0.73% |
| GAP24-K@v1 | 56 | $5,600 | $1,929.89 | $409.60 | +21.2% | -2.05% |
| R24-K@v2 | 90 | $8,541 | $3,176.08 | $568.96 | +17.9% | -0.58% |
| LG24-K@v2 | 38 | $3,800 | $1,298.61 | $339.84 | +26.2% | +1.58% |
| LG12-K@v2 | 43 | $4,300 | $1,882.67 | $-76.90 | -4.1% | -4.39% |

## Kalshi rules split by spread at the decision (tight = 2 cents or less)

| Rule | Tight: bets, CLV, t | Wide: bets, CLV, t |
|---|---|---|
| R24-K@v1 | 32, -2.30%, t -1.06 | 91, -3.33%, t -3.76 |
| GAP24-K@v1 | 18, -2.52%, t -1.16 | 47, -5.03%, t -4.12 |
| R24-K@v2 | 28, -0.77%, t -0.36 | 74, -3.84%, t -3.67 |
| LG24-K@v2 | 14, -2.85%, t -0.93 | 30, -1.60%, t -1.09 |
| LG12-K@v2 | 37, -3.05%, t -2.38 | 12, +1.46%, t 0.70 |

## Is the market still moving toward the model? (all target games with a Kalshi quote at the decision point)

- v1 at 24h: 328 games, slope 0.10 (t 3.0), price moved toward the model in 54%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 24h: 328 games, slope 0.28 (t 5.6), price moved toward the model in 56%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 12h: 328 games, slope 0.15 (t 3.7), price moved toward the model in 53%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.

## Decisions logged

| Model | Hours | Source | Status | Games |
|---|---|---|---|---|
| v1 | 24h | history | ok | 38 |
| v1 | 24h | live | no_valid_quote | 29 |
| v1 | 24h | live | ok | 287 |
| v1 | 24h | live | stale_ratings | 2 |
| v2 | 12h | history | ok | 27 |
| v2 | 12h | live | no_valid_quote | 55 |
| v2 | 12h | live | ok | 272 |
| v2 | 24h | history | ok | 38 |
| v2 | 24h | live | no_valid_quote | 29 |
| v2 | 24h | live | ok | 287 |
| v2 | 24h | live | stale_ratings | 2 |

Columns and method: `paper/README.md`. Raw logs: `paper/log/`.
