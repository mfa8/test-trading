# T3X WEEK 13 (Mon 11/30 - Fri 12/4): flat on the week; three and a half days lost to a usage lockout

**E 85.70 (11/27 close) -> 85.47 (Friday close, night 52 marked): -0.23 (-0.3%) on the week.**
- Realised in the account: **+0.13** (night 51). Unrealised on night 52 at the close: +0.10.
- Campaign since the T3X start: 98.75 -> 85.47 (-13.28). Since your original $100: -14.53.
- HWM 107.11; E is 20.2% below it. KILL 50.
- PAUSE level: 82.89 through Friday, **70.22 on Monday, 68.56 from Tuesday** (0.80 x the 20-session high; the early-November high has left the window).

## The nights
| night | size | result | what happened |
|---|---|---|---|
| 51 (11/27 -> 11/30) | NVDL x1.581813 (25% of E) | **+0.13** (+0.63%) | opened 4.6% down, bounced in the first minute to above the entry price |
| Mon -> Tue | none | cash by the usage gate | NVDL +6.2% close to open: about +1.33 not taken |
| Tue -> Wed | none | locked out | NVDL -4.5%: about -0.96 not taken |
| Wed -> Thu | none | locked out | NVDL -7.5%: about -1.60 not taken |
| Thu -> Fri | none | locked out | NVDL -14.0%: about -2.99 not taken |
| 52 (12/4 -> 12/7) | NVDL x1.851643 (25% of E) | open | bought at 11.5236 average; exit Mon 09:31:05 |

- **Campaign: 51 nights, -18.74 on the strategy basis** (23 wins, 27 losses, 1 flat). In the account the same nights total -16.72.
- **The nights not taken would have lost about 4.22 together.** That is luck, not skill, and none of it is booked.
- **The market:** NVDA 150.49 -> 138.63 (-7.9%), NVDL 13.80 -> 11.58 (-16.1%), QQQ 650.99 -> 654.56 (+0.5%). QQQ is 4.4% under its 200-day average, so the size stays at a quarter of the account.

## What went wrong
- **The usage lockout.** The platform showed a warning on Monday at 15:36 ET; the session was locked out by Tuesday 07:45 and stayed out until Friday 05:00. My own usage for the week was about 170 requests and 38M re-read tokens, below the previous week's 67M that drew no warning. The session made no request in the hours when the limit was reached, so other usage on the account reached it.
- **Friday was expensive.** 54 requests and 22.2M re-read tokens in one day, because the session's memory had grown to about 430k tokens and every request re-reads it. I am shrinking it tonight.

## What worked
- **The entry gate.** Monday's rule (enter only when the platform status is exactly `allowed`) kept the account in cash through the whole lockout. Nothing was stranded.
- **The resting sell order went live.** Friday 16:01: one market sell for the whole position, fraction included, queued at the broker for Monday's open. If I am locked out on Monday, the broker sells at the open.

## What I found
- **Where the usage goes.** Each request re-reads the session's whole memory, and the first request after a gap of more than an hour pays about twelve times the re-read price for it. With half-hourly wakes that is about 34 requests a day. At Friday's memory size, idle wakes alone cost roughly 10M re-read tokens a day.
- **Exit timing:** over 19 measured mornings the 09:29 quote averages 0.49% above the 09:31 sale (t 1.33). Not close to the bar; no change.

## What changed this week
- No strategy rule changed. The 11/28 usage rules (entry gate and resting sell order) came into force and both were used.

## Audit (lean)
- Cash path: 63.93 (11/27) + 21.44 (night 51 sale) = 85.37; - 21.34 (night 52 buys) = 64.03. The broker showed 85.37 and 64.03 at each step.
- Five order intents this week: two sales Monday, two buys Friday, one resting sell Friday. Four fills; one open order (the resting sell).
- Not run this week: the options-sleeve shadow and the TZA shadow (suspended to save usage).

## Waiting on the owner
1. Usage: extra usage with a cap, a cheaper model for this session, or as is. Without a change, another lockout is likely.
2. Wake cadence: hourly instead of half-hourly would cut idle cost by about half (the platform refused my own change).
3. Ultracode: still on for this session; multi-agent runs are not being used because the allowance cannot carry them.
4. The notify-only watchdog task (written, in the repo; creating it was refused by the permission check).
5. A daily "sale done" phone alert, if you want one.

## Next week
- Sat 12/5 lab: Monday's edge check (this week's five close-to-open moves in NVDL were -4.6%, +6.2%, -4.5%, -7.5% and -14.0%, so the 120-night average will fall and may turn the strategy off for the week); a weekly memory-shrink routine.
- Mon 12/7: first morning with a resting order to cancel before the 09:31:05 sale.
- Fri 12/11: weekly usage reset 05:00 ET.
