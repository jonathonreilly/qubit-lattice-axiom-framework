"""Finite algebra checks for HI125. Python standard library. No sampling."""
from fractions import Fraction as Fr
from math import acosh, cos, cosh, exp, isclose, log, pi, sinh, tanh


def close(x, y):
    assert isclose(x, y, abs_tol=2e-10, rel_tol=2e-10), (x, y)


def det_and_solve(matrix, rhs):
    """Positive definite systems, unreordered pivots."""
    rows = [list(row) + [y] for row, y in zip(matrix, rhs, strict=True)]
    det = 1
    for j, row in enumerate(rows):
        pivot = row[j]
        assert pivot > 0
        det *= pivot
        rows[j] = [x / pivot for x in row]
        for i, other in enumerate(rows):
            if i != j and other[j]:
                rows[i] = [x - other[j] * y for x, y in zip(other, rows[j])]
    return det, [row[-1] for row in rows]


def loops():
    # Every induced subgraph of C6, compared using rational determinants.
    n, k = 6, Fr(2, 5)
    all_dets = []
    for mask in range(1 << n):
        ids = [i for i in range(n) if (mask >> i) & 1]
        mat = [[Fr(i == j) - k * ((i-j) % n in (1, n-1)) for j in ids]
               for i in ids]
        det, _ = det_and_solve(mat, [Fr(0)] * len(ids))
        all_dets.append(det)
    full = all_dets[-1]
    assert all(d ** n >= full ** mask.bit_count()
               for mask, d in enumerate(all_dets))
    assert all_dets[3] ** n > full ** 2  # reversed comparison fails


def thermal():
    # Temporal inverse and determinant at fixed transverse lattice momentum.
    L, s, b = 16, 32, 4
    k = 1 / (8 + L ** -2)
    alias_direct, alias_formula, same_plane = 0, 0, 0
    for z in range(b):
        p = 2*pi*z/b
        a = 1/k - 2*(cos(p)+2)
        E = acosh(a/2)
        mat = [[k*(a*(i == j)-((i-j) % L in (1, L-1)))
                for j in range(L)] for i in range(L)]
        det, col = det_and_solve(mat, [1]+[0]*(L-1))
        close(log(det), L*(log(k)+E)+2*log(1-exp(-L*E)))
        v = 1/(2*k*sinh(E)*tanh(L*E/2))
        close(col[0], v)
        close(col[L//2], v/cosh(L*E/2))
        # Project onto two spatial grids by direct double summation.
        alias_direct += col[L//2] * (b/s)**2 * sum(
            cos(p*(x-y)) for x in range(0,s,b) for y in range(1,s,b))
        alias_formula += v/cosh(L*E/2)*cos(p)
        same_plane += col[L//2]
        if z == 0:
            assert abs(v - 1/(2*k*sinh(E))) > 1  # omitted windings
    close(alias_direct, alias_formula)
    assert abs(same_plane-alias_direct) > 1e-5  # omitted translation
    H = lambda j, e: -log(1-exp(-j*e))
    for energy in (1/L, 1.0):
        assert 2*H(L, energy) > H(2*L, energy)
        assert H(L-2, energy) > (1-2/L)*H(L, energy)
    assert H(L, 1/L) > 1000*H(L, 1.0)


def bridge():
    for b, w in [(4, 7), (7, 9)]:
        a = 2 + 1/31**2 + 2*(1-cos(pi/b))
        E = acosh(a/2)
        n = 2*w-1
        mat = [[a*(i == j)-(abs(i-j) == 1) for j in range(n)]
               for i in range(n)]
        _, sol = det_and_solve(mat, [1]+[0]*(n-1))
        close(sol[w-1], 1/(2*cosh(w*E)))
        assert abs(sol[w-1]-1/(2*cosh(2*w*E))) > 1e-4


def tilt():
    # A reversible hidden bit. The stationary one-arc law is an equality
    # tilt for the true two-arc law. All probabilities precede the logs.
    for p, r in [(1e-5, 0.95), (0.32, 0.07)]:
        mu = [p, 1-p]
        pair = [[mu[i]*(r*(i == j)+(1-r)*mu[j]) for j in range(2)]
                for i in range(2)]
        raw = [pair[i][j]**2/(mu[i]*mu[j])
               for i in range(2) for j in range(2)]
        Z = sum(raw)
        close(Z, 1+r*r)
        f = sum(pair, [])
        info = sum(x*log(x/(mu[i//2]*mu[i%2])) for i, x in enumerate(f))
        cost = sum(x*log(x*Z/y) for x, y in zip(f, raw))
        close(info+cost, log(Z))
        assert info < log(Z)-1e-6  # omitting tilt cost fails


if __name__ == "__main__":
    loops()
    thermal()
    bridge()
    tilt()
    print("HI125 finite checks: induced walks, thermal inverse, translated grids, pinned bridge, tilt")
