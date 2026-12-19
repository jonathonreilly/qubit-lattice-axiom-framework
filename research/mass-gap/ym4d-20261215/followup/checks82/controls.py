"""Finite controls for round 82. No sampled fields and no inferred gap."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, factorial, fsum, log
import os
import resource
import sys


def resources():
    assert sys.flags.optimize == 0
    assert os.getpriority(os.PRIO_PROCESS, 0) >= 10
    for name in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS",
                 "VECLIB_MAXIMUM_THREADS"):
        assert os.environ[name] == "1"
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    assert peak * (1 if sys.platform == "darwin" else 1024) < 1_500_000_000


def poly_product(poly, other):
    ans = defaultdict(int)
    for (a, b), x in poly.items():
        for (c, d), y in other.items():
            ans[a+c, b+d] += x*y
    return dict(ans)


def shifted(poly, x, y):
    ans = defaultdict(int)
    for (a, b), v in poly.items():
        for i, j in product(range(a+1), range(b+1)):
            ans[i, j] += v * comb(a, i)*comb(b, j) * x**(a-i)*y**(b-j)
    return dict(ans)


def polynomial():
    # Compare (3) to coefficients of g(z) exp(beta*y.z) in the feature basis.
    # At x=0 only the finite support of g is needed on the other side.
    count = wrong = 0
    for beta, t, m in product((1, 3, 7), (Q(-1, 2), Q(1, 3)), (1, 2, 3)):
        factor = {(0, 0): 1, (1, 1): t/m, (0, 1): -t/m, (2, 0): t/(2*m)}
        g = {(0, 0): 1}
        for _ in range(m):
            g = poly_product(g, factor)
        for y, z in [(Q(1), Q(0)), (Q(-3, 5), Q(4, 5)), (Q(0), Q(-1))]:
            exp_coeff = {(i, j): (beta*y)**i * (beta*z)**j /
                         (factorial(i)*factorial(j))
                         for i in range(2*m+1) for j in range(m+1)}
            direct = poly_product(g, exp_coeff)
            deriv = shifted(g, y, z)

            def pairing(coeff):
                return sum(v*coeff[a, b]*factorial(a)*factorial(b)/beta**(a+b)
                           for (a, b), v in g.items())

            assert pairing(deriv) == pairing(direct)
            wrong += pairing(direct) != pairing(g)
            count += 1
    assert wrong > 0
    print(f"PO82  exact bivariate feature pairings {count}, repeated end fails {wrong}")


def mul(x, y):
    a, b, c, d = x
    e, f, g, h = y
    return (a*e-b*f-c*g-d*h, a*f+b*e+c*h-d*g,
            a*g-b*h+c*e+d*f, a*h+b*g-c*f+d*e)


def inv(x):
    return (x[0], -x[1], -x[2], -x[3])


def plaquette():
    # Each vertex enters quadratically. Signed basis units match that Haar
    # moment exactly. The independent signs cancel on the full cycle.
    basis = [tuple(int(i == j) for i in range(4)) for j in range(4)]
    inputs = [basis[0], basis[2], (Q(1, 2),)*4, (Q(-3, 5), Q(4, 5), 0, 0)]
    count = nonzero = 0
    for h in inputs:
        raw = [basis[0]]*3 + [h]
        sums = defaultdict(int)
        for v in product(basis, repeat=4):
            edges = [mul(mul(v[i], raw[i]), inv(v[(i+1) % 4])) for i in range(4)]
            terms = [[(j, a) for j, a in enumerate(edge) if a] for edge in edges]
            for (i, a), (j, b), (k, c), (l, d) in product(*terms):
                sums[i, j, k, l] += a*b*c*d
        for idx in product(range(4), repeat=4):
            a, b, c, d = (basis[j] for j in idx)
            expected = mul(mul(a, b), mul(c, d))[0]*h[0]
            assert Q(sums[idx], 256) == Q(expected, 64)
            nonzero += expected != 0
            count += 1
    for m in range(1, 4):
        for subset in combinations(range(4), m):
            total = 0
            for signs in product((-1, 1), repeat=4):
                term = 1
                for i in subset:
                    term *= signs[i]*signs[(i+1) % 4]
                total += term
            assert total == 0
    print(f"BT82  exact cycle contractions {count}, nonzero {nonzero}, proper subsets 14")


def normalize(weights):
    z = sum(weights.values())
    return {x: Q(p, z) for x, p in weights.items()}


def marginal(prob, keys):
    ans = defaultdict(int)
    for x, p in prob.items():
        ans[tuple(x[i] for i in keys)] += p
    return dict(ans)


def divergence(p, q):
    return fsum(float(v)*log(v/q[x]) for x, v in p.items())


def entropy(prob, *keys):
    return -fsum(float(v)*log(v) for v in marginal(prob, keys).values())


def mm(a, b):
    return [[sum(x*y for x, y in zip(row, col, strict=True))
             for col in zip(*b, strict=True)] for row in a]


def trace(a):
    return sum(row[i] for i, row in enumerate(a))


def circle():
    # Positive Gram transfer and a selection changing both pins and both
    # observations. Compare raw four-cycle enumeration to shorter traces.
    tol = 2e-12
    k = [[5, 2, 1], [2, 6, 2], [1, 2, 4]]
    checks = 0
    min_defect = 1.
    for depth in (1, 2, 4):
        if depth > 1:
            k = mm(k, k)
        k2 = mm(k, k)
        k4 = mm(k2, k2)
        k6 = mm(k4, k2)
        raw = {(a, b, c, d): k[a][b]*k[b][c]*k[c][d]*k[d][a]
               for a, b, c, d in product(range(3), repeat=4)}
        assert sum(raw.values()) == trace(k4)
        u = normalize(raw)
        p = normalize({(a, b): k[a][b]**2 for a, b in product(range(3), repeat=2)})
        pair = marginal(u, (0, 1))
        assert sum(v*v/p[x] for x, v in pair.items()) == Q(
            trace(k2) * trace(k6), trace(k4)**2)
        for (a, c), v in marginal(u, (0, 2)).items():
            assert v == Q(k2[a][c]**2, trace(k4))
            h2 = Q(k2[a][c]**2, k2[a][a]*k2[c][c])
            assert 0 < h2 <= 1
        for strength in (1, 3, 9):
            for tilt in (0, 2, 9):
                base = {}
                bias = {}
                for x, mass in u.items():
                    for y, z in product(range(3), repeat=2):
                        key = x+(y, z)
                        base[key] = mass*Q((1+strength*(x[0] == y)) *
                                           (1+strength*(x[1] == z)), (3+strength)**2)
                        bias[key] = base[key]*(1+tilt*(y == x[2] and z == x[3]))
                w = normalize(bias)
                cost = divergence(w, base)
                h = lambda *idx: entropy(w, *idx)
                information = lambda i, j: h(i)+h(j)-h(i, j)
                gap = (information(4, 5) - information(4, 1)
                       - information(0, 5) + information(0, 1))
                assert gap >= -2*cost-tol
                if tilt == 0:
                    min_defect = min(min_defect, information(4, 1)-information(4, 5))
                cond = h(0, 1, 3)+h(2, 1, 3)-h(1, 3)-h(0, 1, 2, 3)
                assert -tol <= cond <= cost+tol
                for i, j, a, b in [(0, 1, 2, 3), (0, 2, 1, 3), (0, 3, 1, 2)]:
                    total = sum(h(r) for r in range(4))-h(0, 1, 2, 3)
                    across = h(i, j)+h(a, b)-h(i, j, a, b)
                    assert abs(total-across-information(i, j)-information(a, b)) < tol
                checks += 1
        resources()
    assert min_defect > tol
    print(f"ST82  HP82  finite tilted channel laws {checks}, three partitions per law")
    print(f"HP82  minimum one-heated minus two-heated pair information {min_defect:.9g}")


if __name__ == "__main__":
    resources()
    polynomial()
    plaquette()
    circle()
    resources()
