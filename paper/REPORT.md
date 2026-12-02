# Paper trading report, NCAA women's basketball

Updated 2026-12-02 21:36 UTC. Rules: [v1](RULES-2026-11-30.md), [v2](RULES-2026-11-30-v2.md). Paper bankroll $10,000 per rule, not compounded. Interim numbers are informational; a rule's verdict comes at 150 settled bets or season end.

## Tally per rule

| Rule | Bets | Settled | Staked | Profit | Return | Mean CLV (after fees) | t | Beat close | CLV vs Kalshi close | Fillable at ask | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R24-K@v1 | 12 | 7 | $700 | $-31 | -4.4% | -5.12% | -1.53 | 43% | -5.12% | 22% of 9 | interim |
| GAP24-K@v1 | 7 | 6 | $600 | $-47 | -7.8% | -5.70% | -1.46 | 50% | -5.70% | 0% of 4 | interim |
| R24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| GAP24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| R24-K@v2 | 9 | 7 | $654 | $-101 | -15.5% | -6.20% | -1.86 | 43% | -6.20% | 0% of 6 | interim |
| LG24-K@v2 | 3 | 3 | $300 | $119 | +39.5% | +2.62% | 3.60 | 100% | +2.62% | 0% of 2 | interim |
| R24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG12-K@v2 | 7 | 3 | $300 | $-180 | -59.9% | -5.91% |  | 50% | -5.91% | 20% of 5 | interim |

## Kalshi rules with the stake capped at the size shown at the ask (live decisions only)

Stake = min(rule stake, contracts shown at the ask x cost). History-rebuilt decisions have no depth and are left out. Informational: the rules and the tally above are unchanged.

| Rule | Live bets settled | Full staked | Capped staked | Capped profit | Capped return | CLV, dollar-weighted (capped) |
|---|---|---|---|---|---|---|
| R24-K@v1 | 4 | $400 | $143.03 | $20.72 | +14.5% | -0.42% |
| GAP24-K@v1 | 3 | $300 | $43.03 | $4.29 | +10.0% | +2.37% |
| R24-K@v2 | 4 | $354 | $44.00 | $3.32 | +7.5% | +2.12% |
| LG24-K@v2 | 2 | $200 | $42.65 | $4.67 | +10.9% | +2.48% |
| LG12-K@v2 | 0 | | | | | |

## Kalshi rules split by spread at the decision (tight = 2 cents or less)

| Rule | Tight: bets, CLV, t | Wide: bets, CLV, t |
|---|---|---|
| R24-K@v1 | 3, +0.96%, t 0.67 | 4, -9.67%, t -2.05 |
| GAP24-K@v1 | 2 | 4, -9.67%, t -2.05 |
| R24-K@v2 | 2 | 5, -9.58%, t -2.63 |
| LG24-K@v2 | 2 | 1 |
| LG12-K@v2 | 2 | 0 |

## Is the market still moving toward the model? (all target games with a Kalshi quote at the decision point)

- v1 at 24h: 17 games, slope 0.30 (t 1.5), price moved toward the model in 47%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 24h: 17 games, slope 0.47 (t 3.0), price moved toward the model in 41%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 12h: 17 games, slope 0.41 (t 2.4), price moved toward the model in 47%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.

## Decisions logged

| Model | Hours | Source | Status | Games |
|---|---|---|---|---|
| v1 | 24h | history | ok | 7 |
| v1 | 24h | live | no_valid_quote | 1 |
| v1 | 24h | live | ok | 18 |
| v2 | 12h | history | ok | 12 |
| v2 | 12h | live | no_valid_quote | 7 |
| v2 | 12h | live | ok | 33 |
| v2 | 24h | history | ok | 7 |
| v2 | 24h | live | no_valid_quote | 1 |
| v2 | 24h | live | ok | 18 |

Columns and method: `paper/README.md`. Raw logs: `paper/log/`.
