# Paper trading report, NCAA women's basketball

Updated 2026-12-21 23:01 UTC. Rules: [v1](RULES-2026-11-30.md), [v2](RULES-2026-11-30-v2.md). Paper bankroll $10,000 per rule, not compounded. Interim numbers are informational; a rule's verdict comes at 150 settled bets or season end.

## Tally per rule

| Rule | Bets | Settled | Staked | Profit | Return | Mean CLV (after fees) | t | Beat close | CLV vs Kalshi close | Fillable at ask | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R24-K@v1 | 169 | 163 | $15,966 | $499 | +3.1% | -3.21% | -4.43 | 32% | -3.21% | 28% of 155 | FAIL |
| GAP24-K@v1 | 96 | 93 | $9,300 | $-72 | -0.8% | -4.46% | -5.30 | 26% | -4.46% | 23% of 87 | interim |
| R24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| GAP24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| R24-K@v2 | 143 | 139 | $12,906 | $156 | +1.2% | -3.38% | -4.18 | 32% | -3.38% | 26% of 131 | interim |
| LG24-K@v2 | 60 | 59 | $5,900 | $309 | +5.2% | -2.30% | -1.80 | 40% | -2.30% | 22% of 54 | interim |
| R24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG12-K@v2 | 67 | 67 | $6,700 | $-1,015 | -15.2% | -1.86% | -1.98 | 44% | -1.86% | 25% of 61 | interim |

## Kalshi rules with the stake capped at the size shown at the ask (live decisions only)

Stake = min(rule stake, contracts shown at the ask x cost). History-rebuilt decisions have no depth and are left out. Informational: the rules and the tally above are unchanged.

| Rule | Live bets settled | Full staked | Capped staked | Capped profit | Capped return | CLV, dollar-weighted (capped) |
|---|---|---|---|---|---|---|
| R24-K@v1 | 145 | $14,223 | $5,798.18 | $511.04 | +8.8% | -1.36% |
| GAP24-K@v1 | 80 | $8,000 | $2,708.85 | $132.55 | +4.9% | -3.06% |
| R24-K@v2 | 123 | $11,493 | $4,438.41 | $257.88 | +5.8% | -1.25% |
| LG24-K@v2 | 52 | $5,200 | $1,881.67 | $73.45 | +3.9% | +0.96% |
| LG12-K@v2 | 60 | $6,000 | $2,686.57 | $-673.56 | -25.1% | -3.41% |

## Kalshi rules split by spread at the decision (tight = 2 cents or less)

| Rule | Tight: bets, CLV, t | Wide: bets, CLV, t |
|---|---|---|
| R24-K@v1 | 48, -2.85%, t -1.85 | 111, -3.36%, t -4.21 |
| GAP24-K@v1 | 31, -3.25%, t -2.18 | 58, -5.12%, t -5.02 |
| R24-K@v2 | 44, -2.37%, t -1.54 | 91, -3.87%, t -4.11 |
| LG24-K@v2 | 23, -3.42%, t -1.65 | 35, -1.56%, t -0.96 |
| LG12-K@v2 | 53, -3.02%, t -3.15 | 13, +2.87%, t 1.20 |

## Is the market still moving toward the model? (all target games with a Kalshi quote at the decision point)

- v1 at 24h: 445 games, slope 0.03 (t 1.5), price moved toward the model in 50%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 24h: 445 games, slope 0.08 (t 2.3), price moved toward the model in 52%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 12h: 445 games, slope 0.04 (t 2.2), price moved toward the model in 50%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.

## Decisions logged

| Model | Hours | Source | Status | Games |
|---|---|---|---|---|
| v1 | 24h | history | ok | 38 |
| v1 | 24h | live | no_valid_quote | 43 |
| v1 | 24h | live | ok | 406 |
| v1 | 24h | live | stale_ratings | 14 |
| v2 | 12h | history | ok | 27 |
| v2 | 12h | live | no_valid_quote | 82 |
| v2 | 12h | live | ok | 373 |
| v2 | 24h | history | ok | 38 |
| v2 | 24h | live | no_valid_quote | 43 |
| v2 | 24h | live | ok | 406 |
| v2 | 24h | live | stale_ratings | 14 |

Columns and method: `paper/README.md`. Raw logs: `paper/log/`.
