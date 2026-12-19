"""Lab cycle 2026-12-19, measurement (no orders).
1. Extend research/edge_decay/overnight_thru_20261211.csv with the five nights 12/11->12/14 .. 12/17->12/18
   (broker day bars, adjustment none; official opens and closes read Fri 12/18 and Sat 12/19).
2. RULES_v3 s3(f): trailing-120 NVDL overnight mean, NVDA earnings nights excluded (the Mon 12/21 check).
3. Week-15 numbers: night 53 against the official prints, the cash nights not taken, NVDA overnight/intraday.
"""
import csv, json, os, math, statistics as st
HERE = os.path.dirname(os.path.abspath(__file__)); ED = os.path.join(HERE, '..', '..', 'edge_decay')
src = os.path.join(ED, 'overnight_thru_20261211.csv'); dst = os.path.join(ED, 'overnight_thru_20261218.csv')
rows = list(csv.DictReader(open(src))); cols = list(rows[0].keys()); n0 = len(rows)
# symbol -> date -> (open, close)
B = {'NVDL': {'12-11': (9.355, 9.69), '12-14': (9.65, 9.08), '12-15': (9.01, 8.42), '12-16': (8.77, 8.99), '12-17': (10.045, 11.11), '12-18': (11.07, 11.66)},
     'NVDA': {'12-11': (125.345, 127.53), '12-14': (127.31, 123.62), '12-15': (123.14, 119.22), '12-16': (121.57, 123.28), '12-17': (130.405, 137.77), '12-18': (137.685, 141.22)},
     'QQQ': {'12-11': (633.645, 640.57), '12-14': (641.58, 631.80), '12-15': (637.32, 626.53), '12-16': (635.36, 638.94), '12-17': (650.66, 667.39), '12-18': (664.875, 677.90)}}
D = ['12-11', '12-14', '12-15', '12-16', '12-17', '12-18']; GAP = {'12-11': 3, '12-14': 1, '12-15': 1, '12-16': 1, '12-17': 1}
def t120(rs):
    x = [float(r['nvdl_clean']) * 100 for r in rs if r['earn'] == '0' and r['nvdl_clean'] != ''][-120:]
    return round(sum(x) / len(x), 4), len(x)
prev = t120(rows)
new = []
for a, b in zip(D, D[1:]):
    na = B['NVDA'][b][0] / B['NVDA'][a][1] - 1; nl = B['NVDL'][b][0] / B['NVDL'][a][1] - 1
    rows.append({'date': '2026-' + a, 'next': '2026-' + b, 'gapdays': str(GAP[a]), 'earn': '0', 'preann': '', 'nvda_on': f'{na:.6f}',
                 'nvdl_on': f'{nl:.6f}', 'nvdl_clean': f'{nl:.6f}', 'proxy2x': f'{2 * na - 0.0004:.6f}'})
    new.append((a + '->' + b, round(nl * 100, 3), round(na * 100, 3), round((nl - 2 * na) * 100, 3)))
with open(dst, 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=cols, lineterminator='\n'); w.writeheader(); w.writerows(rows)
cur = t120(rows)
elig = [r for r in rows if r['earn'] == '0' and r['nvdl_clean'] != '']; win = elig[-120:]
v = [float(r['nvdl_clean']) * 100 for r in win]; vs = sorted(v); k = 6
sd = st.stdev(v)
E = 82.57; sz = round(0.25 * E, 2)
cash = [(n, p, round(sz * p / 100, 2)) for n, p, _, _ in new[1:]]
on = [B['NVDA'][b][0] / B['NVDA'][a][1] - 1 for a, b in zip(D, D[1:])]; idy = [B['NVDA'][d][1] / B['NVDA'][d][0] - 1 for d in D[1:]]
out = {'s3f': {'prev_week_reproduced': prev, 'value_pct': cur[0], 'n': cur[1], 'window': [win[0]['date'], win[-1]['next']], 'sd': round(sd, 3), 't': round(cur[0] / (sd / math.sqrt(len(v))), 2),
               'leg': 'ON' if cur[0] > 0 else 'OFF (cash)'},
       'new_nights (NVDL pct, NVDA pct, NVDL minus 2x NVDA)': new,
       'descriptive_only_not_the_rule': {'median_pct': round(st.median(v), 3), 'trim5_mean_pct': round(sum(vs[k:-k]) / (len(vs) - 2 * k), 3),
                                         'mean_ex_best1_pct': round(sum(vs[:-1]) / 119, 3), 'best3': [round(x, 2) for x in vs[-3:]], 'worst3': [round(x, 2) for x in vs[:3]],
                                         'last20_mean_pct': round(sum(v[-20:]) / 20, 3), 'positive_share_120': round(sum(1 for x in v if x > 0) / len(v), 3)},
       'cash_nights_not_booked (night, pct, usd at 20.64)': cash, 'cash_sum_usd': round(sum(c[2] for c in cash), 2),
       'n53': {'official_close_to_open_pct': round((9.65 / 9.69 - 1) * 100, 3), 'taken_pct': round((9.64 / 9.73 - 1) * 100, 3), 'entry_vs_close_pct': round((9.73 / 9.69 - 1) * 100, 3),
               'exit_vs_open_pct': round((9.64 / 9.65 - 1) * 100, 3), 'full_size_counterfactual_usd': round(0.98 * 82.75 * (9.64 / 9.73 - 1), 2), 'taken_usd': -0.18},
       'nvda_week': {'close_1211': 127.53, 'close_1218': 141.22, 'pct': round((141.22 / 127.53 - 1) * 100, 2), 'overnight_sum_pct': round(sum(on) * 100, 2), 'intraday_sum_pct': round(sum(idy) * 100, 2)},
       'nvdl_week_pct': round((11.66 / 9.69 - 1) * 100, 2), 'qqq_week_pct': round((677.90 / 640.57 - 1) * 100, 2), 'rows_written': len(rows) - n0}
json.dump(out, open(os.path.join(HERE, 'cycle_results.json'), 'w'), indent=1)
print(json.dumps(out, indent=1))
