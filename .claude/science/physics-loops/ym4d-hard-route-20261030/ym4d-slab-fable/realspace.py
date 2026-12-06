"""Independent real-space check.

The Hessian is built directly from the link variables: every plaquette is a
product of four quaternions exp(+-u) B, and second derivatives in the link
tangents are computed by inserting basis quaternions into the word.  No
Baker-Campbell-Hausdorff expansion, no colour split, no Fourier transform is
used.  theta-dependence is carried by exact rational jets (Fraction) to order
theta^2.  The gauge slice is different from the Fourier code: temporal links
are 1 except the last layer W(x) = exp(w(x)), and w(x0) = 0 at one site
(instead of sum_x w = 0).

Output: H1(D,n) = (D/n^3) * (1/2) [ tr(G A2) - tr(G A1 G A1) ] on the slice.
"""
import sys
from fractions import Fraction as Fr
import numpy as np


class J:
    """Rational jet a + b th + c th^2."""
    __slots__ = ("a", "b", "c")

    def __init__(self, a=0, b=0, c=0):
        self.a, self.b, self.c = Fr(a), Fr(b), Fr(c)

    def __add__(self, o):
        return J(self.a + o.a, self.b + o.b, self.c + o.c)

    def __sub__(self, o):
        return J(self.a - o.a, self.b - o.b, self.c - o.c)

    def __neg__(self):
        return J(-self.a, -self.b, -self.c)

    def __mul__(self, o):
        return J(self.a * o.a, self.a * o.b + self.b * o.a,
                 self.a * o.c + self.b * o.b + self.c * o.a)


ZERO, ONE = J(0), J(1)


class Q:
    """Quaternion with jet components (w, x, y, z)."""
    __slots__ = ("q",)

    def __init__(self, w, x, y, z):
        self.q = (w, x, y, z)

    def __mul__(self, o):
        a1, b1, c1, d1 = self.q
        a2, b2, c2, d2 = o.q
        return Q(a1 * a2 - b1 * b2 - c1 * c2 - d1 * d2,
                 a1 * b2 + b1 * a2 + c1 * d2 - d1 * c2,
                 a1 * c2 - b1 * d2 + c1 * a2 + d1 * b2,
                 a1 * d2 + b1 * c2 - c1 * b2 + d1 * a2)

    def conj(self):
        a, b, c, d = self.q
        return Q(a, -b, -c, -d)

    def neg(self):
        a, b, c, d = self.q
        return Q(-a, -b, -c, -d)


QONE = Q(ONE, ZERO, ZERO, ZERO)
E = [Q(ZERO, ONE, ZERO, ZERO), Q(ZERO, ZERO, ONE, ZERO), Q(ZERO, ZERO, ZERO, ONE)]


def Bq(alpha):
    """exp(alpha*theta*X), X = first imaginary unit, as a jet quaternion."""
    alpha = Fr(alpha)
    return Q(J(1, 0, -alpha * alpha / 2), J(0, alpha, 0), ZERO, ZERO)


def plaquette_hessian(links):
    """links: list of 4 entries (free, sign, B) in word order.  Forward link =
    exp(u) B, inverse link = B^{-1} exp(-u).  Returns dict
    ((i,a),(j,b)) -> jet of d^2/du_i^a du_j^b of [1 - Re(word)] at u = 0,
    for free links only (symmetric: both orders are filled)."""
    base = [B if sg > 0 else B.conj() for (_, sg, B) in links]

    def ins(i, a):
        _, sg, B = links[i]
        return E[a] * B if sg > 0 else (B.conj() * E[a]).neg()

    def word(repl):
        w = QONE
        for i in range(4):
            w = w * (repl[i] if i in repl else base[i])
        return w.q[0]

    H = {}
    P = word({})
    for i in range(4):
        if not links[i][0]:
            continue
        # same link: second derivative of exp(u) is -delta_ab
        for a in range(3):
            H[((i, a), (i, a))] = P  # -Re(-word) = +Re(word)
        for j in range(i + 1, 4):
            if not links[j][0]:
                continue
            for a in range(3):
                for b in range(3):
                    v = -word({i: ins(i, a), j: ins(j, b)})
                    H[((i, a), (j, b))] = v
                    H[((j, b), (i, a))] = v
    return H


def build(D, n):
    """Global A0, A1, A2 (float arrays; entries are exact rationals with small
    denominators) on the slice variables."""
    sites = [(x, y, z) for x in range(n) for y in range(n) for z in range(n)]
    sidx = {s: i for i, s in enumerate(sites)}
    V = len(sites)
    x0 = 0
    # variable blocks: w(x) x != x0 ; u_i(x,t), t = 1..D-1
    def wblk(x):
        i = sidx[x]
        return None if i == x0 else (i - 1 if i > x0 else i)
    nw = V - 1

    def ublk(i, x, t):
        if t <= 0 or t >= D:
            return None
        return nw + ((t - 1) * 3 + i) * V + sidx[x]

    nb = nw + 3 * (D - 1) * V
    N = 3 * nb
    A = [np.zeros((N, N)) for _ in range(3)]

    def shift(x, i):
        y = list(x)
        y[i] = (y[i] + 1) % n
        return tuple(y)

    def Bsp(i, t):
        return Bq(Fr(t, D)) if i == 0 else QONE

    cache = {}

    def add(key, links, blocks):
        if key not in cache:
            cache[key] = plaquette_hessian(links)
        for ((i, a), (j, b)), v in cache[key].items():
            bi, bj = blocks[i], blocks[j]
            r, c = 3 * bi + a, 3 * bj + b
            A[0][r, c] += float(v.a)
            A[1][r, c] += float(v.b)
            A[2][r, c] += float(2 * v.c)

    for x in sites:
        for t in range(D):
            for i in range(3):
                # temporal plaquette: V(x,t) U_i(x,t+1) V(x+i,t)^-1 U_i(x,t)^-1
                xi = shift(x, i)
                tb1 = wblk(x) if t == D - 1 else None
                tb2 = wblk(xi) if t == D - 1 else None
                blocks = [tb1, ublk(i, x, t + 1), tb2, ublk(i, x, t)]
                links = [(blocks[0] is not None, +1, QONE),
                         (blocks[1] is not None, +1, Bsp(i, t + 1)),
                         (blocks[2] is not None, -1, QONE),
                         (blocks[3] is not None, -1, Bsp(i, t))]
                key = ("t", i, t, tuple(l[0] for l in links))
                add(key, links, blocks)
        for t in range(1, D):
            for i in range(3):
                for j in range(i + 1, 3):
                    # U_i(x) U_j(x+i) U_i(x+j)^-1 U_j(x)^-1
                    blocks = [ublk(i, x, t), ublk(j, shift(x, i), t),
                              ublk(i, shift(x, j), t), ublk(j, x, t)]
                    links = [(True, +1, Bsp(i, t)), (True, +1, Bsp(j, t)),
                             (True, -1, Bsp(i, t)), (True, -1, Bsp(j, t))]
                    add(("s", i, j, t), links, blocks)
    return A


def H1_real(D, n):
    A0, A1, A2 = build(D, n)
    if A0.shape[0] == 0:
        return 0.0, 0.0, 0.0
    G = np.linalg.inv(A0)
    direct = 0.5 * np.sum(G * A2)
    GA1 = G @ A1
    var = 0.5 * np.sum(GA1 * GA1.T)
    f = D / n ** 3
    return f * (direct - var), f * direct, f * var


if __name__ == "__main__":
    cases = [(int(a), int(b)) for a, b in (s.split(",") for s in sys.argv[1:])]
    for D, n in cases:
        h, d, v = H1_real(D, n)
        print("real-space D=%d n=%d: H1=%.12f (direct %.12f, variance %.12f)" % (D, n, h, d, v), flush=True)
