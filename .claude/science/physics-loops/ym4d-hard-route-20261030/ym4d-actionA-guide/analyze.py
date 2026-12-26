"""Read individual Wilson actions. Run cuts for all cells before measuring marks."""
import argparse
import csv
import ctypes
import functools
import math
import os
import resource
import time
from pathlib import Path

REPLICA = os.environ.get("ACTIONA_REPLICATION") == "1"
ROOT = Path(__file__).resolve().parent
DATA = (ROOT/"replication" if REPLICA else ROOT)/"data"
SUMMARY = DATA.parent / "summary"
START = time.monotonic()
SYSCTL = ctypes.CDLL(None).sysctlbyname
MIN_FREE = 100


def guard(initial=False):
    global MIN_FREE
    value = ctypes.c_int()
    size = ctypes.c_size_t(ctypes.sizeof(value))
    if SYSCTL(b"kern.memorystatus_level", ctypes.byref(value), ctypes.byref(size), None, 0):
        raise RuntimeError("memory sensor")
    MIN_FREE = min(MIN_FREE, value.value)
    if value.value < (50 if initial else 40) or resource.getrusage(resource.RUSAGE_SELF).ru_maxrss > 2e9:
        raise RuntimeError("memory stop")
    if time.monotonic() - START > 1090:
        raise RuntimeError("time stop")


guard(initial=True)
import numpy as np
from scipy.special import erfcx, gammainc

D = 11 * math.log(2) / (3 * math.pi**2)
C = 49 - 4 * math.log(8 / (3 * math.pi**3)) + 3 * math.log(math.pi**2.5 / 2)
CODES = (22,) if REPLICA else (22, 40, 80)
SIZES = (2,) if REPLICA else (2, 3)
TAG = 2052 if REPLICA else 2051
CUTS = ("p20", "p50", "p80")
DRAWS = 32768
BLOCKS = 32


def write(name, rows):
    SUMMARY.mkdir(exist_ok=True)
    with (SUMMARY / name).open("w", newline="") as f:
        out = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        out.writeheader()
        out.writerows(rows)


@functools.lru_cache(maxsize=96)
def series(code, side, start, half, copy):
    name = f"B{code}_b{side}_s{start}_h{half}_c{copy}.csv.gz"
    raw = np.genfromtxt(DATA / name, delimiter=",", skip_header=1)
    expected = {8: 2048, 6: 4096}.get(side, 16384)
    if REPLICA:
        expected *= 8
    if raw.shape != (expected, 2) or not np.isfinite(raw[:, 0]).all():
        raise ValueError(name)
    winding = raw[::16, 1]
    if not np.isfinite(winding).all() or np.any((winding < 0) | (winding > 1.00000001)):
        raise ValueError("invalid winding")
    if np.any((raw[:, 0] < 0) | (raw[:, 0] > 12*side**4)):
        raise ValueError("action outside physical range")
    return raw[:, 0].reshape(BLOCKS, -1), winding.reshape(BLOCKS, -1)


def sides(n):
    return (2*n, n, 2*(n+1), n+1)


def tuples(code, n, start, half):
    boxes = sides(n)
    weight = (n/(n+1))**4
    coeff = (1, -1, -weight, weight)
    rng = np.random.default_rng([TAG, code, n, start, half])
    for k in range(BLOCKS):
        guard()
        total = np.zeros(DRAWS)
        mark = np.zeros(DRAWS)
        for i, b in enumerate(boxes):
            pair = []
            for j in range(2):
                block = series(code, b, start, half, j)[0][k]
                pair.append(block[rng.integers(len(block), size=DRAWS)])
            diff = pair[0]-pair[1]
            total += pair[0]+pair[1]
            mark += (coeff[i]/2)*diff**2
            if i == 0:
                null = diff
        yield total, mark, null


def freeze():
    rows = []
    for code in CODES:
        for n in SIZES:
            totals = np.concatenate([s for start in (0, 1)
                                     for s, _, _ in tuples(code, n, start, 0)])
            W = 2*sum(b**4 for b in sides(n))
            T = 16*(C + 6*math.log(code/10)/n)*W/(code/10)
            for label, energy in zip(CUTS, np.quantile(totals, [.2, .5, .8])):
                assert math.exp(-2) < energy < T
                rows.append(dict(code=code, n=n, cut=label, E=energy, T=T))
    write("cuts.csv", rows)


def cdfs(gap, u):
    z = u*np.maximum(gap, 0.)
    p = (3*D/u**3)*gammainc(3, z)
    t = np.minimum(1., z)
    g = np.zeros_like(t)
    mask = t > 0
    v = 1-np.log(t[mask])
    g[mask] = (t[mask]/u)**2*(1/np.sqrt(v)-math.sqrt(2*math.pi)*erfcx(np.sqrt(2*v)))
    return p, (3*D/(32*u))*g


def blocks_at(code, n, start, half, cuts):
    bycut = {k: [] for k in (*CUTS, "band")}
    for s, q, null in tuples(code, n, start, half):
        points = []
        for energy in cuts:
            inc = s <= energy
            p, b = cdfs(energy-s, code/10)
            points.append(np.array([inc.mean(), (q*inc).mean(), p.mean(),
                                    b.mean(), (null*inc).mean()]))
        band = points[2] - points[0]
        # For a band the triangle inequality uses the SUM of the two allowances.
        band[3] = points[2][3] + points[0][3]
        for key, point in zip(bycut, [*points, band]):
            bycut[key].append(point)
    result = {}
    for key, x in bycut.items():
        prob, mark, pole, budget, null = np.asarray(x).T
        h = mark+pole
        result[key] = dict(prob=prob, X=mark, P=pole, B=budget, H=h,
                           plus=h-budget, minus=-h-budget, null=null)
    return result


def estimate(x):
    return x.mean(), max(x.std(ddof=1)/math.sqrt(BLOCKS),
                         x.reshape(-1, 2).mean(axis=1).std(ddof=1)/math.sqrt(BLOCKS/2))


def pooled(values):
    means, errors = zip(*(estimate(x) for x in values))
    return sum(means)/len(means), math.hypot(*errors)/len(errors)


def check(checks, label, a, reference=(0., 0.), **details):
    z = abs(a[0]-reference[0])/math.hypot(a[1], reference[1])
    checks.append(dict(test=label, source=','.join(f"{k}={v}" for k,v in details.items()), z=z))


def haar():
    rows = []
    for b in ((2, 3, 4, 6) if REPLICA else (2, 3, 4, 6, 8)):
        guard()
        raw = np.genfromtxt(DATA/f"haar_{b}.csv.gz", delimiter=",", skip_header=1)[:,0]
        mean = 6*b**4
        for key, vals, target in [('mean', raw, mean), ('variance', (raw-mean)**2, mean/4)]:
            check(rows, key, estimate(vals.reshape(BLOCKS, -1).mean(axis=1)), (target, 0.), b=b)
    write("haar.csv", rows)


def measure(code, n):
    with (SUMMARY/"cuts.csv").open() as f:
        cuts = [float(r["E"]) for r in csv.DictReader(f) if int(r["code"])==code and int(r["n"])==n]
    assert len(cuts)==3
    checks = []
    for side in sides(n):
        for copy in range(2):
            for i, obs in enumerate(("action", "winding2")):
                avg = {(s,h): estimate(series(code,side,s,h,copy)[i].mean(axis=1))
                       for s in (0,1) for h in (0,1)}
                for j in (0,1):
                    check(checks, obs+'_starts', avg[0,j], avg[1,j], side=side, copy=copy, half=j)
                    check(checks, obs+'_halves', avg[j,0], avg[j,1], side=side, copy=copy, start=j)
    curves = {(s,h): blocks_at(code,n,s,h,cuts) for s in (0,1) for h in (0,1)}
    table, batch = [], []
    for cut in (*CUTS, "band"):
        for s in (0,1):
            check(checks,"mark_halves", estimate(curves[s,0][cut]["X"]),
                  estimate(curves[s,1][cut]["X"]), start=s, cut=cut)
            check(checks,"mark_starts", estimate(curves[0,s][cut]["X"]),
                  estimate(curves[1,s][cut]["X"]), half=s, cut=cut)
            if cut != 'band':
                check(checks,"null", estimate(curves[s,1][cut]["null"]), start=s, cut=cut)
            for j in range(BLOCKS):
                batch.append(dict(cut=cut,start=s,block=j,
                                  **{k:v[j] for k,v in curves[s,1][cut].items()}))
        starts = [curves[s,1][cut] for s in (0,1)]
        for label, group in [('cold', starts[:1]), ('hot', starts[1:]), ('pooled', starts)]:
            fields = {k: pooled([r[k] for r in group]) for k in starts[0]}
            row = dict(code=code,n=n,cut=cut,start=label)
            for key, (mean,se) in fields.items():
                row[key], row[key+'_se'] = mean,se
            row["margin"] = row["B"]-abs(row["H"])
            row["margin_lo"] = -max(row[k]+5*row[k+"_se"] for k in ("plus","minus"))
            row["margin_hi"] = min(row["B"]+5*row["B_se"],
                                   -max(row[k]-5*row[k+"_se"] for k in ("plus","minus")))
            table.append(row)
    suffix = f"{code}_{n}.csv"
    write("blocks_"+suffix,batch)
    write("estimates_"+suffix,table)
    write("checks_"+suffix,checks)


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("mode",choices=("cuts","haar","cell"))
    p.add_argument("cell",type=int,nargs="*")
    args = p.parse_args()
    if args.mode=="cuts":
        freeze()
    elif args.mode=="haar":
        haar()
    else:
        measure(*args.cell)
    guard()
    print(args.mode, *args.cell, "seconds", round(time.monotonic()-START,2),
          "min_free_pct", MIN_FREE)
