"""Referee A: exact checks of the two commutators used in Section 3 and in its (EB)-free variant.
Standard library only. Exact rational arithmetic, no floating point.

Free field at time 0: canonical pairs phi(x), pi(x) with i[pi(x), phi(y)] = delta(x-y) (hbar = 1).
For a quadratic operator Q = int xi^a(x) T_{0a}(x) with T_{0a} = pi d_a phi the commutator acts as a derivation:
    i[Q, phi(y)] = xi^a d_a phi (y),     i[Q, pi(y)] = d_a (xi^a pi)(y).
So i[Q, T_{0k}(y)] is computed from these two rules by the product rule (c-numbers drop out because T is Wick ordered
and the point-split vacuum value is translation and rotation invariant).

We take polynomial test configurations phi, pi (classical symbols are enough: the identity is linear in each factor)
and compare both sides as polynomials.

(1) translation charge xi = e_j :        i[Q_j, T_{0k}] = d_j T_{0k}                      (used in Step 1 through (Q1))
(2) rotation charge xi = x_i e_j - x_j e_i : i[B_ij, T_{0k}](0) = delta_ki T_{0j}(0) - delta_kj T_{0i}(0)   (no derivative)
"""
from fractions import Fraction as F
from itertools import product
import random

random.seed(7)
DEG = 3


class P:                                     # polynomials in x_1, x_2, x_3
    def __init__(s, d=None):
        s.d = {k: v for k, v in (d or {}).items() if v != 0}

    def __add__(a, b):
        r = dict(a.d)
        for k, v in b.d.items():
            r[k] = r.get(k, 0) + v
        return P(r)

    def __neg__(a):
        return P({k: -v for k, v in a.d.items()})

    def __sub__(a, b):
        return a + (-b)

    def __mul__(a, b):
        r = {}
        for k, v in a.d.items():
            for l, w in b.d.items():
                m = tuple(i + j for i, j in zip(k, l))
                r[m] = r.get(m, 0) + v * w
        return P(r)

    def diff(a, j):
        r = {}
        for k, v in a.d.items():
            if k[j]:
                m = list(k)
                m[j] -= 1
                r[tuple(m)] = r.get(tuple(m), 0) + v * k[j]
        return P(r)

    def at0(a):
        return a.d.get((0, 0, 0), F(0))

    def __eq__(a, b):
        return a.d == b.d


def rnd():
    return P({k: F(random.randint(-9, 9), random.randint(1, 5)) for k in product(range(DEG + 1), repeat=3) if sum(k) <= DEG})


def x(i):
    k = [0, 0, 0]
    k[i] = 1
    return P({tuple(k): F(1)})


ONE, ZERO = P({(0, 0, 0): F(1)}), P()


def act(xi, phi, pi, k):
    """i[Q_xi, pi d_k phi] by the two rules above."""
    dphi = ZERO
    dpi = ZERO
    for a in range(3):
        dphi = dphi + xi[a] * phi.diff(a)
        dpi = dpi + (xi[a] * pi).diff(a)
    return dpi * phi.diff(k) + pi * dphi.diff(k)


ok1 = ok2 = 0
for _ in range(20):
    phi, pi = rnd(), rnd()
    T = [pi * phi.diff(a) for a in range(3)]
    for j in range(3):
        xi = [ONE if a == j else ZERO for a in range(3)]
        for k in range(3):
            assert act(xi, phi, pi, k) == T[k].diff(j)
            ok1 += 1
    for i in range(3):
        for j in range(3):
            if i == j:
                continue
            xi = [ZERO] * 3
            xi[j] = xi[j] + x(i)
            xi[i] = xi[i] - x(j)
            for k in range(3):
                lhs = act(xi, phi, pi, k)
                orb = x(i) * T[k].diff(j) - x(j) * T[k].diff(i)
                spin = (T[j] if k == i else ZERO) - (T[i] if k == j else ZERO)
                assert lhs == orb + spin
                assert lhs.at0() == spin.at0()
                ok2 += 1
print("translation charge: i[Q_j, T_0k] = d_j T_0k                                   verified in", ok1, "exact cases")
print("rotation charge:    i[B_ij, T_0k] = (x_i d_j - x_j d_i) T_0k + d_ki T_0j - d_kj T_0i  verified in", ok2, "exact cases")
print("at the origin the orbital part is 0, so a rotation returns the field itself, a translation only its derivative")

# induction of the (EB)-free variant: t' <= C lam^4 (t^2 + (L 2^(n-2))^(-N)), lam = L 4^n, claim t_n <= c L^-4 2^(-8n)
from math import log2


def add(a, b):
    m = max(a, b)
    return m + log2(2 ** (a - m) + 2 ** (b - m))


for C, N in [(1e3, 18), (1e30, 18), (1e60, 41)]:
    lc = -9 - log2(C)
    lL = max(0.0, (log2(C) + 2 * N + 9 - lc) / (N - 8))
    t, worst = lc - 4 * lL, -1e9
    for n in range(300):
        t = log2(C) + 4 * (lL + 2 * n) + add(2 * t, -N * (lL + n - 2))
        worst = max(worst, t - (lc - 4 * lL - 8 * (n + 1)))
    print("rotation variant, C = %.0e, N = %d: max log2(t_n / claimed bound) over 300 steps = %.3f (must be <= 0)" % (C, N, worst))
