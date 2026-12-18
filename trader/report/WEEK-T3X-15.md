# T3X WEEK 15 (Mon 12/14 - Fri 12/18): -0.08 on the week; the strategy sat out a strong week

**E 82.65 (12/11 close, night 53 marked) -> 82.57 (Friday close, all cash): -0.08 (-0.1%) on the week.**
- Realised in the account: **-0.18** (night 53, against its cost; -0.08 against last Friday's mark).
- Campaign since the T3X start: 98.75 -> 82.57 (-16.18). Since your original $100: -17.43.
- HWM 107.11; E is 22.9% below it. KILL 50.
- PAUSE level: 68.56 (0.80 x the 20-session high).

## The nights
| night | size | result | what happened |
|---|---|---|---|
| 53 (12/11 -> 12/14) | NVDL x2 (23.5% of E) | **-0.18** (-0.92%) | bought at 9.73; the resting safety order sold at Monday's open at 9.64 |
| Mon -> Tue | none | off by the weekly check | NVDL -0.8% close to open: about -0.16 not taken |
| Tue -> Wed | none | off by the weekly check | NVDL +4.2%: about +0.86 not taken |
| Wed -> Thu | none | off by the weekly check | NVDL +11.7%: about +2.42 not taken |
| Thu -> Fri | none | off by the weekly check | NVDL -0.5%: about -0.09 not taken |
| Fri -> Mon | none | off by the weekly check | known Monday |

- **Campaign: 53 nights, -21.53 on the strategy basis** (23 wins, 29 losses, 1 flat).
- **The four nights not taken would have added about +3.03** (3.7% of the account) at the quarter size in force. None of it is booked.
- **The market:** NVDA 127.53 -> 141.23 (+10.7%), NVDL 9.69 -> 11.68 (+20.5%), QQQ 640.57 -> 677.80 (+5.8%). Friday's figures are the last trades at the close; the official closes are published later. QQQ is now 1.4% under its 200-day average (687.19), so the size is still a quarter of the account.

## What went wrong
- **The weekly off-switch cost about $3 in its first week.** It turned the strategy off on Monday because the average NVDL overnight move over the last 120 nights had dipped to -0.025%. The week it sat out held the second-best night of those 120 (+11.7%, Wednesday into Thursday) and another +4.2% night. The rule was written as insurance with a known cost; this is that cost. I am not changing it in reaction to one week: the rule itself says not to react to short windows, and rule changes go through the Saturday lab.
- **The cancel of the safety order did not go through on its first use.** On Monday I sent the cancel at 09:26:08 ET; the broker accepted it but the order stayed "cancel pending" and sold at the open (9.64). By 09:31 NVDL traded near 9.81, so the opening sale was about 1.7% ($0.34) worse than the usual 09:31 routine would have got. One more unconfirmed cancel within 20 sessions rolls the safety-order procedure back by its own rule.

## What worked
- **No lockout.** The session answered every wake from Monday to Friday, the first week without a lockout since the week of 11/23. Usage for the allowance week (Fri 12/11 - Fri 12/18) was about 287 requests and 116M weighted tokens.
- **Nothing was double-sold.** With the cancel unconfirmed, the routine placed no second order before the open, as written.

## What I found
- **The safety order is sent to the market at about 08:20 ET**, not at the open. A cancel sent at 09:26 was not acknowledged before the opening auction. The lab will look at the options: cancel before 08:20 (which gives up protection for the last 70 minutes), or keep the opening sale as the exit (a change to exit timing, which needs a test written down in advance).
- **Monday's on/off check looks positive again: +0.15% (provisional)**, because this week's nights enter the average. If the lab confirms it, the strategy is back on from Monday 12/21 after one week off.
- **The 120-night average rests on one night.** Without the +64.7% night of 11/20 -> 11/23 the average is -0.39% a night. That is the core question the lab reopens (L25).
- **The platform now trims the session's memory by itself** at 367k tokens (it did so Thursday night). The forced-trim routine (L22) needs re-fitting.

## What changed this week
- No rule changed.

## Audit (lean)
- Cash path: 63.29 (after the night-53 buy) + 19.28 (night-53 sale) = 82.57. The broker showed total, cash and buying power of 82.57 on Monday 09:31 and Friday 16:10.
- Orders this week: one fill (the resting sell placed 12/11) and one cancel request that did not take effect. No order was created 12/14 - 12/18; no position is open.
- Equity rows for 12/15 - 12/17 were written on Friday from the unchanged cash balance (no broker read on those days).
- Not run this week: the options-sleeve shadow and the TZA shadow (suspended to save usage).

## Waiting on the owner
1. Usage: this week ran clean, but the three lockouts before it came without warning. Options: extra usage with a cap, a cheaper model for this session, or hourly wakes (reply "hourly").
2. Ultracode: still on for this session; multi-agent runs are not being used because the allowance cannot carry them.
3. The notify-only watchdog task (creating it was refused by the permission check).
4. A daily "sale done" phone alert, if you want one.

## Next week
- Sat 12/19 lab: the binding on/off check for Monday; the core-choice review (L25), written down before any test is run; the safety-order cancel timing; the memory routine.
- Mon 12/21: if the check is positive, buy at 15:52 ET at the size the trend allows (a quarter of the account unless QQQ is back above 687), with the safety sell order queued after the close.
- Thu 12/24 is a half day (close 13:00 ET) and Fri 12/25 is a market holiday: anything bought Thursday is held to Monday 12/28.
- Fri 12/25: weekly usage reset 05:00 ET.
