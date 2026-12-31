# Paper trading report, NCAA women's basketball

Updated 2026-12-31 19:01 UTC. Rules: [v1](RULES-2026-11-30.md), [v2](RULES-2026-11-30-v2.md). Paper bankroll $10,000 per rule, not compounded. Interim numbers are informational; a rule's verdict comes at 150 settled bets or season end.

## Tally per rule

| Rule | Bets | Settled | Staked | Profit | Return | Mean CLV (after fees) | t | Beat close | CLV vs Kalshi close | Fillable at ask | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R24-K@v1 | 201 | 183 | $17,966 | $-225 | -1.3% | -3.39% | -5.22 | 30% | -3.39% | 28% of 187 | FAIL |
| GAP24-K@v1 | 113 | 104 | $10,400 | $-147 | -1.4% | -4.66% | -6.15 | 24% | -4.66% | 24% of 104 | interim |
| R24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| GAP24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| R24-K@v2 | 167 | 156 | $14,533 | $-280 | -1.9% | -3.64% | -5.01 | 29% | -3.64% | 26% of 155 | FAIL |
| LG24-K@v2 | 71 | 64 | $6,400 | $350 | +5.5% | -2.58% | -2.18 | 37% | -2.58% | 23% of 65 | interim |
| R24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG12-K@v2 | 77 | 73 | $7,300 | $-1,260 | -17.3% | -2.20% | -2.51 | 40% | -2.20% | 24% of 71 | interim |

## Kalshi rules with the stake capped at the size shown at the ask (live decisions only)

Stake = min(rule stake, contracts shown at the ask x cost). History-rebuilt decisions have no depth and are left out. Informational: the rules and the tally above are unchanged.

| Rule | Live bets settled | Full staked | Capped staked | Capped profit | Capped return | CLV, dollar-weighted (capped) |
|---|---|---|---|---|---|---|
| R24-K@v1 | 166 | $16,323 | $6,984.66 | $168.17 | +2.4% | -2.28% |
| GAP24-K@v1 | 92 | $9,200 | $3,425.68 | $130.52 | +3.8% | -4.05% |
| R24-K@v2 | 141 | $13,220 | $5,359.02 | $15.58 | +0.3% | -2.46% |
| LG24-K@v2 | 57 | $5,700 | $2,239.14 | $156.14 | +7.0% | -0.21% |
| LG12-K@v2 | 66 | $6,600 | $2,995.39 | $-739.82 | -24.7% | -3.76% |

## Kalshi rules split by spread at the decision (tight = 2 cents or less)

| Rule | Tight: bets, CLV, t | Wide: bets, CLV, t |
|---|---|---|
| R24-K@v1 | 62, -2.92%, t -2.42 | 118, -3.64%, t -4.76 |
| GAP24-K@v1 | 39, -3.45%, t -2.86 | 62, -5.41%, t -5.59 |
| R24-K@v2 | 56, -2.56%, t -2.09 | 97, -4.26%, t -4.73 |
| LG24-K@v2 | 27, -3.77%, t -2.11 | 36, -1.69%, t -1.07 |
| LG12-K@v2 | 59, -3.32%, t -3.79 | 13, +2.87%, t 1.20 |

## Is the market still moving toward the model? (all target games with a Kalshi quote at the decision point)

- v1 at 24h: 529 games, slope 0.02 (t 1.3), price moved toward the model in 48%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 24h: 529 games, slope 0.07 (t 2.3), price moved toward the model in 49%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 12h: 529 games, slope 0.04 (t 2.1), price moved toward the model in 47%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.

## Decisions logged

| Model | Hours | Source | Status | Games |
|---|---|---|---|---|
| v1 | 24h | history | ok | 39 |
| v1 | 24h | live | no_valid_quote | 57 |
| v1 | 24h | live | ok | 498 |
| v1 | 24h | live | stale_ratings | 14 |
| v2 | 12h | history | ok | 27 |
| v2 | 12h | live | no_valid_quote | 111 |
| v2 | 12h | live | ok | 459 |
| v2 | 24h | history | ok | 39 |
| v2 | 24h | live | no_valid_quote | 57 |
| v2 | 24h | live | ok | 498 |
| v2 | 24h | live | stale_ratings | 14 |

Columns and method: `paper/README.md`. Raw logs: `paper/log/`.
