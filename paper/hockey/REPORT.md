# Hockey value paper trading (SHL, Liiga)

Updated 2026-12-20T18:01:27Z. Rules: paper/RULES-HOCKEY-VALUE-2026-12-03.md. Paper only, no money.

Bet when a venue beats Pinnacle's no-vig price by 2% or more at the 6 h, 2 h or 30 min check. CLV is against the latest Pinnacle price we saw before start; ROI uses Kalshi settlements.

| Group | Bets | Mean edge | CLV graded | Mean CLV | CLV t | Settled | ROI | ROI t |
|---|---|---|---|---|---|---|---|---|
| **Primary: DraftKings + BetRivers** | 17 | +3.3% | 11 | +2.4% | 1.6 | 17 | -2.9% | -0.1 |
| All venues | 21 | +3.2% | 14 | +2.2% | 1.8 | 21 | -12.3% | -0.5 |
| betrivers | 5 | +3.1% | 4 | +1.0% | 0.5 | 5 | -6.4% | -0.1 |
| draftkings | 12 | +3.4% | 7 | +3.3% | 1.5 | 12 | -1.5% | -0.0 |
| espnbet | 3 | +2.6% | 2 | +1.8% | 1.6 | 3 | -36.3% | -0.6 |
| hardrockbet | 1 | +2.4% | 1 | +0.6% | - | 1 | -100.0% | - |
| first trigger at 6 h | 8 | +3.8% | 8 | +3.6% | 2.0 | 8 | +6.1% | 0.1 |
| first trigger at 2 h | 6 | +2.5% | 6 | +0.3% | 0.3 | 6 | -25.0% | -0.5 |
| first trigger at 0.5 h | 7 | +3.0% | 0 | - | - | 7 | -22.6% | -0.6 |

Verdict at 150 settled primary bets (now 17): pass needs mean CLV > 0 with t > 2 and ROI > 0, same as the backtest.

Recent bets:

| Placed | Game | Venue | Team | Price | Edge | Check |
|---|---|---|---|---|---|---|
| 2026-12-19T13:01 | HPK v HIFK | espnbet | HPK | 1.65 | +2.4% | 2 h |
| 2026-12-19T13:01 | HPK v HIFK | hardrockbet | HPK | 1.65 | +2.4% | 2 h |
| 2026-12-19T13:01 | HPK v HIFK | betrivers | HPK | 1.65 | +2.4% | 2 h |
| 2026-12-18T10:30 | JYP v Ässät | draftkings | Ässät | 2.9 | +4.2% | 6 h |
| 2026-12-18T10:30 | Pelicans v TPS | draftkings | TPS | 2.4 | +6.6% | 6 h |
| 2026-12-16T10:30 | HIFK v Pelicans | draftkings | Pelicans | 2.45 | +3.9% | 6 h |
| 2026-12-16T10:30 | Sport v JYP | betrivers | Sport | 2.38 | +3.0% | 6 h |
| 2026-12-15T14:30 | KooKoo v KalPa | betrivers | KooKoo | 2.3 | +2.5% | 2 h |
| 2026-12-12T14:30 | KooKoo v Ilves | draftkings | KooKoo | 3.8 | +2.1% | 0.5 h |
| 2026-12-12T13:01 | Kiekko-Espoo v Lukko | espnbet | Kiekko-Espoo | 2.0 | +2.9% | 2 h |
| 2026-12-12T09:01 | HPK v JYP | draftkings | HPK | 2.2 | +3.1% | 6 h |
| 2026-12-12T09:01 | KooKoo v Ilves | betrivers | KooKoo | 3.9 | +4.2% | 6 h |
| 2026-12-12T09:01 | Kiekko-Espoo v Lukko | draftkings | Kiekko-Espoo | 2.14 | +3.1% | 6 h |
| 2026-12-11T16:01 | Sport v Jukurit | espnbet | Jukurit | 1.91 | +2.7% | 0.5 h |
| 2026-12-11T16:01 | SaiPa v KalPa | draftkings | SaiPa | 1.49 | +2.5% | 0.5 h |
| 2026-12-09T10:30 | Ässät v KooKoo | draftkings | Ässät | 1.46 | +2.5% | 6 h |
| 2026-12-08T16:01 | HIFK v Sport | draftkings | Sport | 2.8 | +3.4% | 0.5 h |
| 2026-12-05T14:30 | KooKoo v Kiekko-Espoo | draftkings | KooKoo | 2.6 | +4.1% | 0.5 h |
| 2026-12-05T14:01 | Örebro HK v Malmö Redhawks | draftkings | Malmö Redhawks | 2.02 | +3.1% | 0.5 h |
| 2026-12-05T12:30 | Djurgårdens IF v Timrå IK | draftkings | Djurgårdens IF | 2.2 | +2.5% | 2 h |
