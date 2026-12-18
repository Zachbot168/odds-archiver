# Paper trading report, NCAA women's basketball

Updated 2026-12-18 21:01 UTC. Rules: [v1](RULES-2026-11-30.md), [v2](RULES-2026-11-30-v2.md). Paper bankroll $10,000 per rule, not compounded. Interim numbers are informational; a rule's verdict comes at 150 settled bets or season end.

## Tally per rule

| Rule | Bets | Settled | Staked | Profit | Return | Mean CLV (after fees) | t | Beat close | CLV vs Kalshi close | Fillable at ask | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R24-K@v1 | 150 | 129 | $12,608 | $782 | +6.2% | -3.10% | -3.73 | 36% | -3.10% | 29% of 136 | interim |
| GAP24-K@v1 | 84 | 69 | $6,900 | $328 | +4.8% | -4.34% | -4.18 | 29% | -4.34% | 21% of 75 | interim |
| R24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| GAP24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| R24-K@v2 | 128 | 108 | $10,128 | $710 | +7.0% | -3.13% | -3.37 | 36% | -3.13% | 25% of 116 | interim |
| LG24-K@v2 | 55 | 45 | $4,500 | $720 | +16.0% | -2.13% | -1.57 | 44% | -2.13% | 22% of 49 | interim |
| R24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG12-K@v2 | 51 | 50 | $5,000 | $-82 | -1.6% | -2.04% | -1.85 | 46% | -2.04% | 24% of 45 | interim |

## Kalshi rules with the stake capped at the size shown at the ask (live decisions only)

Stake = min(rule stake, contracts shown at the ask x cost). History-rebuilt decisions have no depth and are left out. Informational: the rules and the tally above are unchanged.

| Rule | Live bets settled | Full staked | Capped staked | Capped profit | Capped return | CLV, dollar-weighted (capped) |
|---|---|---|---|---|---|---|
| R24-K@v1 | 114 | $11,165 | $4,459.68 | $476.16 | +10.7% | -0.99% |
| GAP24-K@v1 | 59 | $5,900 | $2,035.58 | $305.91 | +15.0% | -2.31% |
| R24-K@v2 | 95 | $9,015 | $3,361.87 | $385.17 | +11.5% | -0.91% |
| LG24-K@v2 | 39 | $3,900 | $1,398.61 | $239.84 | +17.1% | +0.91% |
| LG12-K@v2 | 44 | $4,400 | $1,982.67 | $-176.90 | -8.9% | -4.50% |

## Kalshi rules split by spread at the decision (tight = 2 cents or less)

| Rule | Tight: bets, CLV, t | Wide: bets, CLV, t |
|---|---|---|
| R24-K@v1 | 34, -2.32%, t -1.12 | 94, -3.39%, t -3.95 |
| GAP24-K@v1 | 20, -2.53%, t -1.24 | 48, -5.09%, t -4.25 |
| R24-K@v2 | 31, -1.18%, t -0.59 | 76, -3.92%, t -3.84 |
| LG24-K@v2 | 14, -2.85%, t -0.93 | 31, -1.80%, t -1.26 |
| LG12-K@v2 | 38, -3.15%, t -2.52 | 12, +1.46%, t 0.70 |

## Is the market still moving toward the model? (all target games with a Kalshi quote at the decision point)

- v1 at 24h: 341 games, slope 0.10 (t 3.0), price moved toward the model in 54%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 24h: 341 games, slope 0.27 (t 5.6), price moved toward the model in 56%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 12h: 341 games, slope 0.15 (t 3.6), price moved toward the model in 53%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.

## Decisions logged

| Model | Hours | Source | Status | Games |
|---|---|---|---|---|
| v1 | 24h | history | ok | 38 |
| v1 | 24h | live | no_valid_quote | 36 |
| v1 | 24h | live | ok | 340 |
| v1 | 24h | live | stale_ratings | 5 |
| v2 | 12h | history | ok | 27 |
| v2 | 12h | live | no_valid_quote | 60 |
| v2 | 12h | live | ok | 285 |
| v2 | 24h | history | ok | 38 |
| v2 | 24h | live | no_valid_quote | 36 |
| v2 | 24h | live | ok | 340 |
| v2 | 24h | live | stale_ratings | 5 |

Columns and method: `paper/README.md`. Raw logs: `paper/log/`.
