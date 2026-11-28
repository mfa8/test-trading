#!/usr/bin/env python3
"""Lab cycle 2026-11-28 (measurement part). Research only; places no orders.
1. Extend the overnight series with the four nights 11/20->11/23 .. 11/25->11/27 (broker day bars, adjustment none, read 2026-11-27;
   the 11/27 opens are the first one-minute bar of the session). No NVDA earnings night among them. 11/26 was a market holiday.
2. RULES_v3 §3(f): trailing-120 NVDL overnight mean, NVDA earnings nights excluded (the Mon 11/30 check).
"""
import csv, math, os, json
HERE = os.path.dirname(os.path.abspath(__file__))
ED = os.path.join(HERE, '..', '..', 'edge_decay')
src = os.path.join(ED, 'overnight_thru_20261120.csv'); dst = os.path.join(ED, 'overnight_thru_20261127.csv')
rows = list(csv.DictReader(open(src))); cols = list(rows[0].keys())
bars = {  # date: (NVDL open, NVDL close, NVDA open, NVDA close); None = not needed yet
 '2026-11-20': (13.74, 10.33, 143.52, 125.53), '2026-11-23': (17.01, 16.70, 167.035, 165.05),
 '2026-11-24': (15.47, 14.73, 159.10, 155.38), '2026-11-25': (12.58, 13.57, 144.06, 149.30),
 '2026-11-27': (14.00, None, 151.82, None)}
GAP = {'2026-11-20': 3, '2026-11-23': 1, '2026-11-24': 1, '2026-11-25': 2}
ds = sorted(bars)
assert rows[-1]['next'] == '2026-11-20' and rows[-1]['date'] == '2026-11-19'
n0 = len(rows)
for a, b in zip(ds[:-1], ds[1:]):
    nl = bars[b][0] / bars[a][1] - 1; na = bars[b][2] / bars[a][3] - 1
    rows.append({'date': a, 'next': b, 'gapdays': str(GAP[a]), 'earn': '0', 'preann': '', 'nvda_on': '%.6f' % na,
                 'nvdl_on': '%.6f' % nl, 'nvdl_clean': '%.6f' % nl, 'proxy2x': '%.6f' % (2 * na - 0.0004)})
with open(dst, 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(rows)

def t120(rs):
    x = [float(r['nvdl_clean']) * 100 for r in rs if r['earn'] == '0' and r['nvdl_clean'] != ''][-120:]
    m = sum(x) / len(x); sd = (sum((v - m) ** 2 for v in x) / (len(x) - 1)) ** 0.5
    return round(m, 3), round(sd, 3), round(m / (sd / math.sqrt(len(x))), 2), len(x)
old = t120(rows[:n0]); new = t120(rows)
elig = [r for r in rows if r['earn'] == '0' and r['nvdl_clean'] != '']
win = elig[-120:]
pos = sum(1 for r in win if float(r['nvdl_clean']) > 0)
srt = sorted(((round(float(r['nvdl_clean']) * 100, 2), r['date']) for r in win))
vals = sorted(float(r['nvdl_clean']) * 100 for r in win)
ex_best1 = vals[:-1]; ex5 = vals[5:]
out = {'f3_prev_check_reproduced': old, 'f3_now': new, 'f3_window_first_night': win[0]['date'], 'f3_window_last_night': win[-1]['date'],
       'four_nights_pct': [(r['date'], round(float(r['nvdl_clean']) * 100, 3), round(float(r['nvda_on']) * 100, 3)) for r in rows[n0:]],
       'window_positive_nights': pos, 'window_worst5': srt[:5], 'window_best3': srt[-3:],
       'window_mean_ex_best1_pct': round(sum(ex_best1) / len(ex_best1), 3), 'window_mean_ex_worst5_pct': round(sum(ex5) / len(ex5), 3),
       'nvda_week': {'overnight_sum_pct': round(100 * sum(float(r['nvda_on']) for r in rows[n0:]), 2),
                     'intraday_pct': [(d, round(100 * (bars[d][3] / bars[d][2] - 1), 2)) for d in ds[1:-1]]}}
# 09:29 exit shadow (L7): the last five observations are exact (journal); the first 13 are rebuilt from the recorded running
# figures n13 mean +20bp t 0.9 and n14 mean +35bp t 1.35 (sum13 263, sum of squares 83,843; reproduces n14 as 34.8bp, t 1.37).
s13, ss13 = 263.0, 83843.0
last5 = [224, -49, -24, 428, 359]
n = 13 + len(last5); s = s13 + sum(last5); ss = ss13 + sum(v * v for v in last5)
m = s / n; sd = ((ss - n * m * m) / (n - 1)) ** 0.5
out['l7_exit_shadow'] = {'n': n, 'mean_bp': round(m, 1), 'sd_bp': round(sd, 1), 't': round(m / (sd / math.sqrt(n)), 2), 'last5_bp': last5,
                         'note': 'first 13 rebuilt from recorded running mean and t; t is good to about +/-0.05'}
json.dump(out, open(os.path.join(HERE, 'cycle_result.json'), 'w'), indent=1)
print(json.dumps(out))
