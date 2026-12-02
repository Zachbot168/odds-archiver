# Paper trading report, NCAA women's basketball

Updated 2026-12-02 17:01 UTC. Rules: [v1](RULES-2026-11-30.md), [v2](RULES-2026-11-30-v2.md). Paper bankroll $10,000 per rule, not compounded. Interim numbers are informational; a rule's verdict comes at 150 settled bets or season end.

## Tally per rule

| Rule | Bets | Settled | Staked | Profit | Return | Mean CLV (after fees) | t | Beat close | CLV vs Kalshi close | Fillable at ask | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R24-K@v1 | 12 | 5 | $500 | $-52 | -10.4% | -7.50% | -1.77 | 40% | -7.50% | 22% of 9 | interim |
| GAP24-K@v1 | 7 | 5 | $500 | $-52 | -10.4% | -7.50% | -1.77 | 40% | -7.50% | 0% of 4 | interim |
| R24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| GAP24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| R24-K@v2 | 9 | 5 | $500 | $-52 | -10.4% | -7.50% | -1.77 | 40% | -7.50% | 0% of 6 | interim |
| LG24-K@v2 | 3 | 2 | $200 | $114 | +56.8% | +2.27% |  | 100% | +2.27% | 0% of 2 | interim |
| R24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG12-K@v2 | 7 | 2 | $200 | $-80 | -39.8% | -5.91% |  | 50% | -5.91% | 20% of 5 | interim |

## Kalshi rules split by spread at the decision (tight = 2 cents or less)

| Rule | Tight: bets, CLV, t | Wide: bets, CLV, t |
|---|---|---|
| R24-K@v1 | 1 | 4, -9.67%, t -2.05 |
| GAP24-K@v1 | 1 | 4, -9.67%, t -2.05 |
| R24-K@v2 | 1 | 4, -9.67%, t -2.05 |
| LG24-K@v2 | 1 | 1 |
| LG12-K@v2 | 2 | 0 |

## Is the market still moving toward the model? (all target games with a Kalshi quote at the decision point)

- v1 at 24h: 12 games, slope 0.08 (t 0.6), price moved toward the model in 42%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 24h: 12 games, slope 0.19 (t 1.5), price moved toward the model in 33%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 12h: 12 games, slope 0.15 (t 1.1), price moved toward the model in 42%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.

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
