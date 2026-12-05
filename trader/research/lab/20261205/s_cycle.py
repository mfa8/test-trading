#!/usr/bin/env python3
"""Lab cycle 2026-12-05 (measurement part). Research only; places no orders.
1. Extend the overnight series with the five nights 11/27->11/30 .. 12/3->12/4 (broker day bars, adjustment none, read 2026-12-05).
   The 11/25->11/27 row is restated with the official 11/27 opening prints (14.01 / 151.895; it had the first one-minute bar, 14.00 / 151.82).
   No NVDA earnings night among them.
2. RULES_v3 s3(f): trailing-120 NVDL overnight mean, NVDA earnings nights excluded (the Mon 12/7 check).
"""
import csv, math, os, json
HERE = os.path.dirname(os.path.abspath(__file__))
ED = os.path.join(HERE, '..', '..', 'edge_decay')
src = os.path.join(ED, 'overnight_thru_20261127.csv'); dst = os.path.join(ED, 'overnight_thru_20261204.csv')
rows = list(csv.DictReader(open(src))); cols = list(rows[0].keys())
bars = {  # date: (NVDL open, NVDL close, NVDA open, NVDA close)
 '2026-11-25': (12.58, 13.57, 144.06, 149.30),
 '2026-11-27': (14.01, 13.80, 151.895, 150.49), '2026-11-30': (13.17, 14.07, 147.32, 152.55),
 '2026-12-01': (14.945, 14.90, 157.035, 156.67), '2026-12-02': (14.23, 14.01, 153.10, 151.72),
 '2026-12-03': (12.96, 13.76, 146.17, 150.57), '2026-12-04': (11.83, 11.58, 140.05, 138.81)}
GAP = {'2026-11-25': 2, '2026-11-27': 3, '2026-11-30': 1, '2026-12-01': 1, '2026-12-02': 1, '2026-12-03': 1}
ds = sorted(bars)
assert rows[-1]['date'] == '2026-11-25' and rows[-1]['next'] == '2026-11-27'
old_last = float(rows[-1]['nvdl_clean'])
def t120(rs):
    x = [float(r['nvdl_clean']) * 100 for r in rs if r['earn'] == '0' and r['nvdl_clean'] != ''][-120:]
    m = sum(x) / len(x); sd = (sum((v - m) ** 2 for v in x) / (len(x) - 1)) ** 0.5
    return round(m, 3), round(sd, 3), round(m / (sd / math.sqrt(len(x))), 2), len(x)
prev = t120(rows)
rows = rows[:-1]; n0 = len(rows)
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
out = {'f3_prev_check_reproduced': prev, 'restated_1125_row_pct': [round(old_last * 100, 3), round(float(rows[n0]['nvdl_clean']) * 100, 3)],
       'f3_now': new, 'f3_window_first_night': win[0]['date'], 'f3_window_last_night': win[-1]['date'],
       'new_nights_pct': [(r['date'], round(float(r['nvdl_clean']) * 100, 3), round(float(r['nvda_on']) * 100, 3)) for r in rows[n0 + 1:]],
       'window_positive_nights': sum(1 for v in vals if v > 0), 'window_worst5': srt[:5], 'window_best3': srt[-3:],
       'descriptive_only_not_the_rule': {'mean_ex_best1_pct': round(sum(vals[:-1]) / 119, 3), 'median_pct': round(med, 3),
                                         'trimmed_5pct_each_side_pct': round(sum(tr) / len(tr), 3),
                                         'last20_mean_pct': round(sum(last20) / 20, 3), 'last20_positive': sum(1 for v in last20 if v > 0)},
       'week13_model': {'N51_official_close_to_open_pct': round((13.17 / 13.80 - 1) * 100, 2), 'N51_live_pct': 0.63,
                        'entry_vs_close_pct': round((13.4687 / 13.80 - 1) * 100, 2), 'exit_vs_open_pct': round((13.5534 / 13.17 - 1) * 100, 2),
                        'cash_nights_pct': [6.22, -4.50, -7.49, -14.03]},
       'nvda_week': {'close_1127': 150.49, 'close_1204': 138.81, 'pct': round((138.81 / 150.49 - 1) * 100, 2),
                     'overnight_sum_pct': round(100 * sum(float(r['nvda_on']) for r in rows[n0 + 1:]), 2),
                     'intraday_sum_pct': round(100 * sum(bars[d][3] / bars[d][2] - 1 for d in ds[2:]), 2)}}
json.dump(out, open(os.path.join(HERE, 'cycle_result.json'), 'w'), indent=1)
print(json.dumps(out))
