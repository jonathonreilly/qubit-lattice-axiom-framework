"""Aggregate the prespecified decisions and contrast intervals, from saved cells."""
from analyze import CODES, CUTS, REPLICA, SIZES, SUMMARY, guard, write
import csv
import itertools


def read(name):
    with (SUMMARY/name).open() as f:
        return list(csv.DictReader(f))


def num(row, *names):
    return tuple(float(row[k]) for k in names)


cuts = {(int(r['code']),int(r['n']),r['cut']): float(r['E']) for r in read('cuts.csv')}
haar = read('haar.csv')
decisions, diagnostics, trends = [], [], []
medians = {}


def diag(code, n, name, rows):
    worst = max(rows, key=lambda r: float(r['z']))
    diagnostics.append(dict(code=code,n=n,comparison=name,count=len(rows),
                            max_z=worst['z'],source=worst['source'],
                            failed=sum(float(r['z'])>5 for r in rows)))


for code,n in itertools.product(CODES, SIZES):
    guard()
    obs = read(f"estimates_{code}_{n}.csv")
    checks = read(f"checks_{code}_{n}.csv")
    used_sides = (2*n,n,2*(n+1),n+1)
    used_haar = [r for r in haar if int(r['source'].split('=')[1]) in used_sides]
    diag(code,n,'haar',used_haar)
    for label in sorted({r['test'] for r in checks}):
        diag(code,n,label,[r for r in checks if r['test']==label])
    ok = all(float(r['z'])<=5 for r in checks+used_haar)
    for cut in (*CUTS,'band'):
        records = [r for r in obs if r['cut']==cut]
        starts = [r for r in records if r['start'] in ('cold','hot')]
        pooled = next(r for r in records if r['start']=='pooled')
        if cut=='p50':
            medians[code,n] = pooled
        same_sign = [k for k in ('plus','minus')
                     if all(float(r[k])-5*float(r[k+'_se'])>0 for r in starts)]
        inside = all(float(r['margin_lo'])>0 for r in starts)
        decision = 'unresolved'
        if ok and same_sign:
            decision = 'outside '+same_sign[0]
        elif ok and inside:
            decision = 'inside'
        decisions.append(dict(code=code,n=n,cut=cut,E=cuts.get((code,n,cut),''),
                              diagnostics=ok,decision=decision,**{
                                  k: pooled[k] for k in ('prob','X','X_se','P','B','H','H_se',
                                                         'margin','margin_lo','margin_hi')}))

pairs = [((a,n),(b,n)) for n in (2,3) for a,b in ((22,40),(40,80),(22,80))]
pairs += [((c,2),(c,3)) for c in CODES]
for a,b in ([] if REPLICA else pairs):
    m1,l1,h1 = num(medians[a],'margin','margin_lo','margin_hi')
    m2,l2,h2 = num(medians[b],'margin','margin_lo','margin_hi')
    trends.append(dict(code1=a[0],n1=a[1],code2=b[0],n2=b[1],delta=m2-m1,
                       lo=l2-h1,hi=h2-l1))
write('decision.csv',decisions)
write('diagnostics.csv',diagnostics)
if trends:
    write('trend.csv',trends)
