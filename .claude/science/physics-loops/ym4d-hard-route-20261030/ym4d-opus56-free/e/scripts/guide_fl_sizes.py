# GUIDE: does allowing m levels (Theorem FL) lower the box size needed for SU(2)?  Gas model of guide_sizes.py, aspect 2 (time n, side L = 2n).
# e_{m+1}(w) by Newton's identities from the power sums p_j = Z(jn)/Z(n)^j, in 80-digit decimal arithmetic, for the finite set of particles with n E < 24.
import math
from decimal import Decimal as D, getcontext
getcontext().prec = 80
def particles(L, ecut):
    R = range(-6, 7); out = []
    p2 = [(2 * math.pi / L) ** 2 * (a * a + b * b + c * c) for a in R for b in R for c in R]
    for m, g in ((3.78, 1), (5.45, 5), (6.1, 1), (6.0, 1)):
        for q in p2:
            e = math.sqrt(m * m + q)
            if e < ecut: out += [e] * g
    q2 = [(2 * math.pi / L) ** 2 * (a * a + b * b) for a in R for b in R]
    for mult, k in ((3, 1.0), (3, math.sqrt(2)), (1, math.sqrt(3))):
        l = k * L; x = 1 - 2 * math.pi / (3 * l * l)
        if x <= 0: return None
        for q in q2:
            e = math.sqrt(l * l * x + q)
            if e < ecut: out += [e] * mult
    return out
def esym(L, M=9):
    n = L / 2
    ps = particles(L, 24.0 / n)
    if ps is None: return None
    from collections import Counter
    c = Counter(round(n * e, 12) for e in ps)
    q = {e: (-D(e)).exp() for e in c}
    logZ = []
    for j in range(1, M + 1):
        logZ.append(-sum(mult * (D(1) - q[e] ** j).ln() for e, mult in c.items()))
    p = [None] + [(logZ[j - 1] - j * logZ[0]).exp() for j in range(1, M + 1)]
    E = [D(1)]
    for r in range(1, M + 1):
        E.append(sum((-1) ** (i - 1) * E[r - i] * p[i] for i in range(1, r + 1)) / r)
    return E
ceil = {1: 7.65e-2, 2: 1.363e-3, 3: 1.122e-5, 4: 5.183e-8, 8: 3.91e-19}
if __name__ == '__main__':
    grid = [1.5 + 0.1 * i for i in range(41)]
    tab = [(L, esym(L)) for L in grid]
    for m in ceil:
        ok = [L for L, E in tab if E is not None and float(E[m + 1]) <= ceil[m]]
        print('m', m, 'ceiling', ceil[m], ' first side 2n with e_{m+1} below it:', min(ok) if ok else None)
    for L, E in tab[::5]:
        if E: print('%.1f' % L, ' '.join('%.2e' % float(E[m + 1]) for m in ceil))
