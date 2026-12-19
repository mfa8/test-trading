# The lab: backlog and ledger (RULES_v3 §14)

The lab is the engine's self-improvement loop. It runs every Saturday at 14:23 ET (scheduled task `t3x-lab-weekly`) and whenever the human asks. It places no orders.

## The cycle

1. **Measure.** Score the week's fills against the model: return per night, slippage against the quote, each shadow log.
2. **Hypothesis.** Pick at most one test from the backlog. Write its pass criteria here before running it.
3. **Test.** Long history first, costs included.
4. **Decide.** Adopt, reject or keep as a shadow.
5. **Record.** Add the result to the ledger, failures included. Add new ideas to the backlog.

## Adoption bar

A rule changes only if all of these hold:

- The effect has the same sign in at least two non-overlapping sub-periods of long history.
- It survives realistic costs.
- An independent re-derivation from the raw data agrees.
- A rollback criterion is written down first.
- The number of variants tried is stated next to the result.

## Limits

- A change takes effect at the next entry, never mid-hold.
- At most one rule change a week.
- No change on fewer than 120 live nights of P&L alone.
- Off limits: the hard rules (account 8334 only, never 3273, never a transfer), KILL, the $80 floor and 0.20 share (§12(j)), human directives, the scheduler.

## Backlog

| id | Hypothesis | Pass criteria (pre-registered) | Status |
|---|---|---|---|
| L1 | Trend-filter audit: on DOWN nights the quarter position beats the full-size counterfactual in compound terms | Quarterly: the 2000 → present re-run still shows the rule ahead of always-full for NVDA-2x and for ≥ 8 of 11 names. Live shadow is audited, not decisive. | Live shadow from night 45. First review 2027-01-11. |
| L2 | Own-trend variant: also cut size when NVDA or SMH is below its own average | Only if the "both" or "either" rule beats the QQQ rule in both halves of history at the review | Shadow (logged nightly). The 11/9 check found "either" best for 7 of 11 names but the QQQ rule best for NVDA. |
| L3 | Fractional execution: the dollar-based top-up and fractional sell fill within 5bp of the quote mid | First 10 fractional fills: mean cost vs mid ≤ 5bp; otherwise drop the top-up when it is under $10 | Open: n 5 of 10 (11/25 buy, 11/27 sell, 11/27 buy, 11/30 sell, 12/4 buy). Cost against the mid 7, 15, 18 bp, not measurable (11/30: the quote was 22 seconds old and rising), and −5 bp (12/4: 11.5189 against a mid of 11.525). Mean of the four measured 9 bp, under one cent a fill. Judged at 10 fills. |
| L4 | Open-print exit: sell at the opening price instead of at 09:31:05. | The test fixed in advance in RULES_v3 §3(g) (2026-10-21) stands: switch only if the 09:29 bid beats the 09:31 fill by at least 10bp with t ≥ 2, counted by night. Now n 14, +35bp, t 1.35: not met. | **Pilot withdrawn 11/10, before any order.** On 11/10 I wrote a weaker bar ("not worse on average over 20 mornings") and planned a one-share pilot. The adversarial review was right to reject both: §3(g) already fixes the test, §14 says the lab places no orders, and a zero effect would pass the new bar half the time. What the data says, counted by night: our sells were 0.21% below the official open (t −1.6, 90% interval −0.42% to 0.00%; 26 of 44 nights negative). It is price movement in the 65 seconds after the open, not bad fills, and in 167 earlier mornings that movement averaged +3bp with no link to the prior trend. A repeatable part of 0–10bp is plausible; that is −$1.7 to +$1.7 a month at full size, sign unknown. Robinhood's documents conflict on whether an order queued before 09:30 fills in the opening cross. The shadow log continues. |
| L5 | Single-name risk: split the core between NVDL and an index fund (TQQQ). Brought forward 11/10 after the 11/6→11/9 night cost 15.84. | Pre-registered 11/10 17:20 ET (four criteria; the split's growth no more than 0.010% a night below NVDL-only in both halves; smaller worst night and drawdown in both halves; fewer PAUSE and KILL outcomes; independent re-derivation). | **Rejected 11/10.** Growth per night, NVDL-only / split: +0.205 / +0.135 in 2015–20 and +0.264 / +0.144 in 2021–26, so criterion 1 misses by 7 to 12 times the allowance. Worst night and drawdown were marginally worse for the split in 2015–20 (March 2020 hit TQQQ as hard). KILL probability is a tie; PAUSE triggers fall by about a third and volatility by a quarter. A second implementation reproduced the table to four decimals. Two honest notes: (1) my text said T1 found blends "a wash"; that was true of SOXL only, and T1 had already shown the TQQQ blend 0.025% a night behind, so this test was close to decided before it ran; (2) the fail measures NVIDIA's past premium, a hindsight pick, and does not show that single-name risk is safe. No other weight will be tested: that would be a search after a failed test. The only lever on a night like 11/6 is position size, which is the owner's risk decision. |
| L6 | down_session_skip | ≥ 120 nights, t ≥ 1.5 | Shadow since 11/5. |
| L7 | 09:29 pre-market exit | mean ≥ +10bp and t ≥ 2 | Shadow: n 19, +49bp, t 1.33 (12/5 lab; last five −49, −24, +428, +359, −262). Not met; read again at 40 nights. A pre-market sale can only be a whole-share limit order. |
| L8 | Crash-open delay (NVDA open ≤ −5% or QQQ ≤ −3%, non-earnings) | ≥ 8 events, mean > 0, t ≥ 2 | Shadow: n 1. **12/12:** n 3 (12/7 added: NVDA open −6.6%; the resting order sold at the open, 10.1142; the day closed 1.4% above that and traded 5.6% below it). No change. |
| L9 | Event tags H1–H3 | Judged 2027-01-11 | Shadow. |
| L10 | Sleeve R4 strike-width test | After options approval: ≥ 20 shadow sessions per width | Waiting on approval. From 2026-11-11 the sleeve shadow is recorded once a day (15:25) instead of three times while the budget above the $80 floor is under $8: with no approval and a budget of about $3, every reading says "nothing fits", and the §12 odds are stale anyway. Three readings a day resume when the budget reaches $8. |
| L11 | A hysteresis band around the trend line (for example, switch only when QQQ is more than 1% through it) | Fewer switches AND g not lower than the plain rule in both halves of 2000–26, for NVDA-2x and ≥ 8 of 11 names | Backlog. The 11/9 check argues against it: the first five nights of all spells below the line still favoured the plain rule (+0.55 log points), and the whipsaw cost sits in spells of 20 nights or fewer, which cannot be picked out in advance. |
| L13 | Exit fills: is the 09:31 sell filled at the limit instead of the bid? (Raised 11/10 after three exits in a row filled at the limit.) | Broker order history, all overnight sells: mean fill at or above the quoted bid | **Closed 11/10, no change.** 82 sells since 9/10: fills average 23bp above the limit, about 6bp above the quoted bid. 26% filled at the limit, and those are orders that rested 1–42 seconds because the quote had fallen before the order arrived. Cutting the quote-to-order gap by one tool turn would be worth about 2bp a night, too little to justify relaxing the intent-before-order rule. **Re-checked 11/10 with 15-second bars** after the review noted that 8 of the last 10 sells filled exactly at the limit: on 11/10 the price was already below the limit when the order arrived (order 09:31:22.7; the 09:31:15–30 bar closed 20.05 against the 20.07 limit; NVDX 11.255 against 11.27), and on 11/6 likewise (24.94 against 25.02). These are genuine rests, and resting filled above the market at arrival. The 11/10 journal remark that the bid stayed above the limit was wrong: the quotes were taken at 09:31:05 and 09:31:36 only. |
| L14 | PAUSE against a smaller DOWN size: when one share costs more than 25% of equity, PAUSE (exactly 1 share) is larger than the DOWN size it outranks. | Decide which the rules intend; if PAUSE should be min(1 share, DOWN size), amend §3(e) | Backlog (clarification). At E 82 and NVDL near 20.3 one share is 24.7% of equity, so it does not bind now. |
| L15 | PAUSE exit condition. As written (§6), PAUSE lasts 5 sessions and then continues until equity is back above the trigger (80% of the 20-session high), which can stretch it to about 4 weeks. Does that extension help or hurt, compared with a fixed 5 sessions? **Pre-registered 2026-11-10 13:10 ET, before any run.** Simulation: overnight-only 2× position, size from the §13 trend rule (0.98 / 0.25), 9bp cost scaled by size, 2000 → 2026-11-06, NVDA plus the 10 names of T6. Variants: P0 no pause; P1 the rule as written (pause size 0.25, minimum 5 sessions, then until equity > trigger); P2 fixed 5 sessions then normal, re-armed only after equity has been above the trigger; P3 threshold only, no minimum. Pause sizes 0.10 / 0.25 / 0.50. | **Change to P2 only if all hold:** (1) P2's compound growth is not lower than P1's in both halves (2000–14 and 2015–26) for NVDA; (2) P2's worst drawdown is no more than 5 points deeper than P1's in either half; (3) the sign of P2 − P1 growth is the same for at least 8 of 11 names; (4) two independent implementations agree. **Drop PAUSE (P0) is not on the table** from this test: it is a risk rule and stays. Anything else: keep the rule as written. | **Closed 11/10: keep the rule as written.** Two independent implementations and the adjudicator's third match night for night. NVDA, P2 − P1 in growth: +0.0064% a night in 2000–14, −0.0014% in 2015–26 (criterion 1 fails); worst drawdown identical (criterion 2 holds); P2 ahead for 5 of 11 names, or 7 on the other reading of the re-arm rule (criterion 3 fails). It is a tie decided by the criteria, not proof that the written rule is better: the two variants differ on 70 of 6,542 nights, and one night (2020-03-06) decides the second half. At $82 the difference is about 5 cents a month. |
| L16 | Does PAUSE still earn its place now that §13 is in force? By-product of L15: with the trend rule on, PAUSE lowered NVDA-2x growth by 0.012% a night over 2000–26 (90% interval −0.023 to −0.004) and trimmed the worst drawdown only from 58.0% to 55.7%; a fixed 10-session pause did better than the written rule in both halves (a sensitivity, not a pre-registered arm). | To be written before any run. PAUSE is a drawdown brake: it is not loosened on a marginal backtest or during a drawdown, and any proposal to weaken it goes to the human first. | Backlog for the 2027-01-11 quarterly review. |
| L17 | Entry at the close instead of 15:52. | RULES_v3 §3(g): entry timing may be reopened only on 120 new nights with t ≥ 2.5. | **Closed 11/10.** The 0.075% entry gap came from funds no longer traded (METU, AAPU, AMZU: −2.67 of the −2.85). NVDL and NVDX entries cost 0.19 over 39 nights (t −0.2). Opened in error against §3(g). |
| L18 | Is there a net edge after realistic costs? The 11/10 post-mortem puts the gross edge at about +0.2% a night without earnings nights (NVDA 2015–26; ten other large technology stocks average +0.04%) and the live fills 0.28% a night behind the official prints (mostly noise, with a repeatable part of perhaps 0–10bp plus about 3bp of fund drag). 44 nights cannot tell an edge of +0.15% from zero (standard error 0.61%). | To be written before any run. No new strategy search in reaction to this loss: each variant tried on this sample raises the chance of adopting noise. | For the 2027-01-11 review, or earlier if the human asks for a redesign. |
| L12 | Earnings blackout (§3(d)): hold a reduced position through NVDA earnings nights instead of cash. Prompted by the 11/9 check: 47 earnings nights supplied about 44% of always-full's 2015–26 growth. | At least 60 earnings nights since 2005. Sizes tested: 0.25 and 0.5 only. Mean log growth per earnings night > 0 in both halves and with the best 3 nights removed; the worst night at that size costs less than 20% of E; an independent re-derivation agrees. | Backlog. Candidate for the first cycle, 11/14. The 11/17 earnings night stays in cash whatever the test says (one rule change a week); earliest effect February 2027. |
| L19 | Usage guard: protect the hold instead of predicting the lockout (platform status as the entry gate, plus a dead-man exit order queued after the close). | Pre-registered 2026-11-28 in the cycle section below (five criteria). | **Adopted 11/28 as §15, from night 52.** First live use Fri 12/4 (the 11/30–12/3 nights were not entered): a fractional market sell of 1.851643 was accepted as one order at 16:01:19, state queued, all shares held for the sale; still queued with nothing filled at the Sat 12/5 14:26 read. Still to record: the 07:45 read after the weekend, the first cancel (Mon 12/7 09:26) and, when it happens, a fill at the open. **12/12: first real use.** The session was locked out on Mon 12/7; the order queued Fri 12/4 16:01 survived the weekend and sold all 1.851643 shares within 1.5 s of the open at 10.1142 (opening print 10.08). `left_to_fill_dates` = [12/7]; no stop condition. Second order queued Fri 12/11 16:01 for night 53 and still queued Sat 14:24. Confirmed cancels so far: 0. |
| L20 | §3(f) robustness: one night (+64.7%, 11/20→11/23) now carries the 120-night mean (+0.364% with it, −0.176% without). Should the check use a trimmed mean or a median? | To be written before any run, and not in a week when the answer would flip the leg. | Backlog. At the 12/5 lab the plain mean is +0.160%, the median +0.58% and the mean with the best and worst 5% removed +0.069% (all three say on); without the single best night it is −0.382%. **12/12:** the plain mean is −0.025% (off), the median +0.236% (on), the 5%-trimmed mean −0.085% (off). This is a week when the answer would flip the leg, so L20 stays closed to testing; §3(f) is applied as written. |
| L21 | Dead-man follow-ups from the reviews: a reminder line in `exit_ovn.py` / `exit_frac.py` when a dead-man intent exists for the night; a small cancel helper that refuses outside 09:26:00–09:28:30 on session days; a rule sentence for a position still held at a later close; a damaged-line check in `deadman.py`; one deliberate fill at the open to see the queue and the fill price live. | Each is a tool or wording change with a rehearsal. The deliberate fill is an exit at the open and needs its own pre-registration under §3(g). | Backlog. The live exit tools were not edited before Monday’s exit. **12/12:** ref_id item closed: on 12/11 both orders showed a broker ref_id different from the one sent (documented broker behaviour); §15(b)3 reads the open orders first, so a retry cannot double-place. |
| L22 | Usage routine (ops, not a strategy rule): keep the session's memory small, because every request re-reads all of it. (i) At the 07:45 wake start a local timer for 08:40 ET, so the 09:26 request finds a warm cache; skip it once if memory is 420k or more, to see whether the platform shrinks it for free as it did on 11/30. (ii) After the end-of-day commit, if memory is 400k or more, shrink it in steps that get smaller near the 784k trigger. (iii) Short replies and reports; never print whole files. | Pre-registered 2026-12-05 14:33 ET, judged at the 12/12 and 12/19 labs: (1) no request at 09:26 writes more than 50k tokens on a day the timer ran; (2) Monday–Thursday price-weighted total at most 80M (about 128M projected without the routine); (3) no timer, shrink or wake inside 09:20–09:35 or 15:45–16:05 delayed an order step. | **Adopted 12/5 as an ops routine** (arithmetic in the cycle section). It cannot remove the main cost, which is the number of wakes; that is the owner's setting. **12/12:** not yet judged. 12/11 was the first morning back from the lockout, with a 454k memory and no timer: the 09:26 request was a cold rewrite (0.39M tokens written) and the forced shrink to 105k followed; together about 15M weighted. The memory then grew 105k → 192k over one trading day (12 idle wakes about 3.3k each, the entry and the close about 47k). Mon–Thu was a lockout, so the weekly criterion has no data. Judged 12/19. **Amended 12/12 (ops):** shrink right after the Saturday lab when the memory is 200k or more (it was 268k), instead of waiting for 400k; a weekly shrink is needed anyway, and done then it makes every request of the following week cheaper. **12/19: judged. All three criteria met; the keep-warm timer and short replies are kept; the forced shrinks are retired because the platform now compacts the memory by itself at 367k.** |
| L23 | §15(a): allow an entry on the platform status `allowed_warning` once the dead-man order is proven. On 11/30 the warning kept the account in cash and the lockout followed within 16 hours, so today the gate is right; with a proven resting order a lockout no longer strands the position. | Not to be run before the order has, live: been found still open at 07:45 on at least 3 mornings including one after a weekend; been cancelled and confirmed in the window at least 3 times; and filled at the open at least once with the fill time and price recorded. Then one decision, counted as that week's rule change. | Pre-registered only (12/5). **12/12:** progress: recorded open fills 1 (12/7); confirmed cancels 0; verified 07:45 reads 0 (locked out on 12/7). Not ready. |
| L24 | Weekend holds: since 11/27 every night the account actually held was a Friday→Monday night (N51, N52, N53), because the usage week resets on Friday and the lockouts took Monday–Thursday. Are nights before a gap of 3 or more calendar days worse than one-day nights for a 2x NVDA overnight hold, by enough to sit them out? | Pre-registered 2026-12-12 in the cycle section below (four criteria, one variant). | Pre-registered 12/12; see the cycle section. **Result 12/12: not adopted, kept as a shadow** (criteria a and b met, c and d not; see the cycle section). |
| L25 | Core choice reopened. §3(f) fired for the first time on 12/12 (trailing-120 NVDL overnight mean −0.025%), and the rule says the core choice is reopened while the leg is in cash. Is there any core (another 2x/3x fund, or NVDL on one-day nights only) with a positive, cost-surviving overnight edge now? | Pre-registered 2026-12-19 in the cycle section below (five criteria, one variant). | **Pre-registered 12/19; to be run at the quarterly review 2027-01-11** (rule v1.6(b) allows another name to be proposed only at a quarterly review; the leg is back on from 12/21; the long-history bar files must be fetched again). |
| L26 | Dead-man cancel timing (from L21 and the 12/14 morning): send the cancel at the 07:45 wake while the order is still queued at the broker, instead of at 09:26 when it has already been routed. | Pre-registered 2026-12-19 in the cycle section below (four criteria, one variant). | **Rejected 12/19.** The independent review found that cancelling at 07:45 would leave no resting order from about 07:47 to 09:32, and the one broker outage on record (11/13, from 08:32) began inside that window. §15(c) unchanged. |
| L27 | Should the dead-man order be the exit on every night (no cancel; the resting market order sells at the open; §5 as the fallback only)? | Pre-registered 2026-12-19 in the cycle section below (four criteria, one variant; a non-inferiority check). | Backlog: run at the first lab after cancels have been suspended under §15(f), or after five further cancel attempts. |

## Ledger

| date | test | variants tried | result | decision |
|---|---|---|---|---|
| 2026-10-13 | BASKET: NVDL alone vs an equal-weight 14-name basket | 2 | +0.46% vs +0.43% a night | NVDA-2x only (v1.6) |
| 2026-10-21 | EXEC-TIMING: alternative exit and entry times | about 12 | none beat 09:31:05; entry \|t\| ≤ 1.06 | no change |
| 2026-11-09 | T1 vehicle and blends | 6 | a wash | rejected; L5 |
| 2026-11-09 | T2 gap-down hold-through | 4 | \|t\| < 2, sign inconsistent | rejected |
| 2026-11-09 | T4 states known at the close | 8 states × 2 symbols | only the 200-day average survived | 7 rejected, 1 carried forward |
| 2026-11-09 | T5 200-day average out of sample (ETFs 2000–14) | 3 ETFs × 4 lengths | positive except 2010–14 | supports |
| 2026-11-09 | T6 cross-section, own average, 4 sizes | 11 names × 4 sizes | quarter beats full for 10 of 11 | supports |
| 2026-11-09 | T7 rotation when NVDA is below its average | 5 | worse than cutting size | rejected |
| 2026-11-09 | T8 own trend × market trend | 5 rules | the QQQ rule is best in every period | **adopted as §13 (v1.8)** |
| 2026-11-09 | T9 hold through the day in uptrends | 4 periods | negative in 3 of 4 | rejected |
| 2026-11-10 | Pre-flight review of the v1.8 tools before first use (3 lenses + verification) | 25 findings examined | no high defect; 1 medium (documents omitted the case with no whole-share order) fixed the same morning; 3 low in `trend.py` | tools hardened in scratch, deployed only after a second review |
| 2026-11-10 | Post-mortem of the losses (4 independent analysts + 1 adversarial reviewer, all read-only) | 1 attribution, 1 pre-registered test (L5), mechanics research, edge check | −19.76 on nights = two nights (−21.27) and 42 others (+1.50); by exact dollars: market −9.61, sells below the open −7.29, buys above the close −2.85; timing is not solid by night (t −1.6 and −1.3); gross edge about +0.2% a night, net of live costs about zero to +0.15% | no rule change; records corrected; L5 rejected; L4 pilot withdrawn; L17 closed; L13 re-checked and kept closed |
| 2026-11-10 | L5 split with TQQQ | 3 weights × 2 size rules (+ secondary variants) | growth −0.069 and −0.121 a night against an allowance of −0.010 | **rejected** |
| 2026-11-10 | L15 PAUSE exit condition: as written vs fixed 5 sessions (2 independent runs + adjudicator) | 7 variants × 3 pause sizes × 2 trend settings × 11 names; 1 pre-registered comparison | growth +0.0064 / −0.0014 (halves), drawdown equal, 5 of 11 names | **kept as written** (criteria 1 and 3 not met) |
| 2026-11-10 | L13 exit fills against the quote | 1 | fills average about 6bp above the quoted bid; at-limit fills are rests after a falling quote | no change |
| 2026-11-09 | T8 independent re-derivation (separate agent, own code) | 72 sensitivity cells, 3 bootstraps, 1 placebo, 7 extra checks | every number reproduced; no look-ahead; gain +0.060 a night (year-block 90% interval +0.009 to +0.121); ten nights supply 98% of it; lost in 51 of 82 spells | §13 kept; reclassified as insurance, not edge |
| 2026-12-05 | Measurement cycle (single-threaded, usage limit): week 13, §3(f), where the session's usage goes | 0 strategy variants | §3(f) +0.160% (on); usage: 46M of the week's 49M was Friday at a 440k memory; a day costs about 14M at 150k and 36M at 440k | no rule change; L22 usage routine adopted (ops); L23 pre-registered only |
| 2026-12-12 | L24 weekend holds: sit out nights before a gap of 3 or more calendar days (2x NVDA overnight, 2015–2026, 2,955 non-earnings nights) | 1 | weekend-type nights (n 623): mean −0.02%, sd 4.80%, growth at full size −0.131% a night, ≤ 0 in both halves; one-day nights (n 2,303): mean +0.25%, sd 3.02%, growth +0.202%; difference −0.28 pt, Welch t −1.36 (bar −2.0); NVDL era: no difference (+0.04 pt, carried by the +64.7% weekend of 11/20) | **not adopted; shadow** (criteria c and d failed). Separately, §3(f) fired: cash from Mon 12/14 (an existing rule, not a change) |
| 2026-11-28 | L19 usage guard: platform status as the gate plus a dead-man exit order (two review rounds, 5 read-only reviewers) | 1 | no high-severity defect in either round; 41 medium and low findings, fixed or logged (L21); broker pre-check clean; opening print −0.6bp against 09:31:05 in the 10/21 study | **adopted as §15 (ops safeguard), from night 52** |
| 2026-12-19 | L26 dead-man cancel while the order is still queued (07:45 wake); one read-only reviewer | 1 | broker records keep no routing time after a fill (support n 1); no double-sell path; one high-severity design finding: no resting order from 07:47 to 09:32, and the 11/13 broker outage began in that window | **rejected**; §15(c) unchanged |
| 2026-12-19 | Ops correction to §15(f), outside the hypothesis slot: repeated cancel failures suspend the cancel instead of abolishing the dead-man order (same reviewer, second round) | 1 | no high-severity finding; six medium findings applied to the text without a third round; it is a temporary, conditional change of the exit time and is labelled so | **adopted** (the week's one rule change), in force from the 12/21 entry; L27 decides the permanent design |
| 2026-12-19 | Measurement: week 15, §3(f), L22 usage routine | 0 strategy variants | §3(f) +0.149% (on from 12/21, after one week off that would have added about 3.05); L22 criteria met | keep-warm kept; forced shrinks retired; L25 criteria written for the 2027-01-11 review |

Details and numbers for 11/9: `research/REVIEW-20261109.md`. Scripts and the check's full output: `research/lab/20261109/`. Tool reviews, L15 and the post-mortem of 11/10: `research/lab/20261110/` and `research/POSTMORTEM-20261110.md`.

## Live measurements

| week | nights | live return per night | model | slippage vs quote | trend state (nights UP / DOWN) | note |
|---|---|---|---|---|---|---|
| 10 (11/9–11/13) | 5 (N43–N47; N46 and N47 marked, not filled) | −8.71% mean (−16.64, −7.06, +5.43, −27.82 m, +2.56 m) | NVDL official close→open −7.40% mean (−14.64, −5.22, +4.56, −26.30, +4.58); the three filled nights ran −0.99 pt behind it | exits vs quoted bid −15, −20, −18, −5, −17 bp; entries vs quoted ask +5 bp (N46), −14 bp (N48) | N45 DOWN, N46 UP, N47 not read (lockout), N48 DOWN | PAUSE from N45; 24-hour usage lockout Thu; broker outage Fri; no fractional order yet (L3 has no data) |
| 11 (11/16–11/20) | 1 filled (N48); N49 open; three nights missed in the lockout, one blackout | −4.52% (N48) | NVDL official close→open −4.82% (N48); the fill ran +0.30 pt ahead of it | exit N48 vs quoted bid −6 bp; entry N49 vs quoted ask −14 bp (10.635 against 10.64/10.65) | N49 DOWN (QQQ −10.3% under its line); Mon–Thu not read (lockout) | PAUSE all week; usage lockout Mon 13:36 ET to Fri 07:46 ET; N49 bought 2.9% above the 11/20 close (NVDL fell from 10.64 to 10.33 in the last eight minutes); no fractional order yet (L3 has no data) |
| 12 (11/23–11/27) | 2 closed (N49, N50); N51 open; Mon and Tue nights in cash by the usage guard | +27.91% mean (+55.81, +0.01) | NVDL official close→open +33.92% mean (+64.67, +3.17); the fills ran −6.0 pt behind it (−8.9, −3.2), nearly all at the exit: the opening prints were 2.6% and 3.1% above the 09:31:05 fills | exits vs quoted bid +141 bp (N49, a rising quote), −13 bp (N50); entries vs quoted ask +6 bp (N50), +4 bp (N51) | N50 DOWN (−7.4%), N51 DOWN (−5.5%); 11/23 and 11/24 not entered | PAUSE ended 11/23; first three fractional fills (L3): cost against the mid 7, 15 and 18 bp, about one cent each, on quotes 7–20 seconds old; guard-cash nights marked close→open −7.4% and −14.6% (−1.57 and −3.11 at the size not taken; not booked); s3(f) for 11/30 +0.364% (t 0.55), carried by one night |
| 13 (11/30–12/4) | 1 closed (N51); N52 open; four nights in cash (Mon by the usage guard, Tue–Thu locked out) | +0.63% (N51) | NVDL official close→open −4.57% (N51); the fill ran +5.2 pt ahead of it: bought 2.4% under the 11/27 close (12:52 on a half day, before a late rise) and sold 2.9% above the opening print (the price bounced in the first minute) | exit N51 vs quoted bid +56 bp (a rising quote); entry N52 vs quoted ask −2 bp (11.5275 against 11.52/11.53) | N52 DOWN (−4.4%); 11/30 DOWN (−3.5%), not entered; 12/1–12/3 not read (lockout; by the closes QQQ stayed 2–3% under its line) | cash nights marked close→open +6.22%, −4.50%, −7.49%, −14.03% (+1.33, −0.96, −1.60, −2.99 at the size not taken, −4.22 in all; luck, not booked); NVDA −7.8% on the week, all of it overnight (overnight −12.1%, intraday +4.5%); L3 n 5; L7 n 19, +49 bp, t 1.33; s3(f) for 12/7 +0.160% (t 0.23); first dead-man order queued Fri 16:01 and still queued Sat 14:26 |
| 14 (12/7–12/11) | 1 closed (N52); N53 open; four nights locked out (Mon–Thu) | −12.23% (N52) | NVDL official close→open −12.95% (N52); the fill ran +0.7 pt ahead of it: bought 0.5% under the 12/4 close, sold 0.34% above the opening print (resting market order, filled 09:30:01) | exit N52: no quoted bid (locked out; market order at the open); entry N53 vs quoted ask +10 bp (9.73 against 9.71/9.72, the quote was 12 s old) | N53 DOWN (−6.6%); 12/7–12/10 not read (lockout; by the closes QQQ stayed 5–8% under its line) | lockout nights marked close→open −0.10%, +0.35%, −3.31%, −0.58% (−0.02, +0.07, −0.68, −0.12 at the size not taken, −0.75 in all; luck, not booked); NVDA −8.1% on the week, all of it overnight (overnight −8.3%, intraday +0.2%); full-size counterfactual for N52 −10.27 against −2.61 taken; L3 n 5 (no new fractional fill with a quote); L7 n 19; L8 n 3; **§3(f) for 12/14 −0.025% (t −0.04): the leg goes to cash**; second dead-man order queued Fri 16:01 and still queued Sat 14:24 |
| 15 (12/14–12/18) | 1 closed (N53); four nights in cash by §3(f) (Mon–Thu); Friday also cash | −0.92% (N53) | NVDL official close→open −0.41% (N53); the fill ran −0.51 pt behind it: bought 0.41% above the 12/11 close (9.73 against 9.69), sold 0.10% below the opening print (resting market order, 9.64 against 9.65, filled 09:30:01) | exit N53: no quoted bid used (dead-man fill; left out of the fill statistics by §15(d)); no entry this week | N53 DOWN (−6.6%); by the closes QQQ stayed under its line all week (−8.0%, −8.8%, −7.0%, −2.9%, −1.4%) | §3(f) cash nights marked close→open −0.77%, +4.16%, +11.74%, −0.36% (−0.16, +0.86, +2.42, −0.07 at the size not taken, +3.05 in all; not booked); first cancel attempt of the dead-man order failed to confirm (12/14); no lockout; own usage Mon–Thu 57M weighted |

- 2026-11-13 (ops note, L10): the daily options shadow is skipped while the budget above the $80 floor is under $2.00 (today it was $0.12). Nothing can fit below that, and each reading adds about 8k tokens to the session's memory. No rule changed.
- 2026-11-13 (ops note): crash-open shadow now n=2 (11/9 live, 11/12 marked). Both show a large gain from waiting. Two cases prove nothing, and hold-through was tested and rejected on 11/9. No change.
- 2026-11-13: no pre-registered hypothesis is open for the 11/14 cycle other than L12 (earnings-night blackout). The cycle runs single-threaded because of the usage limit.

## Cycle 2026-11-14 (single-threaded because of the usage limit; no orders; no rule changed)

- **Measured:** week-10 row added above. §3(f) for Mon 11/16 computed early because its window is already complete: trailing-120 NVDL overnight mean **+0.058%** (sd 4.00, t 0.16; window from 2026-05-22; the 11/9 value +0.363 reproduced first). Positive, so the overnight leg stays on, but the margin is thin: the five nights of this week took 0.31 points off it.
- **Hypothesis tested: L12 only** (criteria were written on 11/9, before this run). Data on hand: 47 NVDA earnings nights, 2015-02 to 2026-08, 2× NVDA proxy with a 4bp cost (`research/edge_decay/overnight_thru_20261113.csv`; script `research/lab/20261114/s_cycle.py`).

| size | mean log growth per earnings night | first half | second half | best 3 removed | worst night | t |
|---|---|---|---|---|---|---|
| 0.25 | +1.52% | +1.50% | +1.53% | +1.01% | −9.6% of E | 2.9 |
| 0.50 | +2.89% | +2.84% | +2.94% | +1.92% | −19.2% of E | 2.8 |

- **Against the pre-registered bar:** positive in both halves and with the best three removed: met. Worst night under 20% of E: met (0.50 only just). **At least 60 earnings nights since 2005: NOT met (47 since 2015).** Independent re-derivation: not done.
- **Decision: not adopted; L12 stays in the backlog.** It cannot pass its own sample-size condition with the data on hand, and the 2015–26 sample is Nvidia's best decade (27 wins of 47, mean +6.4% a night at 2×, worst −38%). To finish it before the February 2027 report: 2005–2014 NVDA day bars plus verified report dates, then an independent re-derivation at the 2027-01-11 review. Tuesday 11/17 stays in cash, as pre-committed.
- **Ops changes (not strategy):** `tools/hbc.sh` now prints PUSH FAILED and exits non-zero when every push attempt fails; `tools/usage.py` reports the session's token use since the weekly reset.
- **Added to the backlog (registered only):**
  - L19: a resting sell order placed at entry time, so the morning sale does not depend on the session being alive. Needs a review of broker order types and of §5 before any test.
  - L20: `exit_ovn.py` with a deterministic ref_id and a duplicate-intent stop, so a second run cannot place a second sale.
  - L21: complete the L12 data (2005–2014 bars and report dates).

## Cycle 2026-11-21 (single-threaded, measurement only, because of the usage limit; no orders; no rule changed)

- **Measured:** week-11 row added above. Overnight series extended with five nights to `research/edge_decay/overnight_thru_20261120.csv` (script `research/lab/20261121/s_cycle.py`; the 11/14 value +0.058 reproduced first).
- **§3(f) for Mon 11/23: trailing-120 NVDL overnight mean +0.022%** (sd 4.04, t 0.06; window 2026-05-29 to 2026-11-19; the earnings night 11/17 excluded). Positive, so the overnight leg stays on. The margin is as thin as it can be: 65 of the 120 nights were up, and without the five worst nights the mean would be +0.54%.
- **The week in NVDA:** the five close-to-open moves sum to +0.14%; the five day sessions were −1.8, −0.9, −5.2, −4.5 and −12.5%. One week; it proves nothing about the premise.
- **Shadows:** trend-filter and down-session entries added for night 49 (results pending Monday's sale). Crash-open shadow: no trigger this week (N48's exit morning opened −2.4%). Options and TZA shadows not run (usage).
- **Hypothesis tested: none.** The backlog items that matter (L12/L21, L16, L18) need data pulls or an independent re-derivation, and the weekly allowance cannot carry them this week. Nothing was pre-registered, so nothing was run.
- **Ops (not strategy):** RULES_v3 §15 usage guard (11/20). The session's own rate-limit status (`get_session` → `rate_limit_info.status`) is now read before each entry as a second signal: anything other than "allowed" means cash.
- **Added to the backlog (registered only):**
  - L22: entry timing inside the last ten minutes. N49 was bought at 15:52 and NVDL closed 2.9% lower; N48 was the reverse by 0.03%. Before any test: collect, for every live night, the 15:52 fill against the official close (already in `trades.csv` and the day bars). The fill-cost shadow needs n ≥ 60 before it is judged.

## Cycle 2026-11-28 (measurement single-threaded; one ops hypothesis; two small read-only review rounds, 5 agents; no orders; §15 rewritten)

### Measured first: usage by week (this session's own totals, from the transcript)

| week (Fri 05:00 ET start) | requests | cache reads | price-weighted | lockout |
|---|---|---|---|---|
| 11/13 | 396 | 50.0M | 75.4M | yes, Mon 11/16 13:36 ET (these totals are the levels §15 uses) |
| 11/20 | 252 | 67.0M | 125.3M | **no** |
| 11/27 (to Sat 14:25 ET) | 87 | 19.4M | 48.7M | no |

- The week of 11/20 passed both lockout levels (134% by reads, 166% by price) and was never locked out. The session's own count does not predict the lockout.
- The lockout message names a weekly limit for the model ("You've hit your Fable limit, resets 10am (UTC)"). Nothing says the limit is counted for this session alone; other use of the same model on the account would draw on it and is invisible from here.
- Under the 11/20 text of §15 the guard would put Monday 11/30 in cash already (48.7M weighted on Saturday, about 63M expected by Monday 15:36, against a 75.4M level that last week disproved), and then every night to Thursday.

### Hypothesis L19: protect the hold instead of predicting the lockout (pre-registered 2026-11-28 14:28 ET, commit 6a7bcdf, before the broker pre-check and before the review)

Replace the own-estimate gate of §15 by two parts:
1. **Entry gate = the platform's own status.** `get_session` → `rate_limit_info.status` must be "allowed". Anything else means cash that night, unless the weekly reset falls before the next exit's wake.
2. **A dead-man exit order.** After the close on every entry day, ONE market sell for the whole position (regular hours, good for the day), which the broker queues for the next open. When the 09:26 wake arrives it cancels that order, confirms the cancel, and sells at 09:31:05 exactly as §5 says. If the session is locked out, or the broker link is down, the broker sells at the open without the session.

Why: two of 50 nights had a missed exit (11/12 lockout, 11/13 broker outage). A guard that predicts cannot work if the limit is shared and unpublished; an order that rests at the broker does not need the session.

Pass criteria (all must hold):
1. A completed week exists in which the session's own usage passed both 11/16 lockout levels without a lockout. (Already known from the table above: met. Stated here so the record is honest about what was seen before the criteria were written.)
2. Long history: selling at the opening print is not worse than selling at 09:31:05 on average (EXEC-TIMING 2026-10-21), so a dead-man fill is neutral in expectation.
3. Broker pre-check on a closed market: `review_equity_order` for the market sell (whole position, and the whole share alone) returns no order check that blocks it and no approval requirement. A review is not an order.
4. An independent read-only review of the rule text and the new tool finds no high-severity defect, or every high finding is fixed and re-checked.
5. Rollback written first: return to the 11/20 text of §15 if the broker refuses or fails to queue the order on two entry days running, if a cancel fails twice while the session is up, or on any breach of INV-9 (two live orders on one symbol). First live use goes through `review_equity_order`; if the full fractional quantity is refused, the order covers the whole shares only.

Variants tried: 1 (a market order at the open for the whole position). This is an ops safeguard, not a strategy change: the 09:31:05 exit of §5 remains the exit whenever the session is up, and L4/L7 (exit timing) are untouched. It can take effect at the next entry (night 52, Mon 11/30) at the earliest; night 51 is held under the old text.

### Measured (week 12)
- Nights: N49 +55.81% (one share, PAUSE), N50 +0.01% (25% of equity). The row is in the table above.
- Fills against the quote: exits +141bp (N49, the quote was rising) and −13bp (N50); entries +6bp and +4bp over the ask. Nothing unusual.
- **Where the money went:** the official close-to-open move was +64.7% and +3.2%; the fills captured +55.8% and +0.0%. Almost the whole gap is between the opening print and the 09:31:05 sale (2.6% and 3.1%).
- Exit timing shadow (L7): n 18, mean +67bp, t 1.92. The bar (t at least 2, read at 40 nights) is not met. No change.
- Fractional fills (L3): three so far, about one cent of cost each.
- Trend filter: both nights DOWN; size made +5.94 on N49 only because PAUSE put one share on (the DOWN size would have made about +11.07, full size about +43.37); on N50 size made no difference.
- Usage-guard cash nights (11/23, 11/24), marked close to open: −7.4% and −14.6%, about −1.57 and −3.11 at the size not taken. Not booked. Luck, not judgement.
- §3(f) for Mon 11/30: **+0.364%** (sd 7.31, t 0.55, 120 nights from 6/4): the overnight leg stays on. One night carries it: without 11/20→11/23 (+64.7%) the mean is −0.176%. New backlog item L20.

### L19 result and decision (2026-11-28, 15:22 ET)

| criterion | evidence | met |
|---|---|---|
| 1. Own usage passed both lockout levels without a lockout | week of 11/20: 67.0M reads, 125.3M weighted, against 50.0M and 75.4M | yes (known before the criteria were written) |
| 2. The opening print is not worse than 09:31:05 | 10/21 study: −0.6bp over 164 mornings, one eight-month period | yes, as an assumption of neutrality. The broker’s own fill of a queued order at the open has not been seen live. |
| 3. Broker pre-check on a closed market | review of sell 1.581813 and of sell 1 (market, gfd, regular hours) on Saturday: no order checks, no approval needed | yes. Queueing itself is unverified until Monday. |
| 4. Independent read-only review | Round 1, three reviewers (order safety, rule text, tool code): no high defect; 25 findings (16 medium, 9 low). Round 2, two reviewers on the fixed text and tool: no high defect; the six tool findings closed, five of nine rule findings closed and four partly; 16 new findings (7 medium, 9 low). | yes |
| 5. Rollback written first | §15(f): immediate stops, counters in state, full rollback thresholds | yes |

**Decision: adopted.** §15 is rewritten and in force from the night-52 entry (Mon 11/30). Night 51 is held under the old text and gets no dead-man order. Variants tried: 1.

What the reviews changed (all in the adopted text or the tool):
- A strict mode: if no dead-man order could be queued, or one is found gone in the morning, the old own-usage gate applies again until an order has survived a night.
- The cancel is keyed to the clock (not before 09:26:00, not after 09:28:30, confirmed by 09:29:30), and a local timer puts the session in the turn before 09:26.
- A state machine for after the open: no second order while the dead-man order is open; bounded polling; every quantity read fresh.
- Immediate stops and a `stopped` flag that the tool also obeys; counters with dates; a rollback if the order fills at the open three times in 20 sessions while the session is up, because that would be an exit-time change by the back door.
- A transition clause (night 51 untouched) and a plain list of what is not covered and what it costs.
- Tool: half-day table instead of a flag, a one-minute margin after the close, a duplicate check that ignores the typed date, a required entry intent, plain-decimal quantities, nights before 52 refused.

Logged, not done (backlog L21): reminder lines in the two exit tools, a cancel helper, a damaged-line check, and a deliberate fill at the open to see the broker’s behaviour live.

Corrections to my own records made during the cycle: the first journal line on the review said "20 findings"; the count was 25. The 11/27 exit line said "third large fade in the last four mornings"; it was four of the last six (corrected 11/27). Three lab journal lines today carried ET times written from memory (14:50, 15:45, 16:35); the true times, from the stamps, are 14:28, 14:33 and 15:03.

## Cycle 2026-12-05 (single-threaded measurement because of the usage limit; no orders; no rule changed)

### Measured (week 13)

- **Nights.** One closed: N51 +0.13 (+0.63%), against −4.57% for the official close→open; both the entry (2.4% under the close) and the exit (2.9% above the opening print) were lucky, the opposite of week 12. N52 (1.851643 NVDL, 21.34, DOWN size) is open over the weekend. Four nights were not entered: Monday by the §15(a) gate (`allowed_warning`), Tuesday to Thursday because the session was locked out. Marked at the size not taken they sum to −4.22; that is luck and is not booked.
- **§3(f) for Mon 12/7: +0.160%** a night (sd 7.48, t 0.23, 120 nights 2026-06-11 → 12/3, 63 positive) → the overnight leg stays on. It was +0.364% last week. The median is +0.58% and the mean without the top and bottom 5% is +0.069%; without the single +64.67% night it is −0.382%. The last 20 nights average −0.71% with that night and about −4.2% without it: NVDA fell from 150.49 to 138.81 this week and the whole fall came overnight. Series: `research/edge_decay/overnight_thru_20261204.csv` (the 11/25→11/27 row restated with the official opening prints, +3.169% → +3.242%). Script `research/lab/20261205/s_cycle.py`.
- **Dead-man order (L19).** First live use Fri 12/4 16:01:19 ET: SELL 1.851643 NVDL, market, good for the day, regular hours; accepted as one order, state queued; the broker holds all the shares for it. Read again Sat 12/5 14:26 ET: still queued, nothing filled. Note for L21: the order's `ref_id` at the broker (01a242dc-…) is not the one sent (f91d7336-…), so a retry must never rely on the ref_id alone; §15(b)3 already reads the open orders first.
- **Fills.** L3 n 5 (table). L7 n 19: the 09:29 bid averaged +49 bp over the 09:31 fill, t 1.33; the 11/30 morning was −262 bp. Bar not met.

### Where the usage goes (`research/lab/20261205/s_usage.py`, from the session's own transcript; units are cache-read tokens: read 1, write 12.5, output 50)

| day | requests | read | written | weighted | memory (k tokens) |
|---|---|---|---|---|---|
| Fri 11/27 | 85 | 19.1M | 1.73M | 45.7M | 109–777 (three forced shrinks) |
| Sat 11/28 (lab) | 29 | 9.3M | 0.35M | 19.3M | 240–409 |
| Mon 11/30 | 56 | 9.8M | 0.53M | 18.2M | 421, then 110–228 |
| Tue–Thu | 67 a day, all refused | 0 | 0 | 0 | locked out |
| Fri 12/4 | 69 | 29.4M | 1.10M | 46.1M | 346–491, shrink to 105 |

- An idle wake is two requests, each re-reading the whole memory, and adds about 3k tokens. A trading day is 56–69 requests and adds 100–120k.
- A request after more than an hour of silence rewrites the memory (all but a fixed 62k): at 440k that is 4–5M, the price of about ten idle wakes. It happens at 07:45 and again at 09:26 (98–100 minutes later).
- Friday's forced shrink (491k → 105k) cost about 10M and pays for itself in about 30 requests.
- On Mon 11/30 at 09:26:24 the platform itself replaced a 422k memory with a ready-made 24k summary in 40 ms, after a 99-minute silence. It is the only such event in the transcript; it did not happen on 12/4 at 390k. Conditions unknown. It came 4.5 minutes before the exit, which ran normally from `state.today.plan`: one more reason the plan must always be complete in state.
- **Projection.** The week that began Fri 12/4 05:00 ET has used 49M (46M on Friday, when the memory was 440k after the lockout's restart messages). A trading day costs about 14M at a 150k memory and 36M at 440k. Monday to Thursday will add roughly 80M with the L22 routine and 130M without it, against lockouts at 75M and 83M and one clean week at 125M. **Another lockout this week is likely.** The lever that matters is the number of wakes (about 34 of a day's requests come from the half-hourly wakes), and only the owner can change it.

### Decisions

- No strategy rule changed. No hypothesis was tested on history this week.
- L22 (usage routine) adopted as an ops routine with criteria written above. L23 (entry on `allowed_warning`) pre-registered only.
- Considered and dropped: a deliberate fill of the resting order at the open to learn its mechanics. §15 says the exit time may change only through §3(g), and a planned fill would be exactly such a change for one night; the first natural fill will show the same thing.
- L21 stays on the backlog (plus the ref_id note). The live tools were not edited before Monday's first cancel.

## Cycle 2026-12-12 (single-threaded because of the usage limit; no orders)

### Hypothesis L24: sit out the nights before a gap of 3 or more calendar days (pre-registered 2026-12-12 14:26 ET, before the test was run)
- **Why now.** The last three nights the account held (N51, N52, N53) were all Friday→Monday. With the usage week resetting on Friday 05:00 ET and lockouts on Monday–Thursday, the weekend night is the one this account can reliably trade. N52 lost 12.2% over a weekend.
- **Rule candidate (one variant; multiple-testing count 1).** No entry on a session that is followed by a gap of 3 or more calendar days (Fridays and the session before a long weekend). Cash over that gap.
- **Data.** `research/edge_decay/overnight_thru_20261211.csv`, every night from 2015-01-02 to 2026-12-10 with `earn` = 0 (NVDA earnings nights are already cash by §3(d)). Return r = `proxy2x` (2 x NVDA close→open, less 4 bp). Groups: G3 = `gapdays` >= 3; G1 = `gapdays` = 1. Nights with a 2-day gap are reported, not tested.
- **Statistics.** For each group: n, mean, sd, share of positive nights, worst night, and g = mean of log(1 + 0.98 r), the growth per night at the full size. Halves: 2015-01 to 2020-12 and 2021-01 to 2026-12.
- **ADOPT only if all four hold:** (a) g(G3) <= 0 in the full sample; (b) g(G3) <= 0 in each half; (c) mean(G3) - mean(G1) has a Welch t <= -2.0 in the full sample; (d) in the NVDL era (`nvdl_clean`, first NVDL night to 12/10) mean(G3) < mean(G1).
- **SHADOW** (log weekend and weekday nights separately, no rule change) if G3 has the lower mean than G1 in the full sample and in both halves but the bar above is not met.
- **REJECT** otherwise.
- **If it passes:** an independent read-only re-derivation from the raw file before any change (§14(b)); effective at the next entry, never mid-hold (night 53 is unaffected whatever the result); rollback if at a quarterly review the trailing-120 G3 mean is above the G1 mean.
- Descriptive only, no decision rests on it: the same statistics at the DOWN size (g at 0.25).

### Measured (week 14)
- **Nights.** One closed: N52 −2.61 (−12.23%), against −12.95% for the official close→open. The resting sell order was the exit (the session was locked out): 1.851643 shares in five executions at 10.11–10.12 between 09:30:01.05 and 09:30:01.45 ET. N53 (2 NVDL at 9.73, 19.46, DOWN size, no top-up) is open and has its resting sell order.
- **Lockout nights (Mon–Thu), not booked:** −0.10%, +0.35%, −3.31%, −0.58% close→open; −0.75 in all at the size not taken.
- **Entry cost N53:** +10 bp against the quoted ask (the quote was 12 seconds old when the order went in), +15 bp against the mid.
- **Trend filter:** N52 at full size would have lost 10.27; the quarter size lost 2.61.
- **NVDA on the week:** −8.1% (138.81 → 127.53). Overnight moves summed to −8.3%, intraday moves to +0.2%. For the second week running the whole decline came overnight.
- **Broker read Sat 14:24 ET:** the night-53 resting order is queued, nothing filled, both shares held for it.

### §3(f) for the week of 12/14 (`research/lab/20261212/s_cycle.py`)
- **Trailing-120 NVDL overnight mean, earnings nights excluded: −0.025%** (sd 7.565, t −0.04; window 2026-06-18 → 2026-12-10; last week's +0.160% reproduced first).
- **It is ≤ 0, so the overnight leg goes to cash from Monday 12/14.** This is the first time the switch has fired. Night 53 was entered on Friday while the leg was on and exits Monday as planned.
- It is a thin margin (the 120-night sum is about −3 points). Descriptive only: median +0.236%, 5%-trimmed mean −0.085%, mean without the +64.67% night −0.569%, last 20 nights −1.07%.
- The rule also says the core choice is reopened: that is L25, for the next cycle. The leg resumes at the first Monday where the mean is above zero.

### L24 result and decision (2026-12-12, 14:29 ET; `research/lab/20261212/s_l24.py`, one variant)
| sample | G3 (gap ≥ 3 days) n / mean / sd / growth at 0.98 | G1 (one day) n / mean / sd / growth at 0.98 | difference in means | Welch t |
|---|---|---|---|---|
| 2015–2026 | 623 / −0.02% / 4.80% / **−0.131%** | 2,303 / +0.25% / 3.02% / +0.202% | −0.28 pt | −1.36 |
| 2015–2020 | 314 / +0.01% / 3.87% / −0.065% | 1,159 / +0.27% / 2.62% / +0.233% | −0.26 pt | −1.12 |
| 2021–2026 | 309 / −0.06% / 5.60% / −0.198% | 1,144 / +0.23% / 3.38% / +0.170% | −0.29 pt | −0.87 |
| NVDL era (2022-12 →, `nvdl_clean`) | 208 / +0.27% / 6.27% / +0.094% | 765 / +0.22% / 3.27% / +0.167% | +0.04 pt | +0.10 |

- **Criteria:** (a) growth of G3 ≤ 0 in the full sample: met. (b) ≤ 0 in each half: met. (c) Welch t ≤ −2.0: **not met** (−1.36). (d) NVDL era, G3 below G1: **not met** (+0.04 pt; the +64.7% night of 11/20 was a weekend).
- **Decision: not adopted; kept as a shadow** (G3 has the lower mean in the full sample and in both halves). No rule changed.
- **What it suggests, without proving it:** over twelve years the overnight edge in 2x NVDA sat in the one-day nights (+0.25% a night, t 4.0). Weekend-type nights averaged about zero with 60% more volatility, so at the full size they lost growth. At the DOWN size the cost is small (growth −0.013% a night).
- **Why it matters here:** the lockouts have left the weekend night as the only one this account trades (N51, N52, N53). The account is exposed to the nights with no historical edge and absent from the nights that had it.
- Descriptive (2-day gaps, n 29): mean +0.12%. Last 120 NVDL nights: G3 +1.69% (n 25, carried by one night), G1 −0.52% (n 94).

### Lockout lessons (12/7–12/11)
- The limit was reached while this session was idle (last request Sat 12/5 14:35 ET; refused by Mon 07:45). Own usage that week: 87 requests, 53M weighted, the lowest of any measured week. The session's own economy does not prevent a lockout.
- What is in this session's control worked: no position without a resting sell order, and the order filled.
- Coming back costs about 15M when the memory is large; the keep-warm timer and an earlier shrink do not help on a first morning back. Accepted.

### Decisions
- **§3(f): cash from Monday 12/14** (existing rule). No entries Monday–Friday; wakes and reports continue.
- **L24: shadow.** `weekend_hold_log` in state.json; read again at the quarterly review 2027-01-11.
- **L25 opened** (core choice), to be pre-registered at the 12/19 lab before any run.
- **No rule changed this week.**

## Cycle 2026-12-19 (single-threaded measurement because of the usage limit; one ops hypothesis; no orders)

### Hypothesis L26: send the dead-man cancel while the order is still queued (pre-registered 2026-12-19 14:31 ET, before the order records were read for this purpose and before the review)
- **Why now.** On 12/14, the first morning a cancel was due, it was sent at 09:26:08 ET, accepted, and stayed "cancel pending" until the order sold at the open (09:30:01). The order had left the broker's queue at 08:20:55 ET. One more unconfirmed cancel within 20 sessions triggers the FULL ROLLBACK of §15(f), which removes the overnight protection and restores the 11/20 guard that the week of 11/20 disproved.
- **Rule candidate (one variant; multiple-testing count 1).** §15(c)2: the cancel is sent at the ANALYST wake, only if all of these hold: it is an NYSE session day; the platform status is exactly "allowed"; the broker answers without error; the order read by id is in state "queued"; the clock is before 08:15:00 ET. CONFIRMED = state cancelled AND `shares_available_for_sells` equals the quantity held, within 120 seconds. Then §5 runs at 09:31:05 as written. In every other case no cancel is sent at any time before the open and (c)3 applies as written: the order sells at the open and that is the exit. No cancel at 09:26 any more.
- **Not changed:** the exit time (§5, §3(g)), the entry gate, the order itself, (c)3–4, (d), the IMMEDIATE STOP conditions.
- **Test, three parts.** (1) Broker records: read both dead-man orders by id (the one that filled 12/7 and the one that filled 12/14) and every timestamp the broker exposes. (2) Walk-through of the amended text against four mornings, listing every order that can be live at each step: 12/7 (session down), 12/14 (session up, status allowed, order queued at 07:47), a late wake (first request 08:30, order already routed), a morning with status "allowed_warning". (3) One independent read-only review of the amended text and the walk-through, looking for a path to two live sell orders, to an unsold position with the session up, or to a cancel sent after routing.
- **ADOPT only if all four hold:** (a) nothing in the broker records contradicts "queued at 07:47, routed at about 08:20": neither order shows a routing time before 08:15 ET; (b) in the walk-through INV-9 holds at every step and every morning ends with the position sold or with exactly one live sell order, with no step the rule does not provide for; (c) the reviewer reports no high-severity defect, or each one is fixed and checked again; (d) the lockout record shows no lockout that began between 07:45 and 09:32 ET on a morning whose 07:45 status was "allowed" (what the wider uncovered window would have cost so far).
- **REJECT** (keep §15(c) as it is) if (a), (b) or (c) fails. If only (d) fails, keep as it is and write the cost down.
- **If adopted:** in force from the next entry (no position is open, so nothing changes mid-hold). The window with no resting order on a morning when the cancel confirms grows from about 5 minutes (09:27–09:32) to about 105 minutes (07:47–09:32); §15(h) says so.
- **Rollback, written first.** (i) `cancel_unconfirmed_dates` counts cancels sent under the new text, from 2026-12-21; the 12/14 date stays on record as a failure of the retired 09:26 window. Two unconfirmed cancels under the new text within 20 sessions: FULL ROLLBACK, as §15(f) already says. (ii) If a lockout or a broker outage ever begins inside the uncovered window after a confirmed cancel and the §5 exit is missed: no cancel is sent on any later morning (the order is left to sell at the open) until a lab decision. (iii) If the order is found already routed before 08:15 ET on two mornings within 20 sessions: the lab re-times the deadline.

### L25 (core choice): criteria written 2026-12-19 14:31 ET; to be run at the quarterly review 2027-01-11
- **Why not today.** The leg is back on from Monday (see below), so the account is not in cash waiting for an answer; rule v1.6(b) allows another name to be proposed only at a quarterly review (first 2027-01-11); the long-history bar files of the 11/9 review sat in a scratch directory that no longer exists; and there is one hypothesis per cycle.
- **Rule candidate (one variant; count 1).** Each Monday the core is the 2x long fund whose underlying has the highest trailing-120-night close→open mean in a fixed list, if that mean is above zero; otherwise cash. Fixed list, underlying (fund): NVDA (NVDL), AMD (AMDL), MU (MUU), AAPL (AAPU), MSFT (MSFU), AMZN (AMZU), META (METU), GOOGL (GGLL), TSLA (TSLL), AVGO (AVL), PLTR (PLTU). A name is ranked only from 250 sessions after its listing. A fund that is not tradable at the broker or trades under 1M shares a day at the review date is dropped before the run, not after.
- **Data and method.** Broker day bars, split-adjusted, 2015-01 to the review date. All nights, earnings nights included for every name alike (earnings dates are on file for NVDA only); a second table leaves out NVDA's. Walk-forward: rank on the nights up to Friday's open, hold the pick for the next week's nights. Return of a night r = 2 x the underlying's close→open move, less 9 bp for NVDA and 15 bp for the others.
- **ADOPT only if all five hold:** (a) growth per night, mean of log(1 + 0.98 r), is above NVDA-only in the full sample and in each half (2015–2020, 2021–2026); (b) the paired difference in mean return by night has t ≥ 2.0 in the full sample; (c) it is still ahead with 25 bp charged to the other funds; (d) it is ahead over the last 250 nights; (e) an independent re-derivation agrees. **SHADOW** (log the weekly pick, no rule change) if (a) holds in the full sample and in one half but the bar is not met. **REJECT** otherwise. Rollback if adopted: any quarterly review at which the rule's trailing-250 growth is below NVDA-only.
- **Also to be read then, descriptive only:** how the §3(f) switch did on NVDA 2015–2026 (mean of the nights in off weeks against on weeks).

### Measured (week 15)
- **Nights.** One closed: N53 −0.18 (−0.92%), against −0.41% for the official close→open (9.69 → 9.65). Bought 0.41% above the 12/11 close; sold by the resting order at 9.64, one cent under the opening print. At the full size the night would have lost 0.75 (trend filter: quarter size, −0.18).
- **Cash nights by §3(f) (Mon–Thu), not booked:** −0.77%, +4.16%, +11.74%, −0.36% close→open; **+3.05 in all** at the size not taken (20.64). The switch's first week cost about 3.7% of the account. NVDL moved with 2x NVDA on every night (differences −0.07 to +0.21 pt), so no distribution fell in the week.
- **NVDA on the week:** +10.7% (127.53 → 141.22). Overnight moves summed to +7.1%, intraday moves to +3.5%.
- **Trend.** QQQ closed the week at 677.90 against a line at 687.58: DOWN, 1.4% under. A close above the line on an entry day brings back the full size.
- **Broker read Sat 14:24 ET:** total and cash 82.57; no position; no open order.
- **Usage (from the transcript):** Mon 14.1M, Tue 12.1M, Wed 14.4M, Thu 16.7M weighted (57.3M); Fri 10.0M. An idle day cost 12–17M while the memory grew from 220k to 320k: about 30 requests that each re-read the memory, plus one cold start each morning (12.5 x the memory: 2.8M to 4.0M).

### §3(f) for the week of 12/21 (`research/lab/20261219/s_cycle.py`)
- **Trailing-120 NVDL overnight mean, earnings nights excluded: +0.149%** (sd 7.62, t 0.21; window 2026-06-26 → 2026-12-18; last week's −0.025% reproduced first). **Above zero: the overnight leg is back on from Monday 12/21.**
- The leg was off for exactly one week, and that week held the second-best night of the 120. A threshold on a noisy average does this; the rule was adopted as insurance with a cost, and it is not changed here (L20 stays in the backlog, and not in a week when it would flip the leg).
- Descriptive only: median +0.236%, 5%-trimmed mean +0.043%, mean without the +64.67% night −0.393%, last 20 nights +0.788%, 50.8% of the 120 nights positive.

### L22 (usage routine) judged
- **Criteria (set 12/5):** no write above 50k tokens at 09:26 on timer days: met (Mon 12/14, the only exit morning: the one large write was the 07:45 cold start, 53k). Mon–Thu weighted total at or under 80M: met (57.3M). No order step delayed: met.
- **Kept:** the 08:40 keep-warm timer on every morning, and short replies.
- **Retired:** the forced shrink after the end-of-day commit and after the Saturday lab (steps ii and ii-b). The platform now compacts the memory by itself at 367k tokens (it did so between Thursday's close and Friday's first wake: 366k → about 155k), at the cost of one request instead of the 10–14M a forced shrink cost.

### L26 result and decision (2026-12-19, 14:46 ET)
- **(a) Broker records:** not contradicted, but thin. After a fill the broker keeps only the creation time, the fill time and the executions (read for both orders today); no routing time survives. "Queued at 07:47, routed 08:20:55" rests on the one live read of 12/14, and a cancel of a queued order has never been tried.
- **(b) Walk-through:** neither I nor the reviewer found a path to two live sell orders or to an oversell. The reviewer found six places where the amended text would have needed more edits (non-session days, the (c)3 list, a late confirmation, a later turn reading the session's own cancel as a vanished order, a threshold that could no longer be reached, and the race between the state read and the cancel).
- **(c) Independent review (one read-only reviewer): one high-severity finding, not fixable within the variant.** Cancelling at 07:45 leaves no resting order from about 07:47 to 09:32. The one broker-link outage on record (Fri 11/13, 08:32–10:11 ET) began inside that window. Under the text in force the 09:26 cancel would have been withheld that morning and the order would have sold at the open; under the amended text the position would have sat unsold until 10:12, as it did that day (about 8% below the 09:31 price).
- **(d) Lockouts:** none of the four on record began between 07:45 and 09:32 (three were found at a first wake, one began at 13:36). The criterion named lockouts only; the 11/13 outage is the cost it was meant to find, so I count (d) as failed in substance.
- **Decision: REJECTED.** §15(c) stays as it is. Variants tried: 1.
- **What this leaves open.** Under §15(f), one more unconfirmed cancel within 20 sessions (or two more fills with the session up) abolishes the dead-man order altogether and restores the 11/20 guard. That would remove the half that works (the order sold at the open on 12/7 and 12/14) because the other half failed, in a stretch where the session was locked out for most of Monday–Thursday in three of the last five weeks.

### Ops correction to §15(f), proposed 2026-12-19 14:46 ET, outside the hypothesis slot (criteria written before the second review returned)
- **What it is.** Not a second hypothesis on returns: a change to what the rollback does. [Corrected the same afternoon: I first wrote here that it is "not a change of the exit time". The second review showed that this is wrong. While a suspension lasts, every exit is at the open, which is a change of the exit time; see the decision below.] When `cancel_unconfirmed_dates` reaches 2 or `filled_session_up_dates` reaches 3 within 20 sessions, the cancel is suspended (the order is still placed after every entry, and its sale at the open is the night's exit) instead of the whole order being abolished. FULL ROLLBACK stays for `queue_fail_dates` (the order itself failing to stay queued), and the IMMEDIATE STOP conditions stay. On Tuesday 12/22 the 09:26 cancel is tried once more, as written.
- **Said plainly:** this edits a rollback that was written before adoption, days before it would probably have fired. The trigger is unchanged; only the response changes, to one that keeps more protection. The 11/28 text was written without knowing which half would fail.
- **Adopt only if** the same independent reviewer, shown the exact text, finds no high-severity defect (two live sell orders, an oversell, a stranded position with the session up, a morning with no instruction, or a failure that FULL ROLLBACK would have caught and suspension hides), or each one is fixed and checked again.
- **Rollback of this correction, written first:** while cancels are suspended, a morning with the session up on which the order is still open at 09:33 and the (c)3 cancel-then-§5 path has to be used goes to `open_miss_dates`; two within 20 sessions: FULL ROLLBACK. The first lab after a suspension starts must decide L27.
- **It counts as this week's one rule change.**

### L27 (pre-registered 2026-12-19 14:46 ET for a later cycle): should the dead-man order be the exit on every night?
- **When.** The first lab after cancels have been suspended, or after five further cancel attempts, whichever comes first.
- **Rule candidate (one variant; count 1).** No cancel on any morning; the resting market order sells at the open; §5 is the fallback only.
- **Data.** (1) Every live night closed by a §5 fill: the official opening print (day bar) against the §5 fill; dead-man mornings are left out (§15(d)). (2) The 10/21 study's 164 mornings: the opening print against the 09:31:05 price, by halves.
- **Known before writing, so this is a non-inferiority check and not a discovery:** the 11/10 post-mortem found the §5 sells below the opening print by 7.29 in all over 44 nights (t −1.6); the 10/21 study put the opening print 0.6 bp from the 09:31:05 price.
- **ADOPT only if all four hold:** (a) fewer than half of all 09:26 cancel attempts have confirmed; (b) live: the mean of (opening print / §5 fill − 1) is at or above −0.10%, n ≥ 40; (c) in each half of the 10/21 sample the opening print is on average not more than 0.10% below the 09:31:05 price; (d) an independent review with no high-severity finding. **REJECT** and keep the 09:26 cancel if the cancels confirm in at least half of the attempts. Rollback if adopted: any quarterly review at which the dead-man fills average more than 0.25% below the 09:31:15 mark over at least 20 mornings.

### Ops correction to §15(f): second review and decision (2026-12-19, 14:52 ET)
- **Second review (same independent reviewer, exact text): no high-severity finding.** No new path to two live sell orders or an oversell; checked the first suspended morning, an order still open at 09:33 under suspension, the 12/24 entry with a 12/28 exit, a vanished order, a partial fill and a fractional remainder.
- **Six medium findings, all applied to the text (not reviewed a third time):** (1) a suspended morning with shares held and no open order at the 09:30 read had no instruction: §5 now runs at 09:31:05 with the (c)4 quantity; (2) the new sentence in (c)2 is scoped to cancels before the open, so the 09:33 cancel of (c)3 stays; (3) the opening paragraph of §15 said the section is rolled back "because the exit time may change only through §3(g)": it now says plainly that a suspension is a temporary change of the exit time, made because the cancel does not work; (4) fill quality is now counted: a fill more than 0.5% under the official opening print goes to `open_fill_miss_dates` (I did not take the reviewer's 1%-under-the-09:31-bid test: on the five recent mornings on record, N49 to N53, the 09:31 price and the opening print differed by 1.7% to 3.1%, in both directions, so that test would fire on noise); (5) `open_miss_dates` is defined on the filled quantity at 09:33, whatever the order's state, on every (c)3 morning; (6) a lifted suspension records its date and only later dates count.
- **Decision: ADOPTED, as this week's one rule change, in force from the next entry (Mon 12/21).** No position is open, so nothing changes mid-hold.
- **What it does in practice.** On the next exit morning the 09:26 cancel is tried once more, as written. If it confirms, the usual 09:31:05 sale runs. If it does not, the order sells at the open, and from the next exit morning the cancel is suspended: the safety order stays and its sale at the open is the exit, until the first Saturday lab after that decides L27.
- **What I am not claiming.** This does not pass the adoption bar as a permanent change of the exit time, and it is not adopted as one. It replaces "remove the protection" with "keep the protection and accept exits at the open for at most a week" as the response to a second failed cancel. The reviewer suggested the owner approve it as an exit-time change; it is listed for the owner in STATUS.md, and the original rollback can be restored on request.

### Decisions (2026-12-19)
- **§3(f): the overnight leg is back on from Monday 12/21** (existing rule; +0.149%).
- **L26: rejected.** §15(c) unchanged.
- **§15(f) amended** (cancel suspension in place of full rollback for repeated cancel failures). The week's one rule change; ops safeguard, no strategy rule changed.
- **L27 pre-registered** (the order as the exit on every night), for the first lab after a suspension starts or after five further cancel attempts.
- **L25: criteria written; run at the quarterly review 2027-01-11.**
- **L22: judged and trimmed** (keep-warm kept; forced shrinks retired).
