"""Finite controls for PS222. Python 3, exact integer and rational arithmetic."""
from fractions import Fraction as Q
from itertools import product
from math import comb, factorial, prod


def contact():
    # Two oriented cubes sharing face 0. P is projection onto closed faces.
    B = ((1, -1, 1, -1, 1, -1, 0, 0, 0, 0, 0),
         (-1, 0, 0, 0, 0, 0, 1, -1, 1, -1, 1))
    I = range(len(B[0]))
    lo, off, hi = (sum(x * y for x, y in zip(B[i], B[j]))
                   for i, j in ((0, 0), (0, 1), (1, 1)))
    d = lo * hi - off * off
    inv = ((hi, -off), (-off, lo))
    A = [[d * (i == j) - sum(B[k][i] * inv[k][l] * B[l][j]
                               for k, l in product(range(2), repeat=2))
          for j in I] for i in I]  # A = d P
    assert all(sum(row[i] * A[i][j] for i in I) == 0 for row in B for j in I)
    assert all(sum(A[i][k] * A[k][j] for k in I) == d * A[i][j]
               for i, j in product(I, repeat=2))

    # Verify both differentiated equations on all point triples. The cube
    # source and the three differentiated-slot sources are evaluated apart.
    errors = [0, 0, 0]
    for a, b, c in product(I, repeat=3):
        cube = [-d * A[i][a] * A[i][b] * A[i][c] for i in I]
        direct = [-d * d * sum((i == j) * A[j][k] * A[j][l]
                            for j, k, l in ((a, b, c), (b, c, a), (c, a, b)))
                  for i in I]
        bulk, legs = [], []
        for i in I:
            p = (i, a, b, c)
            bulk.append(sum(prod(A[w][z] for z in p) for w in I))
            legs.append(d * sum(prod(A[u][v] for n, v in enumerate(p) if n != m)
                                for m, u in enumerate(p)))
        for j, T in enumerate(([x - y for x, y in zip(bulk, legs)], bulk,
                               [-y for y in legs])):
            if any(sum(row[i] * (T[i] - cube[i]) for i in I) for row in B):
                errors[j] += 1
            if any(sum(row[i] * (T[i] - direct[i]) for i in I) for row in A):
                errors[j] += 1
    assert errors[0] == 0 and all(e > 0 for e in errors[1:])
    return errors


def cube_sign():
    # Multiply (sqrt(1-e^2 x^2), e x) as complex pairs through order 3.
    for x in product((-2, 0, 1), repeat=6):
        r2 = i1 = i3 = Q(0)
        for t in x:
            r2, i1, i3 = (r2 - Q(t * t, 2) - i1 * t,
                           i1 + t, i3 + r2 * t - i1 * Q(t * t, 2))
        assert i1 == sum(x)
        assert 6 * i3 == sum(t ** 3 for t in x) - sum(x) ** 3


def powers(contact_removed=True, pair_gain=True):
    # All permitted residual degrees of the two Wick blocks. The finite
    # truncation uses only bounded moments (exponent 0) outside its range.
    inf, top = 1000, 26
    B = [Q(0)] * (top + 6)
    M = B.copy()
    B[1] = inf

    def replacement(k, common):
        bounds = [9]  # remainder after the fourth coefficient
        for n, deriv in product(range(1, 5), range(2)):
            new, old = n + 1 - deriv, k - 1 - deriv
            if common and n == 1 and deriv:
                continue
            for internal in range(new // 2 + 1):
                if n == 1 and internal:
                    continue
                for across in range(min(new - 2 * internal, old) + 1):
                    if common and n == 1 and across:
                        continue
                    j = old + new - 2 * (internal + across)
                    if common and contact_removed and (k, n, j) == (4, 2, 0):
                        continue
                    if n == 1:
                        price = 1 + deriv + across
                    elif k == n + 2 and not j:
                        price = 3 * n
                    else:
                        price = 2 * n - 1 + int(pair_gain and bool(
                            deriv or internal or across))
                    bounds.append(price + B[j])
        return min(bounds)

    def raw(k):
        if k == 1:
            return inf
        if k % 2:
            return (M[k - 1] + M[k + 1]) / 2
        return M[k]

    for _ in range(40):
        b, m = B.copy(), M.copy()
        for k in range(2, top + 1):
            sub = min(4 * n + raw(k - 2 * n) for n in range(1, k // 2 + 1))
            b[k] = max(B[k], min(replacement(k, False), sub, raw(k)))
            if not k % 2:
                m[k] = max(M[k], min(replacement(k, True), sub))
        if (b, m) == (B, M):
            break
        B, M = b, m
    return tuple(map(str, B[2:8])), tuple(map(str, M[2:8:2]))


def spectrum():
    # Positive expansion around the upper endpoint, checked also by
    # integrating the alternating monomials about the lower endpoint.
    def moment(q, t):
        value = 8 * q ** (t + 1) * sum(
            comb(7, j) * (1 - q) ** (7 - j) * q ** j * factorial(j)
            / prod(range(t + 1, t + j + 2)) for j in range(8))
        assert value == 8 * sum((-1)**j * comb(7, j) * q ** (t + j + 1)
                                / (t + j + 1) for j in range(8))
        return value

    R, m = 4, 128
    ratios = []
    for q in (Q(1), 1 - Q(1, m), 1 - Q(1, R)):
        assert 1 - moment(q, 0) == (1 - q) ** 8
        a, b = moment(q, 2 * m), moment(q, 3 * m)
        ratios.append(b / a)
        assert 0 < b / a <= q ** m
        if q == 1:
            assert b / a == Q(prod(range(2*m+1, 2*m+9)), prod(range(3*m+1, 3*m+9)))
        if q == 1 - Q(1, R):
            atom = Q(1, R ** 8)
            assert (b + atom) / (a + atom) > Q(99, 100)
    assert ratios[0] > ratios[1] > Q(1, 100) > Q(1, 10**12) > ratios[2]
    return [10**6 * r.numerator // r.denominator for r in ratios]


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    print("contact errors (full, missing legs, missing bulk)", contact())
    cube_sign()
    point, smooth = powers()
    print("point 2..7", point, "smooth 2,4,6", smooth)
    print("missing contact", powers(False)[1], "no pair gain", powers(True, False)[1])
    assert all(Q(v) >= e for v, e in zip(point, (4, 3, 5, 7, 6, 6)))
    assert all(Q(v) >= e for v, e in zip(smooth, (4, 8, 7)))
    assert Q(powers(False)[1][1]) < 8 and Q(powers(True, False)[1][0]) < 4
    print("ratio floors in millionths (full, physical cut, early cut)", spectrum())
