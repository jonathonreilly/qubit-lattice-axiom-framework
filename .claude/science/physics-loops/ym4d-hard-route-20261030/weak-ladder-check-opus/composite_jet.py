"""Float guide: the second t-variation of the actual nonlinear U(1) nine-block
row on the actual lift (1), compared with -sum_s rho_s (stage-weighted rows).

Truncated series in (t, eps) with t^3 = eps^2 = 0.  The block is evaluated as
the real composite: unit-normalised inner means on every intermediate bond,
then the unit-normalised outer mean.  Angles use the formal
arg = (log I - log I~)/(2i), exact for real fields and linear in eps.
Usage: python3 composite_jet.py p
"""
import itertools as it
import sys
import numpy as np
from trace_check import stage_coeffs, evaluate

d = 4
AX = range(d)
NU = {0: 1, 1: 0}


def paths(mu):
    out = []
    for t in it.product((-1, 0, 1), repeat=d):
        used = [i for i in AX if t[i]]
        orders = list(it.permutations(used))
        for order in orders:
            pos = [0] * d
            walk = []
            for i in order:
                if t[i] > 0:
                    walk.append((+1, i, tuple(pos))); pos[i] += 1
                else:
                    pos[i] -= 1; walk.append((-1, i, tuple(pos)))
            steps = list(walk)
            for k in range(3):
                p = list(pos); p[mu] += k
                steps.append((+1, mu, tuple(p)))
            for (s, i, p) in walk:
                p2 = list(p); p2[mu] += 3
                steps.append((-s, i, tuple(p2)))
            out.append((1.0 / (3 ** d * len(orders)), steps))
    return out


PATHS = {mu: paths(mu) for mu in AX}


def mul(x, y):
    z = np.zeros((3, 2), complex)
    for a in range(3):
        for b in range(2):
            if x[a, b] == 0:
                continue
            for a2 in range(3 - a):
                for b2 in range(2 - b):
                    z[a + a2, b + b2] += x[a, b] * y[a2, b2]
    return z


def log1(I):
    dl = I.copy(); dl[0, 0] -= 1
    d2 = mul(dl, dl); d3 = mul(d2, dl)
    return dl - d2 / 2 + d3 / 3


def expi(th):
    x = 1j * th
    x2 = mul(x, x); x3 = mul(x2, x)
    e = x + x2 / 2 + x3 / 6
    e[0, 0] += 1
    return e


def argmean(items):
    """items: list of (weight, angle series). Returns formal arg of the mean."""
    I = sum(p * expi(th) for p, th in items)
    It = sum(p * expi(-th) for p, th in items)
    return (log1(I) - log1(It)) / 2j


def lift(p, N=9):
    z = np.exp(1j * p)
    den = N ** 2 - (N ** 2 - 1) * abs(z - 1) ** 2 / 6
    e = lambda j: (z - 1) * z ** j / den
    w = {}
    r0 = (N - 1) // 2
    for j in range(-2, 4):
        slopes = [e(j - 1) + (k / N) * (e(j) - e(j - 1)) for k in range(1, N)]
        vals = [0]
        for s in slopes:
            vals.append(vals[-1] + s)
        c = (z ** j - sum(vals)) / N
        for r in range(-r0, r0 + 1):
            w[N * j + r] = vals[r + r0] + c
    return w


def run(p, q, jtest):
    W = lift(p)
    total = {0: 0, 1: 0}
    lin = {}
    for probe in (np.real, np.imag):
        A = lambda x, i: probe(W[x[0]]) if i == 1 else 0.0
        h = lambda x, i: np.exp(1j * np.dot(q, x)) if i == jtest else 0.0
        cache = {}

        def inner(y, i):
            key = (y, i)
            if key not in cache:
                items = []
                for pw, steps in PATHS[i]:
                    al = be = 0
                    for s, dr, pos in steps:
                        x = tuple(3 * y[c] + pos[c] for c in AX)
                        al += s * A(x, dr); be += s * h(x, dr)
                    th = np.zeros((3, 2), complex); th[1, 0] = al; th[0, 1] = be
                    items.append((pw, th))
                cache[key] = argmean(items)
            return cache[key]

        for mu in (0, 1):
            items = []
            for pw, steps in PATHS[mu]:
                th = np.zeros((3, 2), complex)
                for s, dr, pos in steps:
                    th = th + s * inner(tuple(pos), dr)
                items.append((pw, th))
            F = argmean(items)
            total[mu] += 2 * F[2, 1]
            lin[(probe.__name__, mu)] = F[1, 0]
    return total, lin


def predict(q, jtest):
    C = stage_coeffs()
    Sin = evaluate(C, [np.array([qq]) for qq in q]).reshape(1 + d, d, d)
    Sout = evaluate(C, [np.array([3 * qq]) for qq in q]).reshape(1 + d, d, d)
    out = {}
    for mu in (0, 1):
        outer = (Sout[1 + NU[mu], mu, :] @ Sin[0])[jtest]
        innr = sum(Sout[0][mu, m2] * Sin[1 + NU[m2], m2, jtest] for m2 in (0, 1))
        out[mu] = (-(outer / 9 + innr / 729), -outer / 9, -innr / 729)
    return out


if __name__ == '__main__':
    p = float(sys.argv[1])
    rng = np.random.default_rng(7)
    for trial in range(2):
        q = rng.uniform(-np.pi, np.pi, d)
        jtest = trial % 2
        tot, lin = run(p, q, jtest)
        pr = predict(q, jtest)
        s = abs(np.exp(1j * p) - 1) ** 2
        print(f"p={p} q={np.round(q,3)} j={jtest} linear rows {[(k, np.round(v,6)) for k,v in lin.items()]}")
        for mu in (0, 1):
            jt = tot[mu] / s
            print(f"  row {mu}: jet/|z-1|^2 = {jt:.4e} prediction = {pr[mu][0]:.4e} "
                  f"(outer {pr[mu][1]:.3e}, inner {pr[mu][2]:.3e}); rel diff {abs(jt-pr[mu][0])/abs(pr[mu][0]):.2e}; "
                  f"inner share {abs(pr[mu][2])/abs(pr[mu][0]):.2e}")
