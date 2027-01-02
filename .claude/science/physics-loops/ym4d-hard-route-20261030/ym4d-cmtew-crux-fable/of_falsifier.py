#!/usr/bin/env python3
"""Falsifier for Theorem OF (row 2431, cmtew-crux-fable).  Guide only, never a proof step.

Criteria (fixed before the run, see the output file, 2.3):
  FAIL if some sample with max_i l_i <= 1/100 has A(2p) > 68 l^2 or e_3 > 37 l^2 (l = max_i l_i).

Part A: exact families (mpmath, 60 digits).
  F1: Z(V) = 1 + sum_k m_k u_k^(V/V0), V = volume, integer m_k >= 1  (volume-law weights).
  F2: independent binary planes: log Z = sum over plane orientations of
      (number of parallel planes) * log(1 + t^(area)).
Part B: adversarial search over abstract values G on the grid {1,2,4}^4 of period multiples,
  subject to non-negativity of every drop and to the four uses of Step S made in the proof.
  Reports the largest A(2p)/l^2 found; the proof predicts sup = 67.72.. at l = 1/100.
"""
import itertools, random, resource, sys
import mpmath as mp
import numpy as np
from scipy.optimize import minimize

mp.mp.dps = 60
random.seed(20261211)
np.random.seed(20261211)

def rss_ok():
    r = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    if r > 2 * 1024**3:
        sys.exit("RSS above 2 GB, stop")

# ---------------- Part A ----------------
def check(G, p, tag, stats):
    a, x, y, z = p
    P2 = (2*a, 2*x, 2*y, 2*z)
    P4 = (4*a, 4*x, 4*y, 4*z)
    ls = [2*G((a, 2*x, 2*y, 2*z)) - G(P2), 2*G((2*a, x, 2*y, 2*z)) - G(P2),
          2*G((2*a, 2*x, y, 2*z)) - G(P2), 2*G((2*a, 2*x, 2*y, z)) - G(P2)]
    l = max(ls)
    if not (0 < l <= mp.mpf(1)/100):
        return
    A = 16*G(P2) - G(P4)
    e3 = 2*G((4*a, 4*x, 4*y, 2*z)) - G(P4)
    stats['n'] += 1
    rA, r3 = A/l**2, e3/l**2
    stats['maxA'] = max(stats['maxA'], rA)
    stats['max3'] = max(stats['max3'], r3)
    if A > 68*l**2 or e3 > 37*l**2 or min(ls) < 0:
        stats['fail'] += 1
        print("FAIL", tag, p, mp.nstr(l, 8), mp.nstr(rA, 8), mp.nstr(r3, 8))

def run_A():
    stats = dict(n=0, fail=0, maxA=mp.mpf(0), max3=mp.mpf(0))
    # F1: weights u_k at the volume V0 = 8*vol(p) (the volume of the shapes in the last folds)
    for trial in range(4000):
        p = tuple(random.choice([3, 4, 5, 6]) for _ in range(4))
        V0 = 8 * p[0]*p[1]*p[2]*p[3]
        K = random.choice([1, 1, 2, 3, 5])
        ms = [random.choice([1, 1, 1, 2, 3, 7, 50]) for _ in range(K)]
        us = [mp.mpf(10)**(-random.uniform(2.3, 6)) for _ in range(K)]
        def G(q, ms=ms, us=us, V0=V0):
            V = q[0]*q[1]*q[2]*q[3]
            return mp.log(1 + sum(m * u**(mp.mpf(V)/V0) for m, u in zip(ms, us)))
        check(G, p, "F1", stats)
    # F2: binary planes, log Z = sum_{mu<nu} (prod of the two other periods) log(1 + t^(x_mu x_nu))
    for trial in range(4000):
        p = tuple(random.choice([3, 4, 5]) for _ in range(4))
        t = mp.mpf(random.uniform(0.55, 0.97))
        def G(q, t=t):
            s = mp.mpf(0)
            for mu, nu in itertools.combinations(range(4), 2):
                others = [q[i] for i in range(4) if i not in (mu, nu)]
                s += others[0]*others[1] * mp.log(1 + t**(q[mu]*q[nu]))
            return s
        check(G, p, "F2", stats)
    print("Part A: samples in range %d, failures %d, max A(2p)/l^2 = %s, max e3/l^2 = %s"
          % (stats['n'], stats['fail'], mp.nstr(stats['maxA'], 8), mp.nstr(stats['max3'], 8)))
    return stats['fail']

# ---------------- Part B ----------------
idx = {s: i for i, s in enumerate(itertools.product(range(3), repeat=4))}  # exponents of 2
def val(g, s):
    return g[idx[tuple(s)]]
def dbl(s, i):
    t = list(s); t[i] += 1; return tuple(t)
def drop(g, s, i):
    return 2*val(g, s) - val(g, dbl(s, i))

drops = [(s, i) for s in idx for i in range(4) if s[i] <= 1]
L0 = 0.01
def lastfolds(g):
    return [drop(g, tuple(1 if j != i else 0 for j in range(4)), i) for i in range(4)]
def A2(g):
    return 16*val(g, (1, 1, 1, 1)) - val(g, (2, 2, 2, 2))
steps = [((0, 1, 1, 1), 0), ((2, 0, 1, 1), 1), ((2, 2, 0, 1), 2), ((2, 2, 2, 0), 3)]
cons = [{'type': 'ineq', 'fun': (lambda g, s=s, i=i: drop(g, s, i))} for (s, i) in drops]
cons += [{'type': 'ineq', 'fun': (lambda g, i=i: L0 - lastfolds(g)[i])} for i in range(4)]
cons += [{'type': 'ineq',
          'fun': (lambda g, s=s, i=i: 0.55*drop(g, s, i)**2 - drop(g, dbl(s, i), i))}
         for (s, i) in steps]

def run_B(nstart=40):
    best = -1.0
    for k in range(nstart):
        f = np.random.uniform(0.5, 2.0)
        g0 = np.array([f * 2.0**sum(s) for s in idx]) * (1 + 1e-3*np.random.randn(len(idx)))
        res = minimize(lambda g: -A2(g), g0, constraints=cons, method='SLSQP',
                       options={'maxiter': 2000, 'ftol': 1e-15})
        g = res.x
        viol = min([c['fun'](g) for c in cons])
        if viol > -1e-9:
            l = max(lastfolds(g))
            if l > 1e-6:
                best = max(best, A2(g)/l**2)
        rss_ok()
    print("Part B: largest feasible A(2p)/l^2 found = %.6f (proof bound 67.7246.. at l = 1/100; theorem constant 68)" % best)
    return best

if __name__ == "__main__":
    fa = run_A()
    b = run_B()
    print("VERDICT:", "FAIL" if (fa > 0 or b > 68.0) else "PASS (guide only)")
