#!/usr/bin/env python3
"""L24 (pre-registered 2026-12-12, commit bcacc41): nights before a gap of >= 3 calendar days vs one-day nights.
Research only; places no orders. Data: research/edge_decay/overnight_thru_20261211.csv, earn == 0."""
import csv, math, os, json
HERE = os.path.dirname(os.path.abspath(__file__))
rows = list(csv.DictReader(open(os.path.join(HERE, '..', '..', 'edge_decay', 'overnight_thru_20261211.csv'))))
el = [r for r in rows if r['earn'] == '0' and r['proxy2x'] != '']
def st(x, f=0.98):
    n = len(x)
    if n < 2: return {'n': n}
    m = sum(x) / n; sd = (sum((v - m) ** 2 for v in x) / (n - 1)) ** 0.5
    return {'n': n, 'mean_pct': round(m * 100, 4), 'sd_pct': round(sd * 100, 3), 'pos_share': round(sum(1 for v in x if v > 0) / n, 3),
            'worst_pct': round(min(x) * 100, 2), 'g098_pct': round(100 * sum(math.log(1 + f * v) for v in x) / n, 4),
            'g025_pct': round(100 * sum(math.log(1 + 0.25 * v) for v in x) / n, 4), 't_mean': round(m / (sd / math.sqrt(n)), 2)}
def welch(a, b):
    ma = sum(a) / len(a); mb = sum(b) / len(b)
    va = sum((v - ma) ** 2 for v in a) / (len(a) - 1); vb = sum((v - mb) ** 2 for v in b) / (len(b) - 1)
    return round((ma - mb) / math.sqrt(va / len(a) + vb / len(b)), 2)
def grp(rs, key):
    g3 = [float(r[key]) for r in rs if int(r['gapdays']) >= 3]
    g1 = [float(r[key]) for r in rs if int(r['gapdays']) == 1]
    g2 = [float(r[key]) for r in rs if int(r['gapdays']) == 2]
    return {'G3': st(g3), 'G1': st(g1), 'G2': st(g2), 'diff_mean_pct': round((sum(g3) / len(g3) - sum(g1) / len(g1)) * 100, 4), 'welch_t_G3_minus_G1': welch(g3, g1)}
full = grp(el, 'proxy2x')
h1 = grp([r for r in el if r['date'] < '2021-01-01'], 'proxy2x')
h2 = grp([r for r in el if r['date'] >= '2021-01-01'], 'proxy2x')
nv = [r for r in rows if r['earn'] == '0' and r['nvdl_clean'] != '']
era = grp(nv, 'nvdl_clean')
last120 = grp(nv[-120:], 'nvdl_clean')
crit = {'a_g_G3_full_le_0': full['G3']['g098_pct'] <= 0,
        'b_g_G3_each_half_le_0': h1['G3']['g098_pct'] <= 0 and h2['G3']['g098_pct'] <= 0,
        'c_welch_t_le_minus2': full['welch_t_G3_minus_G1'] <= -2.0,
        'd_nvdl_era_G3_below_G1': era['diff_mean_pct'] < 0}
shadow = full['diff_mean_pct'] < 0 and h1['diff_mean_pct'] < 0 and h2['diff_mean_pct'] < 0
out = {'eligible_nights': len(el), 'first': el[0]['date'], 'last': el[-1]['date'], 'full': full, 'half_2015_2020': h1, 'half_2021_2026': h2,
       'nvdl_era': {'first': nv[0]['date'], 'n': len(nv), **era}, 'descriptive_last120_nvdl': last120,
       'criteria': crit, 'adopt': all(crit.values()), 'shadow_condition': shadow, 'variants_tried': 1}
json.dump(out, open(os.path.join(HERE, 'l24_result.json'), 'w'), indent=1)
print(json.dumps(out))
