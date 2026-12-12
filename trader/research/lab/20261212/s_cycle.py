#!/usr/bin/env python3
"""Lab cycle 2026-12-12 (measurement part). Research only; places no orders.
1. Extend the overnight series with the five nights 12/4->12/7 .. 12/10->12/11 (broker day bars, adjustment none, read 2026-12-12).
   No NVDA earnings night among them.
2. RULES_v3 s3(f): trailing-120 NVDL overnight mean, NVDA earnings nights excluded (the Mon 12/14 check).
"""
import csv, math, os, json
HERE = os.path.dirname(os.path.abspath(__file__))
ED = os.path.join(HERE, '..', '..', 'edge_decay')
src = os.path.join(ED, 'overnight_thru_20261204.csv'); dst = os.path.join(ED, 'overnight_thru_20261211.csv')
rows = list(csv.DictReader(open(src))); cols = list(rows[0].keys())
bars = {  # date: (NVDL open, NVDL close, NVDA open, NVDA close)
 '2026-12-04': (11.83, 11.58, 140.05, 138.81), '2026-12-07': (10.08, 10.26, 129.68, 130.87),
 '2026-12-08': (10.25, 10.09, 130.77, 129.86), '2026-12-09': (10.125, 10.59, 129.96, 132.82),
 '2026-12-10': (10.2399, 9.41, 130.735, 125.57), '2026-12-11': (9.355, 9.69, 125.345, 127.53)}
GAP = {'2026-12-04': 3, '2026-12-07': 1, '2026-12-08': 1, '2026-12-09': 1, '2026-12-10': 1}
ds = sorted(bars)
assert rows[-1]['date'] == '2026-12-03' and rows[-1]['next'] == '2026-12-04'
def t120(rs):
    x = [float(r['nvdl_clean']) * 100 for r in rs if r['earn'] == '0' and r['nvdl_clean'] != ''][-120:]
    m = sum(x) / len(x); sd = (sum((v - m) ** 2 for v in x) / (len(x) - 1)) ** 0.5
    return round(m, 3), round(sd, 3), round(m / (sd / math.sqrt(len(x))), 2), len(x)
prev = t120(rows)
n0 = len(rows)
for a, b in zip(ds[:-1], ds[1:]):
    nl = bars[b][0] / bars[a][1] - 1; na = bars[b][2] / bars[a][3] - 1
    rows.append({'date': a, 'next': b, 'gapdays': str(GAP[a]), 'earn': '0', 'preann': '', 'nvda_on': f'{na:.6f}',
                 'nvdl_on': f'{nl:.6f}', 'nvdl_clean': f'{nl:.6f}', 'proxy2x': f'{2 * na - 0.0004:.6f}'})
with open(dst, 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(rows)
new = t120(rows)
elig = [r for r in rows if r['earn'] == '0' and r['nvdl_clean'] != '']; win = elig[-120:]
vals = sorted(float(r['nvdl_clean']) * 100 for r in win)
srt = sorted(((round(float(r['nvdl_clean']) * 100, 2), r['date']) for r in win))
med = (vals[59] + vals[60]) / 2
tr = vals[6:-6]
last20 = [float(r['nvdl_clean']) * 100 for r in win[-20:]]
out = {'f3_prev_check_reproduced': prev, 'f3_now': new, 'f3_window_first_night': win[0]['date'], 'f3_window_last_night': win[-1]['date'],
       'new_nights_pct': [(r['date'], round(float(r['nvdl_clean']) * 100, 3), round(float(r['nvda_on']) * 100, 3)) for r in rows[n0:]],
       'window_positive_nights': sum(1 for v in vals if v > 0), 'window_worst5': srt[:5], 'window_best3': srt[-3:],
       'descriptive_only_not_the_rule': {'mean_ex_best1_pct': round(sum(vals[:-1]) / 119, 3), 'median_pct': round(med, 3),
                                         'trimmed_5pct_each_side_pct': round(sum(tr) / len(tr), 3),
                                         'last20_mean_pct': round(sum(last20) / 20, 3), 'last20_positive': sum(1 for v in last20 if v > 0)},
       'week14_model': {'N52_official_close_to_open_pct': round((10.08 / 11.58 - 1) * 100, 2), 'N52_live_pct': -12.23,
                        'entry_vs_close_pct': round((11.5236 / 11.58 - 1) * 100, 2), 'exit_vs_open_pct': round((10.1142 / 10.08 - 1) * 100, 2),
                        'cash_nights_pct': [round((bars[b][0] / bars[a][1] - 1) * 100, 2) for a, b in zip(ds[1:-1], ds[2:])],
                        'N53_entry_vs_close_pct': round((9.73 / 9.69 - 1) * 100, 2), 'N53_entry_vs_ask_bp': round((9.73 / 9.72 - 1) * 1e4, 1),
                        'N53_entry_vs_mid_bp': round((9.73 / 9.715 - 1) * 1e4, 1)},
       'nvda_week': {'close_1204': 138.81, 'close_1211': 127.53, 'pct': round((127.53 / 138.81 - 1) * 100, 2),
                     'overnight_sum_pct': round(100 * sum(float(r['nvda_on']) for r in rows[n0:]), 2),
                     'intraday_sum_pct': round(100 * sum(bars[d][3] / bars[d][2] - 1 for d in ds[1:]), 2)}}
json.dump(out, open(os.path.join(HERE, 'cycle_result.json'), 'w'), indent=1)
print(json.dumps(out))
