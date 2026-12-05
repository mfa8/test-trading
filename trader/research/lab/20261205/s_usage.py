#!/usr/bin/env python3
"""Lab cycle 2026-12-05: where the session's usage goes. Reads the local transcript only; no broker call, no order.
Per ET day since a start time: requests, cache read, cache write, output, weighted (cache-read units: read 1, uncached 10,
write 12.5, output 50), and the cold requests (cache write over 50k tokens = the cache had expired or the context was rebuilt)."""
import datetime, glob, json, sys, collections
since = sys.argv[1] if len(sys.argv) > 1 else '2026-11-20T10:00:00'
rows = []; seen = set()
for fp in sorted(glob.glob('/root/.claude/projects/-home-user-test-trading/*.jsonl')):
    for line in open(fp, errors='replace'):
        if '"usage"' not in line:
            continue
        try:
            d = json.loads(line)
        except Exception:
            continue
        ts = (d.get('timestamp') or '')[:19]
        if ts < since:
            continue
        m = d.get('message') or {}; u = m.get('usage'); key = d.get('requestId') or m.get('id')
        if not u or key in seen:
            continue
        seen.add(key)
        rows.append((ts, u.get('cache_read_input_tokens') or 0, u.get('cache_creation_input_tokens') or 0,
                     u.get('input_tokens') or 0, u.get('output_tokens') or 0))
rows.sort()
def et(ts):
    return datetime.datetime.strptime(ts, '%Y-%m-%dT%H:%M:%S') - datetime.timedelta(hours=5)
day = collections.OrderedDict(); cold = []; prev = None
for ts, a, b, c, o in rows:
    t = et(ts); k = t.strftime('%m/%d %a')
    x = day.setdefault(k, dict(req=0, read=0, write=0, out=0, w=0.0, cold=0, cold_w=0.0, ctx=[]))
    w = (a + 10 * c + 12.5 * b + 50 * o) / 1e6
    x['req'] += 1; x['read'] += a; x['write'] += b; x['out'] += o; x['w'] += w; x['ctx'].append(a + b + c)
    gap = (t - prev).total_seconds() / 60 if prev else 0
    if b > 50000:
        x['cold'] += 1; x['cold_w'] += 12.5 * b / 1e6
        cold.append((t.strftime('%m/%d %H:%M'), round(gap), round(a / 1e3), round(b / 1e3)))
    prev = t
out = {'days': [], 'cold': cold}
for k, x in day.items():
    out['days'].append((k, x['req'], round(x['read'] / 1e6, 2), round(x['write'] / 1e6, 3), round(x['out'] / 1e3), round(x['w'], 1),
                        x['cold'], round(x['cold_w'], 1), round(min(x['ctx']) / 1e3), round(max(x['ctx']) / 1e3)))
print('day, requests, read_M, write_M, out_k, weighted_M, cold_n, cold_weighted_M, ctx_min_k, ctx_max_k')
for r in out['days']:
    print(r)
print('cold requests: (ET time, minutes since previous request, read_k, write_k)')
for r in cold:
    print(r)
