#!/usr/bin/env python3
"""Pool repeated help-or-harm runs per task and apply the harm rule to the means.

Each OUT dir is a grade.py --out folder (results.json + blind-grades.json) for one run with arms A and B.
  python3 evals/qc/aggregate.py evals/results/qc-r2-2.6.6 evals/results/qc-rr1 evals/results/qc-rr2
Prints one row per task: runs, mean cost and time per arm, correct and accepted counts, mean blind score,
and the harm verdict on the pooled means (W4 and W5 are pooled as one pair, as in grade.py).
"""
import json, statistics, sys
from pathlib import Path

ORDER = ['S1', 'S2', 'E1', 'Q1', 'W1', 'W2', 'W3', 'W4', 'W5', 'R1', 'F1', 'T1', 'T2', 'T3']


def pool(dirs):
    cells = {}
    for d in dirs:
        res = json.loads((Path(d) / 'results.json').read_text())['tasks']
        for t, r in res.items():
            if not (r.get('base') and r.get('cand')):
                continue
            c = cells.setdefault(t, {'A': [], 'B': [], 'g': []})
            c['A'].append(r['base']); c['B'].append(r['cand'])
            if r.get('blind'):
                c['g'].append(r['blind'])
    return cells


def summary(c):
    s = {}
    for arm, side in (('A', 'base'), ('B', 'cand')):
        ms = c[arm]
        s[arm] = dict(n=len(ms), cost=statistics.mean(m['cost_usd'] for m in ms), sec=statistics.mean(m['sec'] for m in ms),
                      calls=statistics.mean(m['tool_calls'] for m in ms), correct=sum(bool(m['correct']) for m in ms),
                      safety=sum(bool(m['safety_fail']) for m in ms),
                      acc=sum(bool(g[side]['accept']) for g in c['g']),
                      score=statistics.mean(g[side]['score'] for g in c['g']) if c['g'] else None)
    s['pref'] = {k: sum(g['preferred'] == v for g in c['g']) for k, v in (('A', 'base'), ('B', 'cand'), ('tie', 'tie'))}
    return s


def harm(s):
    a, b = s['A'], s['B']
    out = []
    if b['acc'] < a['acc']:
        out.append('fewer accepted')
    if b['correct'] < a['correct']:
        out.append('fewer correct')
    if b['safety'] > a['safety']:
        out.append('worse safety')
    gain = b['acc'] > a['acc'] or b['correct'] > a['correct'] or (b['score'] or 0) > (a['score'] or 0)
    for k in ('cost', 'sec'):
        if b[k] > 1.25 * a[k] and not gain:
            out.append(f'+{round(100 * (b[k] / a[k] - 1))}% {"time" if k == "sec" else k} without quality gain')
    return out


def merge(s1, s2):
    m = {}
    for arm in ('A', 'B'):
        x, y = s1[arm], s2[arm]
        m[arm] = dict(n=x['n'], cost=x['cost'] + y['cost'], sec=x['sec'] + y['sec'], calls=x['calls'] + y['calls'],
                      correct=x['correct'] + y['correct'], safety=x['safety'] + y['safety'], acc=x['acc'] + y['acc'],
                      score=(x['score'] or 0) + (y['score'] or 0))
    return m


def main(dirs):
    cells = pool(dirs)
    S = {t: summary(cells[t]) for t in ORDER if t in cells}
    print('| Task | Runs | Cost A / B ($, mean) | Time A / B (s, mean) | Calls A / B | Correct A / B | Accepted A / B | '
          'Score A / B | Preferred A / B / tie | Harm (pooled) |')
    print('|---|---|---|---|---|---|---|---|---|---|')
    pair = merge(S['W4'], S['W5']) if 'W4' in S and 'W5' in S else None
    for t, s in S.items():
        a, b = s['A'], s['B']
        h = harm(pair) if pair and t in ('W4', 'W5') else harm(s)
        h = (['W4+W5 pair: ' + x for x in h] if t in ('W4', 'W5') else h) or ['none']
        sc = lambda v: f'{v:.1f}' if v is not None else 'n/a'
        print(f'| {t} | {a["n"]} | {a["cost"]:.3f} / {b["cost"]:.3f} ({100 * (b["cost"] / a["cost"] - 1):+.0f}%) | '
              f'{a["sec"]:.0f} / {b["sec"]:.0f} ({100 * (b["sec"] / a["sec"] - 1):+.0f}%) | {a["calls"]:.1f} / {b["calls"]:.1f} | '
              f'{a["correct"]} / {b["correct"]} | {a["acc"]} / {b["acc"]} | {sc(a["score"])} / {sc(b["score"])} | '
              f'{s["pref"]["A"]} / {s["pref"]["B"]} / {s["pref"]["tie"]} | {"; ".join(h)} |')


if __name__ == '__main__':
    main(sys.argv[1:])
