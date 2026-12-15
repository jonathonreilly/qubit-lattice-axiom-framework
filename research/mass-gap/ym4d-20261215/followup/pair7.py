"""Finite checks for pair7. No limit or independent verification."""
from itertools import product
import numpy as np


def check(T, m, j):
    l, v = np.linalg.eigh(T)
    assert min(l) >= -1e-12 and np.min(T) > 0
    psi = np.abs(v[:, -1])
    T = T/l[-1]
    pi = psi**2
    def k(t):
        return np.linalg.matrix_power(T, t)/np.outer(psi, psi)
    def M(t):
        return np.trace(np.linalg.matrix_power(T, t))
    xz = np.outer(pi, pi)*k(m)**2/M(2*m)
    arms = k(j)*pi[None, :]
    base = np.einsum("xa,zb->xzab", arms, arms)
    R = k(m-2*j)[None, None, :, :]/k(m)[:, :, None, None]
    actual = R*base
    assert np.allclose(actual.sum((2, 3)), 1)
    chi = (base*(R-1)**2).sum((2, 3))
    D = M(2*m-4*j)/M(2*m)-1
    assert abs((xz*chi).sum()-D) < 1e-11
    # Both endpoints on each side of each collar retained.
    real = np.einsum("xz,xzab,xzcd->xzacbd", xz, actual, actual)
    marginal = xz.sum(1)
    K = real.sum((1, 4, 5))/marginal[:, None, None]
    independent = np.einsum("xz,xac,zbd->xzacbd", xz, K, K)
    H = np.linalg.norm(np.sqrt(real)-np.sqrt(independent))
    assert H <= 3*np.sqrt(2*max(D, 0))+1e-11
    return D, H, xz


def affinity(p, s):
    return np.sum(np.sqrt(p*np.roll(p, s, axis=1)))


for eps in (0.02, 0.15, 0.4):
    T = np.diag([1, 0.91, 0.81, 0.94])+eps*np.outer([1,2,1,1], [1,2,1,1])
    D, H, _ = check(T, 8, 2)
    print("nonuniform ground, chi squared %.8g, H %.8g" % (D, H))
# Uniform cyclic group with signs given by shifts of 3 in Z/24.
n = 24
for t in (0.00001, 0.01, 0.1):
    T = (1-t)*np.eye(n)+t/n
    law = np.linalg.matrix_power(T, 6)**2
    law /= law.sum()
    Q = law.reshape(8, 3, 8, 3).sum((0, 2))
    for s in range(3):
        obs = affinity(Q, s)
        traces = sum(affinity(law, s+3*i) for i in range(8))
        assert obs <= traces+1e-12
    assert affinity(Q, 0) > 0.9999
    assert sum(affinity(law, 3*i) for i in range(8))/8 < 0.99
    # A noisy equivariant observation on both sides.
    for noise in (0, .007, .25, 1):
        K = (1-noise)*np.eye(3)+noise/3
        v = np.sqrt(Q*3)
        V = 1-np.linalg.norm(K.T@v)**2/3
        p = K.T@Q@K
        assert abs(affinity(p, 1)-affinity(Q, 1)) <= 4*np.sqrt(max(0, V))+1e-11
    if t == 0.00001:
        assert affinity(p, 1) > .9999 and affinity(Q, 1) < .001
        print("erase everything, apparent %.6f vs quotient %.6f" %
              (affinity(p, 1), affinity(Q, 1)))
# Seam reduction for all 8 original electric periods interpreted mod 2.
for q in (2, 3, 4, 5):
    basis = np.eye(4, dtype=int)
    for i in range(3):
        basis[i+1] = q*basis[i]-basis[i+1]
    assert abs(round(np.linalg.det(basis))) == 1
    for bits in product((0, 1), repeat=3):
        c = np.zeros((4, 4), dtype=int)
        c[0, 1:] = c[1:, 0] = bits
        c = (basis@c@basis.T) % 2
        if q%2 == 0:
            assert not c[1:, 1:].any()
        for i in range(3):
            c[i, :] = c[:, i] = 0
        assert not c.any()
print("quotient projections, twist sums and period changes passed")
