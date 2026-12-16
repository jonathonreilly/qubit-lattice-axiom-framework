"""Finite self-tests for UT34. No Wilson simulation or continuum check."""
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, permutations
from math import comb, prod

import numpy as np


def powers():
    m, H = F(1, 64), F(3, 64)
    assert 2*m + 3*H - 1 == -F(53, 64)
    assert (3*(H-m)-F(3, 4), 5*(m-H), 3*F(5, 4)+13*m-4) == (
        -F(21, 32), -F(5, 32), -F(3, 64))
    u = F(7, 36)
    assert max(3*u-1, -2*u, (-3*u-F(1, 2))/2) == -F(7, 18)
    assert max(u-1, -4*u, 4*u-2) == -F(7, 9)
    assert 3*u-F(7, 9) == -F(7, 36)
    assert 3*F(14, 27) == F(14, 9)
    # Angular extension uses two independent scales R and L.
    R, L = F(1, 3), F(1, 6)
    assert max(-3*R/2, 3*R/2-1) == -F(1, 2)
    assert 3*L-1 == -3*L == -F(1, 2)
    assert 3*F(2, 3)-2 == 0
    assert 3*F(88, 100)-4*F(66, 100) == 0
    assert 3*F(44, 100)-2 < -F(5, 8)
    print("rational powers OK")


def permanent(array, X, Y):
    return sum(prod(array[i, j] for i, j in zip(X, perm))
               for perm in permutations(Y))


def one_field():
    # Site signs Z_i iid fair, H one common fair sign. The endpoints
    # are (1+eH)Z_i + dH and (1+eH)Z_{pi^{-1}(j)} + dH.
    N, h, e, d, tail = 6, 3, F(1, 10), F(1, 5), F(1, 60)
    pi = [1, 0, 4, 5, 2, 3]
    sets = list(combinations(range(N), h))
    close_cost = 2*e + e*e + d*d
    L, W, ref = {}, {}, {}
    for i in range(N):
        for j in range(N):
            near = pi[i] == j
            L[i, j] = int(near)
            W[i, j] = close_cost if near else d*d + tail
            ref[i, j] = 1 if near else tail
    big = {k: L[k]+W[k] for k in L}
    delta = close_cost + (N-1)*(d*d+tail)
    # Exhaust all 2^(N+1) configurations, independently of the matching count.
    true = {(X, Y): F(0) for X in sets for Y in sets}
    for bits in range(1 << (N+1)):
        Z = [(-1)**((bits >> i) & 1) for i in range(N+1)]
        common = Z[-1]
        x = [(1+e*common)*z + d*common for z in Z[:-1]]
        left = {X: prod(x[i] for i in X) for X in sets}
        right = {Y: prod(x[pi.index(j)] for j in Y) for Y in sets}
        for k in true:
            true[k] += left[k[0]]*right[k[1]] / (1 << (N+1))
    worst = F(0)
    for X in sets:
        rowsum = F(0)
        for Y in sets:
            bound = permanent(big, X, Y) - permanent(L, X, Y)
            err = abs(true[X, Y] - permanent(ref, X, Y))
            assert err <= bound
            rowsum += bound
        assert rowsum <= (1+delta)**h - 1 <= h*(1+delta)**(h-1)*delta
        worst = max(worst, rowsum)
    # A raw shared scalar has exactly N times its site variance in the
    # constant.  Reuse one rare indicator instead of independent copies.
    constant = sum([d]*N)
    assert constant*constant/N == N*d*d > d*d
    rare = [F(int(i == 0)) for i in range(30)]
    assert sum(x*x for x in rare)/30 > (sum(rare)/30)**2
    X = (0, 1, 2)
    Y = tuple(sorted(pi[i] for i in X))
    assert prod(L[i, j] for i, j in zip(X, Y)) == 0
    assert true[X, Y] >= 1
    print("common-field permanent OK, maximal majorant row", worst)


def crossing():
    # Count exactly by choosing the block of the first occupied slot,
    # then all singleton locations. Check the geometric majorant in (2).
    no_singles = [1, 0]
    for k in range(2, 67):
        no_singles.append(sum(comb(k-1, j-1)*no_singles[k-j]
                              for j in range(2, k+1)))
    for p in range(2, 67, 4):
        total = F(0)
        for k in range(2, p+1):
            count = comb(p, k)*no_singles[k]
            assert count <= p**(2*k)
            total += F(count, (4*p*p)**k)
        assert total <= F(1, 12)

    # Holonomy of a strip in temporal gauge. Use exact, noncommuting
    # unit quaternions; reversing the prefix product must matter.
    def mul(a, b):
        r, x, y, z = a
        s, u, v, w = b
        return (r*s-x*u-y*v-z*w, r*u+x*s+y*w-z*v,
                r*v+y*s+z*u-x*w, r*w+z*s+x*v-y*u)

    def adj(a):
        return (a[0], -a[1], -a[2], -a[3])

    e = (1, 0, 0, 0)
    a, b = F(3, 5), F(4, 5)
    X = [(a, b, 0, 0), (a, 0, b, 0), (a, 0, 0, b)]
    Y = [X[1], X[2], X[0]]
    lower = upper = backward = forward = e
    for x, y in zip(X, Y):
        unit = mul(mul(lower, mul(x, adj(y))), adj(lower))
        backward = mul(unit, backward)
        forward = mul(forward, unit)
        lower, upper = mul(lower, x), mul(upper, y)
    assert backward == mul(lower, adj(upper))
    assert forward != backward
    print("crossing partition counts and noncommuting strip order OK")


def fine_mask():
    # One-dimensional check of restriction and symmetric normalization.
    N, radius = 31, 2
    sites = np.arange(N)
    low = np.exp(2j*np.pi*np.outer(sites, [-1, 0, 1])/N)/np.sqrt(N)
    sym = []
    for i, j in combinations_with_replacement(range(low.shape[1]), 2):
        a = np.outer(low[:, i], low[:, j])
        sym.append(((a+a.T)/np.sqrt(2*(1+(i == j)))).reshape(-1))
    V = np.column_stack(sym)
    assert np.linalg.norm(V.conj().T@V - np.eye(6)) < 1e-13
    diff = abs(sites[None, :]-sites[:, None])
    keep = np.minimum(diff, N-diff) >= radius
    P_V = keep.reshape(-1, 1)*V
    overlap = V.conj().T @ P_V
    delta = low.shape[1]*(2*radius-1)/N
    assert np.min(np.linalg.eigvalsh(overlap)) >= 1-delta-1e-12
    site_gram = low@low.conj().T
    ordered = P_V.conj().T @ np.kron(site_gram, site_gram) @ P_V
    assert np.min(np.linalg.eigvalsh(ordered)) >= (1-delta)**2-1e-12
    S = list(zip(*np.where(np.triu(keep))))
    i, j = np.array(S).T
    perm = (site_gram[i[:, None], i] * site_gram[j[:, None], j]
            + site_gram[i[:, None], j] * site_gram[j[:, None], i])
    unordered = np.sqrt(2)*V[i*N+j]
    assert np.linalg.norm(unordered.conj().T@perm@unordered - ordered) < 1e-12
    print("fine collision mask and permanent normalization OK")


def incidence(d):
    eye = np.eye(4)
    return np.array([d[i]*eye[j] - d[j]*eye[i] for i, j in combinations(range(4), 2)])


def temporal_coefficient():
    p = np.array([0.37, -0.22, 0.41])
    lag, N = 5, 512
    ds = np.exp(1j*p)-1
    w = np.vdot(ds, ds).real
    omega = 2*np.arcsinh(np.sqrt(w)/2)
    # Direct periodic Fourier quadrature on the real axis.
    C = np.zeros((6, 6), dtype=complex)
    for t in 2*np.pi*np.arange(N)/N:
        d = np.r_[np.exp(1j*t)-1, ds]
        B = incidence(d)
        C += np.exp(1j*t*lag)*(B@B.conj().T)/(np.vdot(d, d).real*N)
    d1 = np.r_[np.expm1(-omega), ds]
    d2 = np.r_[np.expm1(omega), ds.conj()]
    scale = np.exp(-lag*omega)/np.sqrt(w*(w+4))
    correct = scale * (incidence(d1)@incidence(d2).T)
    wrong = scale * (incidence(d1)@incidence(d1).conj().T)
    assert np.max(np.abs(C-correct)) < 1e-13
    assert np.max(np.abs(C-wrong)) > 1e-3
    print("temporal Fourier recurrence OK, max entry error %.3g" % np.max(np.abs(C-correct)))


if __name__ == "__main__":
    powers()
    crossing()
    one_field()
    fine_mask()
    temporal_coefficient()
