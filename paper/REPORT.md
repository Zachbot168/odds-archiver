# Paper trading report, NCAA women's basketball

Updated 2026-11-30 23:00 UTC. Rules: [RULES-2026-11-30.md](RULES-2026-11-30.md). Paper bankroll $10,000 per rule, not compounded. Interim numbers are informational; a rule's verdict comes at 150 settled bets or season end.

## Tally per rule

| Rule | Bets | Settled | Staked | Profit | Return | Mean CLV (after fees) | t | Beat close | CLV vs Kalshi close | Fillable at ask | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R24-K@v1 | 205 | 203 | $19,555 | $201 | +1.0% | -1.33% | -0.98 | 46% | -1.33% |  | FAIL |
| GAP24-K@v1 | 97 | 96 | $9,600 | $123 | +1.3% | -0.77% | -0.41 | 52% | -0.77% |  | interim |
| R24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| GAP24-N@v1 | 0 | 0 | | | | | | | | | waiting |

## Is the market still moving toward the model? (all target games with a Kalshi quote 24h out)

- v1: 525 games, slope 0.26 (t 6.2), price moved toward the model in 57%. Last season: 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.

## Decisions logged

| Source | Status | Games |
|---|---|---|
| history | no_valid_quote | 105 |
| history | ok | 497 |
| history | stale_ratings | 38 |

Columns and method: `paper/README.md`. Raw logs: `paper/log/`.
