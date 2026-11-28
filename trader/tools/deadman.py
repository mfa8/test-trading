#!/usr/bin/env python3
# RULES_v3 §15(b) (2026-11-28, lab L19): the dead-man exit order.
# After the close on an entry day, ONE market sell for the position (good for the day, regular hours). The broker
# queues it for the next regular open, so the position is sold even if the session is locked out or the broker
# link is down at 09:26. When the 09:26 wake does arrive it cancels this order, confirms the cancel, and exits at
# 09:31:05 as §5 says.
#   python3 deadman.py NIGHT YYYYMMDD SYM QTY [--halfday] [--dry] [--again]
# YYYYMMDD = the ENTRY date of the night. QTY = the position exactly as get_equity_positions reports it
# (shares_available_for_sells): whole or fractional, at most 6 decimals. Use the whole-share count alone only if
# the broker refused the fractional quantity (then run again with --again).
# The tool REFUSES to run while the regular session is open or about to open (weekdays 09:20:00 to 16:00:05 ET;
# to 13:00:05 with --halfday): a market sell placed then would fill at once instead of waiting for the open.
# It appends an INV-12 intent line to orders.jsonl and prints the quantity and ref_id. A second intent for the same
# night and symbol stops the tool and prints the first one; --again writes a new one (use it only when the broker
# rejected the first order or the quantity must change). It also stops if an exit intent for that night exists.
import sys, os, json, uuid, datetime, re, zoneinfo
from decimal import Decimal, InvalidOperation
_DEFAULT_ORD = '/home/user/test-trading/trader/orders.jsonl'
ORD = os.environ.get('T3X_ORDERS') or _DEFAULT_ORD
ET = zoneinfo.ZoneInfo('America/New_York')
MAX_QTY = Decimal('60')   # sanity bound: far above any position this account can hold
def die(m): print("NOTHING WRITTEN: " + m); sys.exit(1)
KNOWN = ('--dry', '--again', '--halfday')
bad = [x for x in sys.argv[1:] if x.startswith('--') and x not in KNOWN]
if bad: die(f"unknown option {bad[0]!r} (known: {', '.join(KNOWN)})")
a = [x for x in sys.argv[1:] if not x.startswith('--')]
dry = '--dry' in sys.argv; again = '--again' in sys.argv; halfday = '--halfday' in sys.argv
if len(a) != 4: die("usage: deadman.py NIGHT YYYYMMDD SYM QTY [--halfday] [--dry] [--again]")
n, day, sym = a[0], a[1], a[2].upper()
if not (n.isdigit() and len(day) == 8 and day.isdigit()): die("NIGHT must be a number and the date YYYYMMDD")
n = str(int(n))
if not sym.isalpha(): die(f"SYM must be letters, got {a[2]!r}")
if ORD != _DEFAULT_ORD: print(f"NOTE: T3X_ORDERS override active: intent log is {ORD}")
try: q = Decimal(a[3])
except InvalidOperation: die(f"QTY must be a number, got {a[3]!r}")
if not q.is_finite(): die("QTY must be finite")
if q <= 0: die("QTY must be above 0: nothing to protect")
if q > MAX_QTY: die(f"QTY {a[3]} is above the sanity bound {MAX_QTY}: re-read get_equity_positions")
q = q.normalize()
if -q.as_tuple().exponent > 6: die(f"QTY {a[3]} has more than 6 decimals: re-read get_equity_positions; if the broker itself reports "
                                   "more, round DOWN to 6 decimals")
qs = format(q, 'f')
# --- clock guard: never while the regular session is open or about to open --------------------------------------
now = datetime.datetime.now(ET)
fake = os.environ.get('T3X_NOW')
if fake:
    if not dry: die("T3X_NOW is a rehearsal aid and works only with --dry")
    try: now = datetime.datetime.fromisoformat(fake).replace(tzinfo=ET)
    except ValueError: die(f"T3X_NOW must look like 2026-11-30T16:00:10, got {fake!r}")
    print(f"REHEARSAL CLOCK: {now:%a %Y-%m-%d %H:%M:%S} ET")
try: entry = datetime.date(int(day[:4]), int(day[4:6]), int(day[6:]))
except ValueError: die(f"{day} is not a calendar date")
age = (now.date() - entry).days
if age < 0: die(f"entry date {day} is in the future (today is {now:%Y-%m-%d} ET)")
if age > 5: die(f"entry date {day} is {age} days back: a night is never held that long; check the arguments")
secs = now.hour * 3600 + now.minute * 60 + now.second
close_s = (13 if halfday else 16) * 3600 + 5
if now.weekday() < 5 and 9 * 3600 + 20 * 60 <= secs < close_s:
    die(f"it is {now:%H:%M:%S} ET on a weekday: the regular session is open or about to open (guard 09:20:00 to "
        f"{'13' if halfday else '16'}:00:05). A market sell placed now would fill at once or could not be cancelled in time. "
        "Wait for the close; after 09:20 on an exit morning do the §5 exit instead")
if halfday and age != 0: die("--halfday applies only on the entry day itself (the 13:00 close)")
# --- intent log -------------------------------------------------------------------------------------------------
coid = f"T3X-{day}-{n}-{sym}-DM"
exit_pat = re.compile(rf"^T3X-\d{{8}}-{n}-{sym}-XF?$")
prev = None; exits = []
if os.path.exists(ORD):
    with open(ORD, errors='replace') as fh:
        for ln in fh:
            try: p = json.loads(ln)
            except Exception: continue
            if not isinstance(p, dict): continue
            c = str(p.get('coid'))
            if c == coid: prev = p
            elif exit_pat.match(c): exits.append(c)
if exits: die(f"an exit intent for night {n} {sym} already exists ({exits[-1]}): the position is being sold or is sold. No dead-man order")
if prev:
    msg = (f"an intent {coid} already exists (qty {prev.get('qty')}, ref_id {prev.get('ref_id')}, written {str(prev.get('t'))[:19]}Z). "
           "If that order is open at the broker, do nothing. If it never reached the broker, send it with THAT ref_id. "
           "If the broker rejected it or the quantity must change: confirm there is NO open order on the symbol (INV-9), then run again with --again.")
    if dry: print(("REHEARSAL NOTE (a real run would continue because of --again): " if again else "REHEARSAL NOTE (a real run would stop here): ") + msg)
    elif again: print("--again: overriding: " + msg)
    else: die(msg)
if again and not prev: print("note: --again given, but no earlier intent exists for this night and symbol")
print(f"{sym} market sell {qs} (dead-man exit order for night {n}; gfd, regular_hours; queues for the next open)")
if dry: sys.exit()
d = {"t": datetime.datetime.now(datetime.timezone.utc).isoformat(), "coid": coid, "ref_id": str(uuid.uuid4()), "sym": sym,
     "side": "sell", "qty": qs, "type": "market", "tif": "gfd", "hours": "regular_hours",
     "rule": "RULES_v3 §15(b) dead-man exit order: queued after the close, cancelled at the 09:26 wake before the §5 exit",
     "note": f"night {n} dead-man exit (placed {now:%Y-%m-%d %H:%M:%S} ET)"}
if again and prev: d["again"] = True
lead = ''
if os.path.exists(ORD) and os.path.getsize(ORD) > 0:
    with open(ORD, 'rb') as fh:
        fh.seek(-1, 2)
        if fh.read(1) != b'\n': lead = '\n'
with open(ORD, 'a') as fh: fh.write(lead + json.dumps(d) + "\n")
print(sym, qs, d['ref_id'])
