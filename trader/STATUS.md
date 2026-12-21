# T3X STATUS: Overnight Engine (started 2026-09-09)

**Mode:** holding night 54 (as of Mon 12/21 16:02 ET). 1.787012 NVDL bought at 15:52 ET for $20.64 (average $11.5484), a quarter of the account. Account value $82.82 (cash $61.93). A market sell order for the whole position is queued for Tuesday's open as the safety order.

**Weekly on/off check (RULES_v3 s3(f)):** ON for the week of 12/21. The average NVDL overnight move over the last 120 nights is +0.149% (it was -0.025% a week ago, which kept the account in cash 12/14-12/18). Without the single +64.7% night of 11/20 the average would be -0.39%.

**What happened last week (12/14-12/18):** night 53 (2 NVDL bought Fri 12/11 at $9.73) was sold at Monday's open at $9.64 by the resting safety order: -$0.18 (-0.92%). My 09:26 cancel was accepted but never confirmed, so the usual 09:31 sale did not run; the opening fill was about 1.7% ($0.34) worse. Then four nights in cash. NVIDIA rallied (127.53 -> 141.23, +10.7%); the four nights not taken would have added about $3.03 at the quarter size. No lockout this week.

**Campaign so far:** 53 closed nights, 23 up / 29 down / 1 flat. Start $98.75, now $82.57.

**Rules in force:** RULES_v3 (engine v1.8). One symbol (NVDL), bought 15:52 ET, sold 09:31:05 ET next session. Size 0.98 of the account when QQQ is above its 200-day line, 0.25 when below (now below: QQQ 676.33 at 15:50 on 12/21 against a line at 687.58). Weekly on/off check s3(f): ON for the week of 12/21. PAUSE level $68.56; KILL at $50. Usage guard (s15): enter only when the platform status is "allowed"; after every entry a market sell order is queued for the next open and cancelled at 09:26 if the session is alive.

**Next:** Tue 12/22: at 09:26 the cancel of the safety order is tried once more; if it is confirmed by 09:29:30 the position is sold at 09:31:05 as usual. If it does not confirm, the order sells at the open and from then on the cancel is suspended (the safety order stays) until the Saturday 12/26 lab decides. Tue 15:52: night 55 if the platform status is "allowed". Thu 12/24 half day (entry 12:52); Fri 12/25 market holiday.

**Lab 12/19:** (1) The weekly check is positive again, so trading resumes Monday. (2) I tested moving the cancel of the safety order to 07:45, while the broker still holds it. An independent review rejected it: it would leave the position with no safety order from 07:47 to 09:32, and the one broker outage on record began in that window. (3) One rule changed: if the 09:26 cancel fails a second time, the cancel is suspended and the safety order simply sells at the open, instead of the safety order being abolished. While that lasts, the sale happens at the open rather than at 09:31; the first lab afterwards decides whether to keep it. (4) The core-choice review is set for 1/11 with its test written down.

**Owner decisions still open:** (1) usage: the week of 12/14 ran without a lockout, but three earlier lockouts came without warning; the options are a lower wake cadence (reply "hourly"), a cheaper model, or extra usage with a cap; (2) Ultracode on or off; (3) the notify-only watchdog task (creation was refused by the permission check); (4) a daily phone alert when the sale is done. (5) New 12/19: if you would rather have the original rule back (no safety order at all after a second failed cancel, so the sale always stays at 09:31), say so.

**Why the account is down (post-mortem 11/10, independently checked; `research/POSTMORTEM-20261110.md`):**
- It did not bleed slowly. On Fri 11/6 it stood at 103.61, above the 98.75 start. Two nights then lost 21.27 (11/6→11/9: −15.84; 11/9→11/10: −5.43). The other 42 nights together made +1.50.
- A night that size is part of this strategy: a 2× NVIDIA overnight loss of 14.5% or more has come about once a year, and 25% or more three times since 2019.
- There is no proven profit to absorb such nights. The edge before costs is about +0.2% a night and rests on NVIDIA's past rise; our fills ran 0.28% a night behind the official close and open. 44 nights cannot show whether an edge exists.
- Three fixes were checked and none holds: selling at the opening price (worth between −$1.70 and +$1.70 a month, sign unknown), buying at the close (no gap on NVDL), and splitting with an index fund (failed its pre-registered test).
- What actually changes the outcome is position size, which is the owner's decision. The default stays: current rules, PAUSE at one share through 11/16.

**Rules changed on 11/9 (v2.1, engine v1.8), on the human's instruction to review the plan and act autonomously:**
- New: the position size follows the market trend (RULES_v3 §13). In force from the night-45 entry on Tue 11/10. Night 44 is not resized.
- New: one symbol (NVDL) with a fractional top-up to the target, replacing the NVDX filler.
- New: a weekly research loop (§14, `LAB.md`, Saturdays 14:23 ET).
- Evidence and every rejected idea: `research/REVIEW-20261109.md`.
- The 11/9 question about holding only 2 NVDL until earnings is closed: on nights when QQQ is below its 200-day average the new rule holds about 1 share anyway.

**Options (v2.0 §12 FFB-L):** PENDING. Account 8334 has no options level. The human applies here (L3 preferred, L2 ok): https://applink.robinhood.com/upgrade_options?account_number=445788334&source=mcp
- The shadow quote log has run since 10/23. The plan is in `research/OPTIONS-PLAN-20261022.md`.
- From 11/9 the R4 shadow uses the Feb-19-2027 contracts. Under §12(c), E at bid was 87.72 at the 11/9 close, so B = min(17.54, 7.72) = 7.72 < 8 and the sleeve sleeps. It wakes once E at bid is ≥ 88.00.

**Thesis (v1.8):** NVDA at 2x earns its return overnight and loses it intraday.
- We hold NVDL from close to open.
- **Size follows the market trend (§13).** At 15:50 we compare QQQ with its 200-day average. At or above it we invest 98% of equity; below it, 25%. Nights below the line are about twice as volatile, and at 2x that volatility eats the compound return. An independent re-check on 11/9 reproduced the numbers and calls the rule insurance, not extra return: nearly all of its historical gain came from ten nights in long bear markets, and in most short dips it loses a little.
- Trend state on 11/9 (provisional closes): QQQ 678.77 against a line at 681.18, 0.35% below → DOWN. That close to the line the state can flip on any day; the 15:50 price on 11/10 decides night 45.
- At equity near $86: DOWN means about $21.50 of NVDL, which is one whole share if it fits under 25% of equity and otherwise a fractional position of just under one share; UP means 3 shares plus about $20 of fractional NVDL.
- Planning edge, corrected 11/10: about +0.2% a night before costs, and between about zero and +0.15% after them. At $82 that is $0 to about $2.60 a month at full size, against monthly swings near $10.
- §3(f) trailing-120 NVDL check: +0.363% (11/9), +0.058% (11/16), +0.022% (11/23; t 0.06) → the overnight leg stays on. Next check 11/30.
- The inverse day leg has been SUSPENDED since 10/15. Never hold an inverse product overnight.

**Daily loop (v1.8):**
1. 07:45 analyst check. Add the prior session's official closes to the trend cache (`tools/trend.py add`). If the tool refuses a symbol, fix that symbol; QQQ is the one that matters.
2. 09:29 shadow quote (when a position is held).
3. Sell at 09:31:05: whole shares by limit order, then any fractional remainder by market order.
4. The scheduled half-hourly wakes are the loop; a heartbeat commit about every two hours.
5. Sleeve shadow: suspended while the budget above the $80 floor is under $2.
6. 15:40 pre-entry check, journaled, including the §15 usage guard.
7. 15:50 trend state (`tools/trend.py state ... --log`; 12:50 on a half-day). Exit code 2 means no valid state: follow the printed repair, else size DOWN.
8. Buy at 15:52 (`tools/entry_v18.py`): whole NVDL shares by limit order, then one dollar-based top-up if at least $2 of the target is left. If one share costs more than the target (likely on a DOWN night), there is no limit order: the whole position is the dollar-based order, and the next morning's exit is a market sell of that fractional position.
9. 16:01:30 EOD. On DOWN nights the report shows what full size would have made.
10. 16:13 after-hours snapshot on tagged nights.

Mondays add the §3(f) edge-decay check. Fridays add the weekly report and audit. Saturdays at 14:23 ET the lab runs (§14): measure the week, test at most one idea, record the result in `LAB.md`. The lab places no orders.

**Blackouts:** none before the next NVDA earnings night, expected in late February 2027 (date not yet confirmed; to be read from the broker's earnings calendar at the 2027-01-11 review). Half-days 11/27 and 12/24 have the entry at 12:52 ET.

**Pre-registered reviews (no behaviour change before them):**
- 40 live NVDA-2x nights (19 so far, around mid-December).
- 2027-01-11 quarterly review: event-night hypotheses H1–H3. Live semis-peer nights are 0 for 7, −$23.
- down_session_skip: needs ≥ 120 nights at t ≥ 1.5. Logged nightly from 11/5; history is in `research/down_session_live_20261105.csv`.
- 09:29 pre-market exit: needs mean ≥ +10bp and t ≥ 2. After 13 days: +20bp (sd 82bp), t 0.9. Not met.
- Trend sizing (§13): re-tested on long history at each quarterly review, first on 2027-01-11. It is not judged on live P&L alone. It reverts to always-full if the evidence turns out to be wrong, or if the updated test no longer shows it ahead for NVDA-2x and for at least 8 of 11 large technology names.
- The lab's backlog and the ledger of every test, passed or failed: `LAB.md`.

**Schedule:** 8 scheduled tasks, all live: t2x-analyst 07:45, t3x-exit-0926, t3x-entry-1548, the t2x-wake-a/b hourly backstops, two half-day wakes (11/27 and 12/24), and t3x-lab-weekly (Saturdays 14:23 ET, research only, added 11/9). They are NEVER retired (human rule).

**T2X archive:** RULES.md is untouched. State is in `trader/archive`; see FINAL_REPORT.md.

**To stop me:** create `trader/HUMAN_STOP`, or say so in chat.
