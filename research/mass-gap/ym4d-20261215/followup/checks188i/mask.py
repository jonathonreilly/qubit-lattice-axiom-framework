"""MR188i. Fixed anchors, active row masks and a growing box."""
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import cg


def graph(n):
    # Direct finite difference incidence, columns grouped by direction.
    p = sparse.diags(np.ones(n-1), 1, shape=(n, n)).tolil()
    p[-1, 0] = 1
    d = p.tocsr()-sparse.eye(n)
    ds = []
    for i in range(3):
        ds.append(sparse.kron(sparse.eye(n**i), sparse.kron(d, sparse.eye(n**(2-i)))))
    a, b, c = ds
    curl = sparse.bmat([[None, -c, b], [c, None, -a], [-b, a, None]], format="csr")
    return (2*sparse.eye(3*n**3)+curl.T @ curl).tocsr()


def test():
    n = 4
    m = graph(n).toarray()
    # Invert the infinite-mask operator mode by mode, with longitudinal
    # variance 1/2 and transverse variance 1/(2+|p|^2).
    q = np.indices((n,)*3).reshape(3, -1)
    p = np.exp((2j*np.pi/n)*q.T)-1
    k = np.eye(3)+.5*p[:, :, None]*p.conj()[:, None, :]
    k /= (2+np.sum(abs(p)**2, axis=1))[:, None, None]
    f = np.exp((2j*np.pi/n)*(q.T @ q))/n**1.5
    cov = np.einsum('xp,pij,yp->ixjy', f, k, f.conj(), optimize=True).real.reshape(m.shape)
    err = 0
    rng = np.random.default_rng(12888)
    for _ in range(7):
        s = rng.random(len(m)) < .4
        sv = cov[np.ix_(s, ~s)]
        conditional = cov[np.ix_(s, s)]-sv @ np.linalg.solve(cov[np.ix_(~s, ~s)], sv.T)
        err = max(err, np.max(abs(conditional-np.linalg.inv(m[np.ix_(s, s)]))))
    print("Fourier conditioning vs constrained curl", err)
    assert err < 1e-12
    a = np.ones(len(m))
    a[n**3:] = 0
    full = a @ cov @ a
    separate = 0
    for i in range(3):
        for j in range(2):
            s = i*n**3+np.flatnonzero((q.sum(axis=0)-q[i]) % 2 == j)
            assert np.array_equal(m[np.ix_(s, s)], 6*np.eye(len(s)))
            separate += a[s] @ a[s]/6
    print("full, six separate, ratio", full, separate, full/separate)
    assert abs(full/separate-3) < 1e-12
    ratios = []
    for b in (3, 6, 12):
        n = b+2
        h = graph(n)
        inside = np.all(np.indices((n,)*3).reshape(3, -1) < b, axis=0)
        active = np.tile(inside, 3)
        h = h[active, :][:, active]
        t = np.zeros(3*b**3)
        t[:b**3] = 1
        u, status = cg(h, t, rtol=1e-12)
        assert status == 0
        ratios.append(6*(t @ u)/b**3)
    print("growing box to separate ratios", ratios)
    assert ratios[0] < ratios[1] < ratios[2] < 3
    assert ratios[2] > 2.5


if __name__ == "__main__":
    test()
