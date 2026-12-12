"""Random test: for nonbacktracking cyclic words, sum_u (s_u-1) >= sum_patches (3a+2b-4)_+/2 (patch-distinguished visits)."""
import sys, random
sys.path.insert(0, '.')
from geom import *
from collections import defaultdict
random.seed(3)
def endpoints(l): return {l[0], add(l[0], l[1])}
def square_centre(p, l):
    t = other_selected(p, l)
    common = endpoints(l) & endpoints(t)
    return next(iter(common)) if common else None
worst = 10**9; n_ok = 0
for trial in range(4000):
    # random nonbacktracking walk biased to revisit: confine to a small box by rejection
    l0 = ((0, 0, 0, 0), 0)
    assert selected(l0)
    walk = [l0]; plaqs = []
    q = None
    n = random.choice([20, 40, 80, 160])
    for _ in range(n):
        opts = [(p, t) for p, t in arcs(walk[-1]) if p != q]
        # prefer staying near origin
        opts.sort(key=lambda pt: sum(abs(c) for c in pt[1][0]) + random.random()*3)
        p, t = opts[0] if random.random() < 0.7 else random.choice(opts)
        plaqs.append(p); walk.append(t); q = p
    # open path: vertices walk[0..n], edges plaqs[0..n-1]; visits = positions 0..n
    visits = defaultdict(int)
    for l in walk: visits[l] += 1
    D = sum(s - 1 for s in visits.values())
    # maximal runs in squares
    runs = []
    k = 0
    while k < len(plaqs):
        c = square_centre(plaqs[k], walk[k])
        if c is None: k += 1; continue
        j = k
        while j + 1 < len(plaqs) and square_centre(plaqs[j+1], walk[j+1]) == c: j += 1
        entr, ex = walk[k], walk[j+1]
        steps = j - k + 1
        if entr == ex: kind = 'ret'
        elif steps % 2 == 1: kind = 'adj'
        else: kind = 'opp'
        runs.append((c, kind))
        k = j + 1
    ab = defaultdict(lambda: [0, 0])
    for c, kind in runs:
        if kind == 'opp': ab[c][0] += 1
        elif kind == 'adj': ab[c][1] += 1
    bound2 = sum(max(3*a + 2*b - 4, 0) for a, b in ab.values())  # twice the exponent
    assert 2*D >= bound2, (trial, D, bound2)
    worst = min(worst, 2*D - bound2); n_ok += 1
print('visit inequality held on', n_ok, 'random open paths; min slack (2D - bound) =', worst)
