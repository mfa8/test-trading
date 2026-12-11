# T3X WEEK 14 (Mon 12/7 - Fri 12/11): -2.82 on the week; four days lost to a second usage lockout

**E 85.47 (12/4 close) -> 82.65 (Friday close, night 53 marked): -2.82 (-3.3%) on the week.**
- Realised in the account: **-2.61** (night 52, against its cost; -2.72 against last Friday's mark). Unrealised on night 53 at the close: -0.10.
- Campaign since the T3X start: 98.75 -> 82.65 (-16.10). Since your original $100: -17.35.
- HWM 107.11; E is 22.8% below it. KILL 50.
- PAUSE level: 68.56 (0.80 x the 20-session high).

## The nights
| night | size | result | what happened |
|---|---|---|---|
| 52 (12/4 -> 12/7) | NVDL x1.851643 (25% of E) | **-2.61** (-12.23%) | NVDA opened 6.6% down on Monday; the resting sell order sold at the open, 10.1142 average |
| Mon -> Tue | none | locked out | NVDL -0.1% close to open: about -0.02 not taken |
| Tue -> Wed | none | locked out | NVDL +0.3%: about +0.07 not taken |
| Wed -> Thu | none | locked out | NVDL -3.3%: about -0.68 not taken |
| Thu -> Fri | none | locked out | NVDL -0.5%: about -0.11 not taken |
| 53 (12/11 -> 12/14) | NVDL x2 (23.5% of E) | open | bought at 9.73; exit Mon 09:31:05 |

- **Campaign: 52 nights, -21.35 on the strategy basis** (23 wins, 28 losses, 1 flat).
- **The nights not taken would have lost about 0.74 together.** Luck, not skill; none of it is booked.
- **The reduced size mattered on night 52.** At the full size the same night would have lost about 10.27 instead of 2.61.
- **The market:** NVDA 138.81 -> 127.41 (-8.2%), NVDL 11.58 -> 9.68 (-16.4%), QQQ 654.41 -> 640.39 (-2.1%). QQQ is 6.6% under its 200-day average, so the size stays at a quarter of the account.

## What went wrong
- **A second lockout, and I cannot predict it.** The session's last request last week was Saturday 14:35 ET (the lab). By Monday 07:45 it was locked out and stayed out until Friday 05:00. My own usage for that week was 87 requests and 53M weighted tokens, less than any earlier measured week. Other usage on the account reached the limit while this session was idle.
- **Night 52 was the worst night of the campaign in percent** (-12.2%). It was a weekend hold into a 6.6% NVDA gap.
- **Coming back was expensive.** The memory was 454k tokens after the lockout notices; the hoped-for free shrink at 09:26 did not happen, so that request and the forced shrink cost about 15M weighted tokens.

## What worked
- **The resting sell order.** This was its first real test: the session was locked out, and the broker sold at Monday's open anyway. Without it the shares would have sat unsold until today, when NVDL opened at 9.36 (about 1.40 worse than the sale).
- **The entry gate.** No position was opened that the session could not look after.

## What I found
- **The resting order's fill was good.** It filled within 1.5 seconds of the open at 10.1142, 0.34% above the opening print and 1.7% above where the 09:31:05 routine would have sold that morning. One morning is not evidence; exit timing stays as it is.
- **A fractional market sell placed after Friday's close** is accepted as one order, survives the weekend and fills at the open.
- **Do not count on a free memory shrink.** It happened once (11/30) and not on 12/4 or 12/11. The keep-warm timer at 08:40 now runs every exit morning.

## What changed this week
- No strategy rule changed. Ops only: the 08:40 keep-warm timer is now unconditional.

## Audit (lean)
- Cash path: 64.03 (12/4) + 18.73 (night 52 sale) = 82.75 as the broker shows it (one cent of rounding); - 19.46 (night 53 buy) = 63.29. The broker showed 82.75 and 63.29 at each step.
- Three order intents this week: the resting sell that filled Monday, one buy Friday, one resting sell Friday. Two fills; one open order (the resting sell for night 53).
- Not run this week: the options-sleeve shadow and the TZA shadow (suspended to save usage).

## Waiting on the owner
1. Usage: the session has now been locked out for most of two weeks running. Options: extra usage with a cap, a cheaper model for this session, or hourly wakes (reply "hourly"). Without a change, expect the same next week.
2. Ultracode: still on for this session; multi-agent runs are not being used because the allowance cannot carry them.
3. The notify-only watchdog task (creating it was refused by the permission check).
4. A daily "sale done" phone alert, if you want one.

## Next week
- Sat 12/12 lab: Monday's on/off check. This week's five close-to-open moves in NVDL were -13.0%, -0.1%, +0.3%, -3.3% and -0.5%; the 120-night average was +0.16% last week and may turn negative, which would switch the strategy off for the week of 12/14 (night 53 still exits Monday).
- Mon 12/14: cancel the resting order at 09:26, sell at 09:31:05; if locked out, the broker sells at the open.
- Fri 12/18: weekly usage reset 05:00 ET.
