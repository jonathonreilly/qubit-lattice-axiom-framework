"""Analyze chain block means. Invoke via analysis.sh at the repository root."""
from dataclasses import dataclass
from pathlib import Path
import csv
import itertools
import math
import sys
import numpy as np

SIDES = (2, 3, 4, 6, 8)
STARTS = tuple(itertools.product(range(2), repeat=2))  # hot, held-out
POLE = 11 * math.log(2) / (math.pi**2 * 16**3)
LIMIT = 7 * POLE / 1536


def statistics(row, beta, field):
    """Accept one or a stack of rows. The trailing axis holds block means."""
    _, _, x, y, xx, xy, yy, xxy, xyy, xxyy, z, zx, zxx, wind, ray, mag = row[..., :16].T
    vx = xx - x*x
    scale = beta or 1
    if field == 2:
        response = vx / scale**2
    elif field == 0:
        cov_zx = zx-z*x
        cum_zxx = zxx-z*xx-2*x*cov_zx
        response = vx / scale**2 + z - 2*cov_zx + cum_zxx/2
    else:
        p = 1-field/2
        vy = yy-y*y
        cov = xy-x*y
        k21 = xxy-y*xx-2*x*cov
        k12 = xyy-x*yy-2*y*cov
        central22 = (xxyy-2*x*xyy-2*y*xxy+x*x*yy+y*y*xx
                     +4*x*y*xy-3*(x*y)**2)
        k22 = central22-vx*vy-2*cov**2
        response = (vx+2*p*cov-p*k21+p*p*(vy-2*k12+k22/2))/scale**2
    return np.array([response, ray/scale, wind, mag/scale]).T


def jackknife(blocks, beta, field, statistic=statistics):
    full = statistic(blocks.mean(axis=0), beta, field)
    errors = []
    for groups in (8, 16, 32):
        batches = blocks.reshape(groups, -1, blocks.shape[1]).mean(axis=1)
        leave = statistic((groups*batches.mean(axis=0)-batches)/(groups-1), beta, field)
        errors.append((groups-1)/math.sqrt(groups)*leave.std(axis=0, ddof=1))
        if groups == 16:
            center = groups*full-(groups-1)*leave.mean(axis=0)
    return center, np.max(errors, axis=0)


@dataclass(frozen=True)
class Estimate:
    mean: float
    se: float


def combine(terms):
    terms = list(terms)
    return Estimate(sum(c*e.mean for c, e in terms), math.sqrt(sum((c*e.se)**2 for c, e in terms)))


def pool(items, members):
    return combine((1/len(members), items[key]) for key in members)


def splits(items):
    parts = {'all': pool(items, STARTS)}
    for axis, labels in enumerate((('cold', 'hot'), ('first', 'held'))):
        for bit, label in enumerate(labels):
            parts[label] = pool(items, [key for key in STARTS if key[axis] == bit])
    return parts


def split_z(parts):
    def z(left, right):
        difference = combine(((1, parts[left]), (-1, parts[right])))
        return abs(difference.mean)/difference.se if difference.se else (math.inf if difference.mean else 0)
    return max(z('cold', 'hot'), z('first', 'held'))


def save(path, rows):
    if not rows:
        return
    with path.open('w', newline='') as handle:
        out = csv.DictWriter(handle, fieldnames=list(rows[0]))
        out.writeheader()
        out.writerows(rows)


def coeffs(n, m):
    w = (n/m)**4
    return [(2*n, 1), (n, -1), (2*m, -w), (m, w)]


def classify(parts, center, radius, diag, null_ok):
    if not null_ok or diag > 5:
        return 'gate'
    if all(e.mean-5*e.se > center+radius for e in parts.values()):
        return 'above'
    if all(e.mean+5*e.se < center-radius for e in parts.values()):
        return 'below'
    return 'unresolved'


def analyze(data, output, partial=False):
    archive = np.load(data, allow_pickle=False) if data.is_file() else None
    cells, blocks_by_key = {}, {}
    chain_rows, diag_rows, null_rows = [], [], []
    diag = {}
    metrics = ('response', 'ray_mean', 'winding2', 'mag_mean')
    for beta in (0, 16, 64, 256, 1024):
        for field in ((2,) if beta == 0 else (0, 1, 2)):
            for side in SIDES:
                if partial:
                    keys = [f'b{side}_B{beta}_f{field}_h{h}_s{k}' for h,k in STARTS]
                    if not all((key in archive if archive is not None else
                                (data/(key+'.csv.gz')).is_file()) for key in keys):
                        continue
                samples = {name: {} for name in metrics}
                for hot, half in STARTS:
                    key = f'b{side}_B{beta}_f{field}_h{hot}_s{half}'
                    if archive is None:
                        arr = np.loadtxt(data / (key+'.csv.gz'), delimiter=',', skiprows=1)
                        count = 128 if side == 8 else 256
                    else:
                        arr = archive[key]
                        count = 32
                    if arr.shape != (count, 24) or not np.isfinite(arr).all():
                        raise ValueError(f'incomplete cell {key}')
                    blocks_by_key[beta,field,side,hot,half] = arr
                    means, errors = jackknife(arr, beta, field)
                    for name, value, error in zip(metrics, means, errors):
                        est = Estimate(value, error)
                        samples[name][hot, half] = est
                        chain_rows.append(dict(beta=beta, field=field, side=side, hot=hot, half=half,
                                               metric=name, mean=value, se=error))
                cells[beta, field, side] = samples['response']
                for name, four in samples.items():
                    parts = splits(four)
                    diag[beta, field, side, name] = split_z(parts)
                    diag_rows.append(dict(beta=beta, field=field, side=side, metric=name,
                                          mean=parts['all'].mean, se=parts['all'].se,
                                          split_z=split_z(parts)))
                    if beta == 0 and name in ('response', 'ray_mean'):
                        target = (1.5 if name == 'response' else 6)*side**4
                        result = parts['all']
                        null_rows.append(dict(test=f'Haar_{name}_{side}', mean=result.mean,
                                              se=result.se, target=target,
                                              z=abs(result.mean-target)/result.se))
    designs = ((2, 3), (3, 4))
    for n, m in designs:
        weights = coeffs(n, m)
        if not all((0,2,b) in cells for b,_ in weights):
            continue
        per_chain = {key: combine((c, cells[0,2,b][key]) for b,c in weights) for key in STARTS}
        est = pool(per_chain, STARTS)
        null_rows.append(dict(test=f'Haar_contrast_{n}_{m}', mean=est.mean, se=est.se, target=0,
                              z=abs(est.mean)/est.se))
        # Identical auxiliary and physical slots must cancel before any sampling error.
        algebraic = sum(c*cells[0,2,b][0,0].mean for b,c in coeffs(n,n))
        if abs(algebraic) > 1e-10:
            raise ValueError('identical-slot null')
    null_ok = len(null_rows)==12 and all(r['z'] <= 5 for r in null_rows)
    save(output/'null.csv', null_rows)
    save(output/'chains.csv', chain_rows)
    save(output/'diagnostics.csv', diag_rows)
    results, checks = [], []
    for beta in (16, 64, 256, 1024):
        for n, m in designs:
            weights = coeffs(n, m)
            for name, terms, center, radius in (
                ('S', [(2,1)], -POLE, LIMIT),
                ('J0', [(0,1)], 0, 0),
                ('Jhalf', [(1,1)], 0, 0),
                ('I0', [(0,2),(2,-2)], 0, 0),
                ('Ihalf', [(1,2),(2,-2)], 0, 0),
            ):
                if not all((beta,f,b) in cells for b,_ in weights for f,_ in terms):
                    continue
                four = {key: combine((c*factor, cells[beta,f,b][key])
                                     for b,c in weights for f,factor in terms) for key in STARTS}
                parts = splits(four)
                worst = max(diag[beta,f,b,k] for b,_ in weights for f,_ in terms
                            for k in ('ray_mean','winding2'))
                worst = max(worst, split_z(parts))
                est = parts['all']
                for split, e in parts.items():
                    checks.append(dict(beta=beta,n=n,M=m,metric=name,split=split,
                                       mean=e.mean,se=e.se))
                results.append(dict(beta=beta,n=n,M=m,metric=name,mean=est.mean,
                                    five_se=5*est.se,max_gate_z=worst,
                                    decision=classify(parts,center,radius,worst,null_ok),
                                    vs_2H=classify(parts,2*POLE,0,worst,null_ok) if name=='I0' else ''))
    save(output/'results.csv', results)
    save(output/'splits.csv', checks)
    windows(blocks_by_key, diag, null_ok, output)
    shifted_filters(blocks_by_key, diag, null_ok, output)


def window_observable(blocks, beta, field, side, g_weight, energy_weight):
    def read(row, scale, coupling):
        _, _, _, y, _, _, yy, _, _, _, z, _, _, _, ray, mag = row[..., :16].T
        p = 1-coupling/2
        if coupling == 0:
            # The mean part is exactly linear in B and cancels in the secant.
            source_term = scale**2*z/2
        else:
            source_term = -p*mag + p*p*(yy-y*y)/2
        return g_weight*source_term + energy_weight*ray/scale
    value, se = jackknife(blocks, beta, field, read)
    return Estimate(value, se)


def windows(blocks, diagnostics, null_ok, output):
    rows, split_rows = [], []
    for a,b,c in ((16,64,256),(64,256,1024)):
        peak = 2/(c-a)
        secant = {a:peak/(b-a), b:-peak*(1/(b-a)+1/(c-b)), c:peak/(c-b)}
        for field in (0,1):
            for n,m in ((2,3),(3,4)):
                if not all((v,f,side,0,0) in blocks for side,_ in coeffs(n,m)
                           for v in (a,b,c) for f in ((field,) if v==b else (field,2))):
                    continue
                ends = {}
                worst = 0
                for bound in ('low', 'high'):
                    four = {}
                    for hot, half in STARTS:
                        terms = []
                        for side, weight in coeffs(n,m):
                            # Upper endpoint at +weight (lower at -weight) includes
                            # +U_lambda. The opposite endpoint includes -U_isotropic.
                            upper = (weight>0) == (bound=='high')
                            for beta, g in secant.items():
                                u = peak if beta==a else -peak if beta==c else 0
                                for f in (field,2):
                                    gw = g if f==field else 0
                                    ew = (u if upper and f==field else
                                          -u if not upper and f==2 else 0)
                                    if gw==0 and ew==0:
                                        continue
                                    key = beta,f,side,hot,half
                                    est = window_observable(blocks[key], beta, f, side, gw, ew)
                                    terms.append((2*weight,est))
                                    worst = max(worst, *(diagnostics[beta,f,side,k]
                                                for k in ('ray_mean','winding2')))
                        four[hot,half] = combine(terms)
                    ends[bound] = splits(four)
                    worst = max(worst,split_z(ends[bound]))
                    for split, est in ends[bound].items():
                        split_rows.append(dict(a=a,b=b,c=c,n=n,M=m,field=field,bound=bound,
                                               split=split,mean=est.mean,se=est.se))
                lo, hi = ends['low']['all'], ends['high']['all']
                if not null_ok or worst>5:
                    decision = 'gate'
                elif all(e.mean-5*e.se>0 for e in ends['low'].values()):
                    decision = 'positive'
                elif all(e.mean+5*e.se<0 for e in ends['high'].values()):
                    decision = 'negative'
                else:
                    decision = 'unresolved'
                rows.append(dict(a=a,b=b,c=c,n=n,M=m,field=field,lower=lo.mean,
                                 lower_five_se=5*lo.se,upper=hi.mean,upper_five_se=5*hi.se,
                                 max_gate_z=worst,decision=decision))
    save(output/'windows.csv', rows)
    save(output/'window_splits.csv', split_rows)


def shifted_filters(blocks, diagnostics, null_ok, output):
    rows, split_rows = [], []
    pi = math.pi
    C = 49-4*math.log(8/(3*pi**3))+3*math.log(pi**2.5/2)
    a = 11*math.log(2)/(2*pi**2*16)
    for beta in (16,64,256):
        for geom,(n,m) in enumerate(((2,3),(3,4))):
            weights = coeffs(n,m)
            if not all((4*beta,2,side,0,0) in blocks for side,_ in weights):
                continue
            W = 2*sum(side**4 for side,_ in weights)
            tau = 1/(1+16*(C+6*math.log(beta)/n)*W/beta)
            j = math.floor(3*beta/tau+.5)
            y = j*tau
            pole = 11*math.log(2)/(pi**2*(16+y)**3)
            ceiling = a/32*min(1/(4*16**2),1/(2*y**2))+a/(192*4*16**2)
            ess = 1
            per_chain = {}
            def weighted(row, scale, field):
                k = 16+4*geom
                w, wx, wxx, ww = row[..., k:k+4].T
                return (wxx/w-(wx/w)**2)/scale**2
            for hot,half in STARTS:
                terms = []
                for side,c in weights:
                    arr = blocks[4*beta,2,side,hot,half]
                    mean = arr.mean(axis=0)
                    start = 16+4*geom
                    ess = min(ess,mean[start]**2/mean[start+3])
                    val, se = jackknife(arr,4*beta,2,weighted)
                    terms.append((c,Estimate(val,se)))
                per_chain[hot,half] = combine(terms)
            parts = splits(per_chain)
            worst = max(diagnostics[4*beta,2,side,k] for side,_ in weights
                        for k in ('ray_mean','winding2'))
            worst = max(worst,split_z(parts))
            est = parts['all']
            for split,e in parts.items():
                split_rows.append(dict(beta=beta,n=n,M=m,split=split,mean=e.mean,se=e.se))
            rows.append(dict(beta=beta,n=n,M=m,tau=tau,j=j,y=y,delta=y-3*beta,
                             mean=est.mean,residual=est.mean+pole,five_se=5*est.se,
                             pole=pole,ceiling=ceiling,min_weight_ess_fraction=ess,
                             max_gate_z=worst,decision=classify(parts,-pole,ceiling,worst,null_ok)))
    save(output/'shifted.csv', rows)
    save(output/'shifted_splits.csv', split_rows)


if __name__ == '__main__':
    data, output = map(Path, sys.argv[1:3])
    output.mkdir(parents=True, exist_ok=True)
    analyze(data, output, partial=sys.argv[3:] == ["--partial"])
