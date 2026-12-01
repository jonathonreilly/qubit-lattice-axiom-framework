"""Direct batch-sum check of the two selected four-box readouts."""
import csv
import itertools
import math
from pathlib import Path
import statistics as st
import sys
import numpy as np

WEIGHTS = {4: 1, 2: -1, 6: -(2/3)**4, 3: (2/3)**4}
STARTS = tuple(itertools.product(range(2), repeat=2))


def group(series, k):
    width = len(series)//k
    return [st.fmean(series[i:i+width]) for i in range(0,len(series),width)]


def read(path):
    with path.open() as f:
        return list(csv.DictReader(f))


def compare(tests, label, val, se, recorded, error_key='se', factor=1):
    old = float(recorded['mean'])
    old_se = float(recorded[error_key])/factor
    for x,y in ((val,old),(se,old_se)):
        if not math.isclose(x,y,rel_tol=1e-8,abs_tol=2e-10):
            raise ValueError((label,x,y))
    tests.append((label,val,se,abs(val-old),abs(se-old_se)))


def check(folder, tests):
    arr = np.load(folder/'block-means.npz', allow_pickle=False)
    sums, errors = [], []
    for side,c in WEIGHTS.items():
        for hot,half in STARTS:
            a = arr[f'b{side}_B1024_f2_h{hot}_s{half}']
            first, second = list(a[:,2]), list(a[:,4])
            bias = st.variance(group(first,16))/16
            value = (st.fmean(second)-st.fmean(first)**2+bias)/1024**2
            error = 0
            for k in (8,16,32):
                mx, mxx = group(first,k), group(second,k)
                deletes = []
                for i in range(k):
                    x = st.fmean(mx[:i]+mx[i+1:])
                    xx = st.fmean(mxx[:i]+mxx[i+1:])
                    deletes.append((xx-x*x)/1024**2)
                error = max(error,st.stdev(deletes)*(k-1)/math.sqrt(k))
            sums.append(c*value/4)
            errors.append(c*error/4)
    tab = folder/'summary'
    row = next(x for x in read(tab/'results.csv')
               if (x['beta'],x['metric'],x['n'])==('1024','S','2'))
    compare(tests,folder.name+'/S',math.fsum(sums),math.hypot(*errors),row,'five_se',5)
    if not (tab/'windows.csv').exists():
        return
    # Full electric interval. All endpoint contributions are linear in the stored
    # electric flip-square and mean ray energy. Group them before taking errors.
    coeff = {16:1/(120*48),64:-(1/48+1/192)/120,256:1/(120*192)}
    endpoints = read(tab/'window_splits.csv')
    for bound in ('low','high'):
        sums, errors = [], []
        for side,c in WEIGHTS.items():
            upper = (c>0)==(bound=='high')
            for b in coeff:
                edge = (1/120 if b==16 else -1/120 if b==256 else 0)
                for f in (0,2):
                    v = coeff[b]*b*b/2 if f==0 else 0
                    u = edge if upper and f==0 else -edge if not upper and f==2 else 0
                    if not u and not v:
                        continue
                    for hot,half in STARTS:
                        a = arr[f'b{side}_B{b}_f{f}_h{hot}_s{half}']
                        series = list(2*c*(v*a[:,10]+u*a[:,14]/b)/4)
                        sums.append(st.fmean(series))
                        errors.append(max(st.stdev(group(series,k))/math.sqrt(k)
                                          for k in (8,16,32)))
        row = next(x for x in endpoints if
                   (x['a'],x['n'],x['field'],x['split'],x['bound'])==('16','2','0','all',bound))
        compare(tests,folder.name+'/window_'+bound,math.fsum(sums),math.hypot(*errors),row)


if __name__=='__main__':
    tests = []
    for name in sys.argv[1:]:
        check(Path(name),tests)
    w = csv.writer(sys.stdout)
    w.writerow(('readout','mean','se','abs_mean_difference','abs_se_difference'))
    w.writerows(tests)
