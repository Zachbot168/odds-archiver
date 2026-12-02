# Paper trading report, NCAA women's basketball

Updated 2026-12-02 23:00 UTC. Rules: [v1](RULES-2026-11-30.md), [v2](RULES-2026-11-30-v2.md). Paper bankroll $10,000 per rule, not compounded. Interim numbers are informational; a rule's verdict comes at 150 settled bets or season end.

## Tally per rule

| Rule | Bets | Settled | Staked | Profit | Return | Mean CLV (after fees) | t | Beat close | CLV vs Kalshi close | Fillable at ask | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R24-K@v1 | 16 | 8 | $800 | $-131 | -16.3% | -2.74% | -0.73 | 50% | -2.74% | 33% of 12 | interim |
| GAP24-K@v1 | 11 | 7 | $700 | $-147 | -21.0% | -2.90% | -0.67 | 57% | -2.90% | 29% of 7 | interim |
| R24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| GAP24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| R24-K@v2 | 16 | 8 | $754 | $-201 | -26.7% | -3.69% | -0.96 | 50% | -3.69% | 17% of 12 | interim |
| LG24-K@v2 | 5 | 4 | $400 | $19 | +4.6% | +5.45% | 1.90 | 100% | +5.45% | 33% of 3 | interim |
| R24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG12-K@v2 | 7 | 4 | $400 | $-112 | -28.0% | -0.61% | -0.09 | 67% | -0.61% | 20% of 5 | interim |

## Kalshi rules with the stake capped at the size shown at the ask (live decisions only)

Stake = min(rule stake, contracts shown at the ask x cost). History-rebuilt decisions have no depth and are left out. Informational: the rules and the tally above are unchanged.

| Rule | Live bets settled | Full staked | Capped staked | Capped profit | Capped return | CLV, dollar-weighted (capped) |
|---|---|---|---|---|---|---|
| R24-K@v1 | 4 | $400 | $143.03 | $20.72 | +14.5% | -0.42% |
| GAP24-K@v1 | 3 | $300 | $43.03 | $4.29 | +10.0% | +2.37% |
| R24-K@v2 | 4 | $354 | $44.00 | $3.32 | +7.5% | +2.12% |
| LG24-K@v2 | 2 | $200 | $42.65 | $4.67 | +10.9% | +2.48% |
| LG12-K@v2 | 1 | $100 | $6.43 | $-6.43 | -100.0% | +10.00% |

## Kalshi rules split by spread at the decision (tight = 2 cents or less)

| Rule | Tight: bets, CLV, t | Wide: bets, CLV, t |
|---|---|---|
| R24-K@v1 | 3, +0.96%, t 0.67 | 5, -4.95%, t -0.83 |
| GAP24-K@v1 | 2 | 5, -4.95%, t -0.83 |
| R24-K@v2 | 2 | 6, -5.66%, t -1.15 |
| LG24-K@v2 | 2 | 2 |
| LG12-K@v2 | 3, -0.61%, t -0.09 | 0 |

## Is the market still moving toward the model? (all target games with a Kalshi quote at the decision point)

- v1 at 24h: 19 games, slope 0.41 (t 2.1), price moved toward the model in 53%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 24h: 19 games, slope 0.56 (t 3.5), price moved toward the model in 47%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 12h: 19 games, slope 0.46 (t 2.7), price moved toward the model in 53%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.

## Decisions logged

| Model | Hours | Source | Status | Games |
|---|---|---|---|---|
| v1 | 24h | history | ok | 9 |
| v1 | 24h | live | no_valid_quote | 1 |
| v1 | 24h | live | ok | 34 |
| v2 | 12h | history | ok | 12 |
| v2 | 12h | live | no_valid_quote | 7 |
| v2 | 12h | live | ok | 33 |
| v2 | 24h | history | ok | 9 |
| v2 | 24h | live | no_valid_quote | 1 |
| v2 | 24h | live | ok | 34 |

Columns and method: `paper/README.md`. Raw logs: `paper/log/`.
