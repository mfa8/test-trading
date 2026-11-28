#!/usr/bin/env python3
# RULES_v3 §15(b) (2026-11-28, lab L19): the dead-man exit order.
# After the close on an entry day, ONE market sell for the position (good for the day, regular hours). The broker
# queues it for the next regular open, so the position is sold even if the session is locked out or the broker
# link is down at 09:26. On the exit morning the session cancels this order at 09:26:00 or later, confirms the
# cancel, and exits at 09:31:05 as §5 says (§15(c)).
#   python3 deadman.py NIGHT ENTRYDATE SYM QTY [--dry] [--again]
# ENTRYDATE = the ENTRY date of the night as YYYYMMDD (NOT today's date on an exit morning; exit_ovn.py and
# exit_frac.py take the exit date, this tool takes the entry date). QTY = the position exactly as
# get_equity_positions reports it (shares_available_for_sells): whole or fractional, at most 6 decimals. Use the
# whole-share count alone only if the broker refused the fractional quantity (then run again with --again).
# Guards (all stop with NOTHING WRITTEN):
#  - clock: refuses on a weekday from 09:20:00 ET until one minute after the close (16:01:00; 13:01:00 on the
#    half-days in HALF_DAYS below). A market sell placed inside that window would fill at once.
#  - the night must have an entry intent in orders.jsonl (T3X-ENTRYDATE-NIGHT-SYM-E or -EF): catches a wrong date,
#    night or symbol.
#  - one dead-man intent per night and symbol, whatever date was typed; --again writes a new one (only when the
#    broker rejected or cancelled the first order, or the quantity must change, and NO order is open on the symbol).
#  - an exit intent for the night stops the tool (the position is being sold); --again overrides it for the rare
#    case of a failed exit with the shares still held and no open order.
#  - state.ops.deadman.stopped set (RULES_v3 §15(f) immediate stop): refused, no override.
#  - nights before 52 are refused: §15 is in force from the night-52 entry (2026-11-30); night 51 has no dead-man.
# It appends an INV-12 intent line to orders.jsonl and prints the quantity and ref_id.
import sys, os, json, uuid, datetime, re, zoneinfo
from decimal import Decimal, InvalidOperation
_DEFAULT_ORD = '/home/user/test-trading/trader/orders.jsonl'
ORD = os.environ.get('T3X_ORDERS') or _DEFAULT_ORD
_DEFAULT_STATE = '/home/user/test-trading/trader/state.json'
STATE = os.environ.get('T3X_STATE') or _DEFAULT_STATE
ET = zoneinfo.ZoneInfo('America/New_York')
MAX_QTY = Decimal('60')            # sanity bound: far above any position this account can hold
FIRST_NIGHT = 52                   # §15(g) transition
HALF_DAYS = {'2026-11-27', '2026-12-24', '2027-11-26', '2028-07-03', '2028-11-24'}   # 13:00 ET closes (as in watchdog_check.py)
TABLE_END = datetime.date(2028, 12, 31)   # extend HALF_DAYS before this date
def die(m): print("NOTHING WRITTEN: " + m); sys.exit(1)
KNOWN = ('--dry', '--again')
bad = [x for x in sys.argv[1:] if x.startswith('--') and x not in KNOWN]
if bad: die(f"unknown option {bad[0]!r} (known: {', '.join(KNOWN)}; the half-day close comes from the table in the tool)")
a = [x for x in sys.argv[1:] if not x.startswith('--')]
dry = '--dry' in sys.argv; again = '--again' in sys.argv
if len(a) != 4: die("usage: deadman.py NIGHT ENTRYDATE(YYYYMMDD) SYM QTY [--dry] [--again]")
n, day, sym = a[0], a[1], a[2].upper()
if not re.fullmatch(r'[0-9]{1,4}', n): die(f"NIGHT must be a plain number, got {a[0]!r}")
if not re.fullmatch(r'[0-9]{8}', day): die(f"ENTRYDATE must be YYYYMMDD, got {a[1]!r}")
n = str(int(n))
if int(n) < FIRST_NIGHT: die(f"night {n} is before night {FIRST_NIGHT}: §15 applies from the night-{FIRST_NIGHT} entry; earlier nights get no dead-man order")
if not re.fullmatch(r'[A-Z]{1,6}', sym): die(f"SYM must be 1-6 letters, got {a[2]!r}")
if ORD != _DEFAULT_ORD: print(f"NOTE: T3X_ORDERS override active: intent log is {ORD}")
if STATE != _DEFAULT_STATE and not (dry or ORD != _DEFAULT_ORD): die("T3X_STATE is a rehearsal aid: it works only with --dry or together with T3X_ORDERS")
try:
    with open(STATE) as fh: _st = json.load(fh)
    stopped = ((_st.get('ops') or {}).get('deadman') or {}).get('stopped')
except Exception as e:
    die(f"cannot read {STATE} ({type(e).__name__}): the tool must see state.ops.deadman.stopped before it issues an order")
if stopped: die(f"dead-man orders are STOPPED (state.ops.deadman.stopped = {json.dumps(stopped)[:200]}): RULES_v3 section 15(f). "
                "Only a lab decision or the human lifts this")
if not re.fullmatch(r'[0-9]{1,3}(\.[0-9]{1,6}0*)?', a[3]):
    die(f"QTY must be a plain decimal with at most 6 decimals (as get_equity_positions prints it), got {a[3]!r}; "
        "if the broker itself reports more decimals, round DOWN to 6")
try: q = Decimal(a[3])
except InvalidOperation: die(f"QTY must be a number, got {a[3]!r}")
if q <= 0: die("QTY must be above 0: nothing to protect")
if q > MAX_QTY: die(f"QTY {a[3]} is above the sanity bound {MAX_QTY}: re-read get_equity_positions")
qs = format(q.normalize(), 'f')
# --- clock guard: never while the regular session is open or about to open --------------------------------------
now = datetime.datetime.now(ET)
fake = os.environ.get('T3X_NOW')
if fake:
    if not dry: die("T3X_NOW is a rehearsal aid and works only with --dry")
    try: f = datetime.datetime.fromisoformat(fake)
    except ValueError: die(f"T3X_NOW must look like 2026-11-30T16:01:10 (ET wall time, no zone), got {fake!r}")
    if f.tzinfo is not None: die("T3X_NOW must be ET wall time without a zone or offset")
    now = f.replace(tzinfo=ET)
    print(f"REHEARSAL CLOCK: {now:%a %Y-%m-%d %H:%M:%S} ET")
if now.date() > TABLE_END: die(f"the half-day table in this tool ends {TABLE_END}: extend HALF_DAYS first")
try: entry = datetime.date(int(day[:4]), int(day[4:6]), int(day[6:]))
except ValueError: die(f"{day} is not a calendar date")
if entry.weekday() >= 5: die(f"entry date {day} is a weekend day: ENTRYDATE is the day the position was bought")
age = (now.date() - entry).days
if age < 0: die(f"entry date {day} is in the future (today is {now:%Y-%m-%d} ET)")
secs = now.hour * 3600 + now.minute * 60 + now.second
half = now.strftime('%Y-%m-%d') in HALF_DAYS
close_s = (13 if half else 16) * 3600 + 60
close_txt = ('13:01:00 (half day)' if half else '16:01:00')
if now.weekday() < 5 and 9 * 3600 + 20 * 60 <= secs < close_s:
    die(f"it is {now:%H:%M:%S} ET on a weekday: the regular session is open or about to open (guard 09:20:00 to {close_txt}). "
        "A market sell placed now would fill at once or could not be cancelled in time. Wait until after the close; "
        "after 09:20 on an exit morning do the §5 exit instead")
if age == 0 and secs < close_s:
    die(f"entry date {day} is today and today's close ({close_txt}) has not passed: ENTRYDATE is the day the position was "
        "bought, and the order is placed only after that day's close")
print(f"clock guard passed: {now:%a %H:%M:%S} ET (today's guard window 09:20:00 to {close_txt} on weekdays)")
# --- intent log -------------------------------------------------------------------------------------------------
coid = f"T3X-{day}-{n}-{sym}-DM"
dm_pat = re.compile(rf"^T3X-\d{{8}}-{n}-{sym}-DM$")
exit_pat = re.compile(rf"^T3X-\d{{8}}-{n}-{sym}-X(F|2)?$")
entry_ids = {f"T3X-{day}-{n}-{sym}-E", f"T3X-{day}-{n}-{sym}-EF"}
prev = None; exits = []; has_entry = False
if os.path.exists(ORD):
    with open(ORD, errors='replace') as fh:
        for ln in fh:
            try: p = json.loads(ln)
            except Exception: continue
            if not isinstance(p, dict): continue
            c = str(p.get('coid'))
            if dm_pat.match(c): prev = p
            elif exit_pat.match(c): exits.append(c)
            elif c in entry_ids: has_entry = True
if not has_entry:
    die(f"no entry intent T3X-{day}-{n}-{sym}-E or -EF in the intent log: check NIGHT, ENTRYDATE (the ENTRY date, not today) and SYM")
if age > 5:
    if not again:
        die(f"entry date {day} is {age} days back: a night is not normally held that long. If the shares are really still held "
            "after a failed exit, confirm with get_equity_positions and run again with --again")
    print(f"--again: overriding: entry date {day} is {age} days back. Continue ONLY if get_equity_positions still shows the shares.")
if exits:
    msg = (f"an exit intent for night {n} {sym} already exists ({exits[-1]}): the position is being sold or is sold.")
    if again: print("--again: overriding: " + msg + " Continue ONLY if get_equity_positions still shows the shares and get_equity_orders shows NO open order on the symbol.")
    else: die(msg + " No dead-man order. (If that exit failed and the shares are still held with no open order: --again.)")
if prev:
    msg = (f"a dead-man intent for night {n} {sym} already exists ({prev.get('coid')}, qty {prev.get('qty')}, ref_id {prev.get('ref_id')}, "
           f"written {str(prev.get('t'))[:19]}Z). If that order is open at the broker, do nothing. If it never reached the broker, send it "
           "with THAT ref_id. If the broker rejected or cancelled it, or the quantity must change: confirm there is NO open order on the "
           "symbol (INV-9), then run again with --again.")
    if dry: print(("REHEARSAL NOTE (a real run would continue because of --again): " if again else "REHEARSAL NOTE (a real run would stop here): ") + msg)
    elif again: print("--again: overriding: " + msg)
    else: die(msg)
if again and not prev and not exits and age <= 5: print("note: --again given, but nothing needed overriding")
print(f"{sym} market sell {qs} (dead-man exit order for night {n}; gfd, regular_hours; queues for the next open)")
if dry: sys.exit()
d = {"t": datetime.datetime.now(datetime.timezone.utc).isoformat(), "coid": coid, "ref_id": str(uuid.uuid4()), "sym": sym,
     "side": "sell", "qty": qs, "type": "market", "tif": "gfd", "hours": "regular_hours",
     "rule": "RULES_v3 §15(b) dead-man exit order: queued after the close, cancelled at 09:26 on the exit morning before the §5 exit",
     "note": f"night {n} dead-man exit (placed {now:%Y-%m-%d %H:%M:%S} ET)"}
if again and (prev or exits or age > 5): d["again"] = True
lead = ''
if os.path.exists(ORD) and os.path.getsize(ORD) > 0:
    with open(ORD, 'rb') as fh:
        fh.seek(-1, 2)
        if fh.read(1) != b'\n': lead = '\n'
with open(ORD, 'a') as fh: fh.write(lead + json.dumps(d) + "\n")
print(sym, qs, d['ref_id'])
if ORD != _DEFAULT_ORD: print(f"WARNING: the intent went to {ORD}, NOT to the real intent log: do not send this ref_id to the broker")
