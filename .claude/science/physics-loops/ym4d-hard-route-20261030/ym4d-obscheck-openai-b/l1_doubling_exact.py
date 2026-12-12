"""Row 2025, item L1: exact replay of the finite parts of check 1983's dyadic bound.

(a) The operator identity J* A_R^2 J = 6 I + A_{R'} (check 1983, L56-L62), on cubic
    tori of side N = 6 and N = 8, for connections R_xy w = a w b^{-1} with exact
    rational unit quaternions a, b (so R_xy is in SO(4), R_yx = R_xy^T). Exact
    Fractions only. This replays the identity on instances; the proof is the
    path count by hand, recorded in library/gap-obscheck-openai-b-opus.md.
(b) The recursion inequality a_{k+1}^2 <= 6 + a_k for a_k = 3(1 - 5^-k), k < 60,
    the hand identity 25t(9t-3) - 9(5t-1)^2 = 15t - 9, and the comparisons
    372/125 > 3000/1011 and 124*1011 > 125*1000.
(c) The box count of check 1991: an oriented edge of a torus of side 2n lies in
    exactly (n-2)(n-1)^2 translates of a box of n-1 sites per direction (n = 3..7).
Run: nice python3 -I l1_doubling_exact.py   (seconds; no floats in any test)
"""
from fractions import Fraction as Fr
from math import isqrt
import itertools
import random

# integer quadruples whose square sum is a perfect square
QUADS = [(1, 2, 2, 4), (2, 3, 6, 0), (1, 4, 8, 0), (2, 4, 5, 6), (3, 0, 4, 0), (1, 0, 0, 0),
         (2, 1, 2, 4), (4, 2, 1, 2), (6, 2, 3, 0), (0, 4, 1, 8)]


def unit(q, signs):
    n2 = sum(c * c for c in q)
    r = isqrt(n2)
    assert r * r == n2
    return tuple(Fr(s * c, r) for s, c in zip(signs, q))


def qmul(p, q):
    a1, b1, c1, d1 = p
    a2, b2, c2, d2 = q
    return (a1 * a2 - b1 * b2 - c1 * c2 - d1 * d2, a1 * b2 + b1 * a2 + c1 * d2 - d1 * c2,
            a1 * c2 - b1 * d2 + c1 * a2 + d1 * b2, a1 * d2 + b1 * c2 - c1 * b2 + d1 * a2)


def qconj(q):
    return (q[0], -q[1], -q[2], -q[3])


def matrix(a, b):
    """4x4 matrix of w -> a w b^{-1} (b a unit quaternion, so b^{-1} = conj b)."""
    cols = []
    for k in range(4):
        e = tuple(Fr(int(i == k)) for i in range(4))
        cols.append(qmul(qmul(a, e), qconj(b)))
    return tuple(tuple(cols[j][i] for j in range(4)) for i in range(4))


def mm(A, B):
    return tuple(tuple(sum(A[i][k] * B[k][j] for k in range(4)) for j in range(4)) for i in range(4))


def tr(A):
    return tuple(tuple(A[j][i] for j in range(4)) for i in range(4))


def add(A, B):
    return tuple(tuple(A[i][j] + B[i][j] for j in range(4)) for i in range(4))


I4 = tuple(tuple(Fr(int(i == j)) for j in range(4)) for i in range(4))
Z4 = tuple(tuple(Fr(0) for _ in range(4)) for _ in range(4))
SIX = tuple(tuple(6 * I4[i][j] for j in range(4)) for i in range(4))


def random_unit(rng):
    q = list(rng.choice(QUADS))
    rng.shuffle(q)
    return unit(q, [rng.choice((1, -1)) for _ in range(4)])


def shift(x, i, s, N):
    return tuple((x[k] + s * (k == i)) % N for k in range(3))


def check_identity(N, rng):
    sites = list(itertools.product(range(N), repeat=3))
    R = {}
    for x in sites:
        for i in range(3):
            y = shift(x, i, 1, N)
            M = matrix(random_unit(rng), random_unit(rng))
            assert mm(M, tr(M)) == I4
            R[(x, y)] = M
            R[(y, x)] = tr(M)

    def nbrs(x):
        return [shift(x, i, s, N) for i in range(3) for s in (1, -1)]

    for x in sites:
        assert len(set(nbrs(x))) == 6
    even = [x for x in sites if all(c % 2 == 0 for c in x)]
    lhs = {}
    for x in even:
        for y in nbrs(x):
            for z in nbrs(y):
                if all(c % 2 == 0 for c in z):
                    lhs[(x, z)] = add(lhs.get((x, z), Z4), mm(R[(x, y)], R[(y, z)]))
    rhs = {}
    for x in even:
        rhs[(x, x)] = add(rhs.get((x, x), Z4), SIX)
        for i in range(3):
            for s in (1, -1):
                y = shift(x, i, s, N)
                z = shift(x, i, 2 * s, N)
                rhs[(x, z)] = add(rhs.get((x, z), Z4), mm(R[(x, y)], R[(y, z)]))
    keys = set(lhs) | set(rhs)
    assert all(lhs.get(k, Z4) == rhs.get(k, Z4) for k in keys)
    for (x, z), M in rhs.items():
        if x != z:
            assert mm(M, tr(M)) == I4 and rhs[(z, x)] == tr(M)
    return len(keys)


def check_recursion(K=60):
    for k in range(K):
        a_k = 3 * (1 - Fr(1, 5 ** k))
        a_k1 = 3 * (1 - Fr(1, 5 ** (k + 1)))
        assert 0 <= a_k1 and a_k1 * a_k1 <= 6 + a_k
        t = 5 ** k
        assert 25 * t * (9 * t - 3) - 9 * (5 * t - 1) ** 2 == 15 * t - 9
    a3 = 3 * (1 - Fr(1, 125))
    assert a3 == Fr(372, 125) and a3 > Fr(3000, 1011)
    assert 124 * 1011 > 125 * 1000 and 372 * 1011 > 3000 * 125
    out = {}
    for beta in (Fr(1011, 1000), Fr(101, 100), Fr(51, 50), Fr(11, 10)):
        j = 0
        while not (3 * (1 - Fr(1, 5 ** j)) * beta > 3):
            j += 1
        out[str(beta)] = j
    return out


def check_box_count():
    for n in range(3, 8):
        M = 2 * n
        for i in range(3):
            x = (0, 0, 0)
            y = shift(x, i, 1, M)
            count = 0
            for c in itertools.product(range(M), repeat=3):
                if all(((x[k] - c[k]) % M) < n - 1 and ((y[k] - c[k]) % M) < n - 1 for k in range(3)):
                    count += 1
            assert count == (n - 2) * (n - 1) ** 2, (n, i, count)


if __name__ == "__main__":
    rng = random.Random(2025)
    for N in (6, 8):
        for trial in range(2):
            k = check_identity(N, rng)
            print(f"identity J*A^2J = 6I + A_R' exact: side {N}, trial {trial}, {k} blocks compared: OK")
    print("recursion a_(k+1)^2 <= 6 + a_k for k < 60 and 372/125 > 3000/1011: OK;",
          "least j with 3(1-5^-j) beta > 3:", check_recursion())
    check_box_count()
    print("box count (n-2)(n-1)^2 for n = 3..7: OK")
