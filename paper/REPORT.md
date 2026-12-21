# Paper trading report, NCAA women's basketball

Updated 2026-12-21 19:01 UTC. Rules: [v1](RULES-2026-11-30.md), [v2](RULES-2026-11-30-v2.md). Paper bankroll $10,000 per rule, not compounded. Interim numbers are informational; a rule's verdict comes at 150 settled bets or season end.

## Tally per rule

| Rule | Bets | Settled | Staked | Profit | Return | Mean CLV (after fees) | t | Beat close | CLV vs Kalshi close | Fillable at ask | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R24-K@v1 | 167 | 158 | $15,466 | $746 | +4.8% | -3.06% | -4.15 | 33% | -3.06% | 29% of 153 | FAIL |
| GAP24-K@v1 | 95 | 88 | $8,800 | $176 | +2.0% | -4.26% | -4.89 | 27% | -4.26% | 23% of 86 | interim |
| R24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| GAP24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| R24-K@v2 | 142 | 133 | $12,374 | $436 | +3.5% | -3.10% | -3.76 | 33% | -3.10% | 26% of 130 | interim |
| LG24-K@v2 | 60 | 56 | $5,600 | $609 | +10.9% | -1.88% | -1.43 | 42% | -1.88% | 22% of 54 | interim |
| R24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG12-K@v2 | 67 | 64 | $6,400 | $-715 | -11.2% | -1.90% | -1.94 | 44% | -1.90% | 25% of 61 | interim |

## Kalshi rules with the stake capped at the size shown at the ask (live decisions only)

Stake = min(rule stake, contracts shown at the ask x cost). History-rebuilt decisions have no depth and are left out. Informational: the rules and the tally above are unchanged.

| Rule | Live bets settled | Full staked | Capped staked | Capped profit | Capped return | CLV, dollar-weighted (capped) |
|---|---|---|---|---|---|---|
| R24-K@v1 | 141 | $13,823 | $5,684.32 | $549.90 | +9.7% | -1.16% |
| GAP24-K@v1 | 76 | $7,600 | $2,594.99 | $171.42 | +6.6% | -2.69% |
| R24-K@v2 | 118 | $11,061 | $4,323.92 | $297.38 | +6.9% | -0.98% |
| LG24-K@v2 | 49 | $4,900 | $1,797.54 | $157.58 | +8.8% | +1.64% |
| LG12-K@v2 | 57 | $5,700 | $2,657.54 | $-644.53 | -24.3% | -3.42% |

## Kalshi rules split by spread at the decision (tight = 2 cents or less)

| Rule | Tight: bets, CLV, t | Wide: bets, CLV, t |
|---|---|---|
| R24-K@v1 | 45, -2.60%, t -1.59 | 110, -3.25%, t -4.07 |
| GAP24-K@v1 | 28, -2.88%, t -1.76 | 57, -4.94%, t -4.84 |
| R24-K@v2 | 40, -1.67%, t -1.02 | 90, -3.74%, t -3.96 |
| LG24-K@v2 | 21, -3.06%, t -1.35 | 34, -1.15%, t -0.71 |
| LG12-K@v2 | 50, -3.14%, t -3.12 | 13, +2.87%, t 1.20 |

## Is the market still moving toward the model? (all target games with a Kalshi quote at the decision point)

- v1 at 24h: 431 games, slope 0.03 (t 1.6), price moved toward the model in 51%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 24h: 431 games, slope 0.08 (t 2.3), price moved toward the model in 53%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 12h: 431 games, slope 0.05 (t 2.2), price moved toward the model in 50%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.

## Decisions logged

| Model | Hours | Source | Status | Games |
|---|---|---|---|---|
| v1 | 24h | history | ok | 38 |
| v1 | 24h | live | no_valid_quote | 43 |
| v1 | 24h | live | ok | 399 |
| v1 | 24h | live | stale_ratings | 14 |
| v2 | 12h | history | ok | 27 |
| v2 | 12h | live | no_valid_quote | 82 |
| v2 | 12h | live | ok | 373 |
| v2 | 24h | history | ok | 38 |
| v2 | 24h | live | no_valid_quote | 43 |
| v2 | 24h | live | ok | 399 |
| v2 | 24h | live | stale_ratings | 14 |

Columns and method: `paper/README.md`. Raw logs: `paper/log/`.
