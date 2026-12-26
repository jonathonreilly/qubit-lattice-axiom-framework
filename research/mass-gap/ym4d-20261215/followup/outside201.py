"""Finite algebra and scaling probes for EF201. Run python3 -W error outside201.py."""
from math import exp, log
import numpy as np


def close(x, y):
    np.testing.assert_allclose(x, y, rtol=3e-11, atol=3e-12)


def gibbs_exchange():
    # Energies with degeneracy and split levels. Columns are inputs.
    rng = np.random.default_rng(301)
    d = np.array([0., .05, .49, .56, .56, .94, 1.08, 1.64, 1.71])
    u = 2.3
    e, E, width = .22, .91, .16
    delta = d[:, None] - d
    p = np.exp(-u*d)
    p /= p.sum()
    f = rng.normal(size=delta.shape) + 1j*rng.normal(size=delta.shape)
    B = []
    for _ in range(5):
        m = rng.normal(size=delta.shape) + 1j*rng.normal(size=delta.shape)
        m = m + m.conj().T
        m /= np.linalg.norm(m, 2)
        B.append(m * ((delta > e) & (delta < E)))
    n = len(B)
    X = sum((b*np.exp(u*delta)) @ b.conj().T - b.conj().T @ b for b in B)
    assert np.linalg.norm(X-X.conj().T) > 1e-4
    avg = lambda z: p @ np.diag(z)
    for F in (f, X.conj().T, np.diag(d)):
        close(avg(X @ F), sum(avg(b.conj().T @ (F @ b - b @ F)) for b in B))
    # Direct edge transport versus the trace projection.
    edges = sum(abs(b)**2 for b in B) * p
    for bins in (np.floor(d/width).astype(int), np.unique(d, return_inverse=True)[1]):
        mask = np.array([bins == i for i in np.unique(bins)], float)
        pi = mask @ p
        flow = mask @ edges @ mask.T
        score = (flow.sum(axis=1)-flow.sum(axis=0))/pi
        close(score, (mask @ (p*np.diag(X)))/pi)
        S = pi @ score**2
        assert S <= avg(X @ X.conj().T).real + 1e-12
        w = edges.sum()/n
        D = max(np.linalg.norm(b, 2)**2 for b in B)
        for r in (.05, .5, 1., 2., 6.):
            assert (e-width)*(w-D*(p @ abs(d-p@d))/r) <= (r+E+width)*np.sqrt(S)/n
    assert (e*edges.sum())**2 <= S*(p @ (d-p@d)**2)
    print("noncommuting exchange, energy bins and clipping passed")


def ordinary_arms(R, marks, steps):
    # Direct sum over both arm interiors next to y, compared to operator traces.
    A = np.linalg.matrix_power(R, steps)
    U = A @ R
    Z = (U**2).sum()
    prob = U**2/Z
    D, second = np.zeros_like(U), 0.
    for w, y in np.ndindex(U.shape):
        bridge = A[w, :]*R[:, y]/U[w, y]
        close(bridge.sum(), 1.)
        increments = marks[:, w] @ (marks - marks[:, y, None])
        D[w, y] = bridge @ increments
        second += prob[w, y]*np.sum(np.outer(bridge, bridge)*np.outer(increments, increments))
    mean = np.sum(prob*D)
    close(second, np.sum(prob*D**2))
    Y = sum(M @ A @ (R @ M-M @ R) for M in map(np.diag, marks))
    close(-Y, U*D)
    close(np.trace(A @ Y), 0.)
    close(mean, -np.trace(U @ Y)/Z)
    vals, vec = np.linalg.eigh(R)
    trans = sum((vec.T @ np.diag(m) @ vec)**2 for m in marks)
    kernel = np.outer(vals**steps, vals**steps)*(vals[:, None]-vals)**2
    close(mean, np.triu(trans*kernel, 1).sum()/Z)
    expK = (A**2).sum()*Z/np.sum(A*U)**2
    variance = np.sum(prob*(D-mean)**2)
    assert mean**2 <= (expK-1)*variance + 1e-13
    return mean, variance


def row_tests():
    rng = np.random.default_rng(78)
    a = rng.uniform(size=(6, 5))
    R = a.T @ a + .6*np.eye(5)
    R /= np.linalg.eigvalsh(R)[-1]
    ordinary_arms(R, rng.uniform(-1., 1., size=(3, 5)), 4)
    p = exp(-.31)
    R = np.array([[1+p, 1-p], [1-p, 1+p]])/2
    marks = np.array([[1., -1.]])
    z = p**6
    mu, var = ordinary_arms(R, marks, 6)
    close(mu, z*(1-p)**2/(1+(z*p)**2))
    close(var+mu**2, (1+z**2)*(1-p)**2/(1+(z*p)**2))
    close(ordinary_arms(np.kron(R, R), np.array([[1., 1., -1., -1.],
                                                 [1., -1., 1., -1.]]), 6),
          (2*mu, 2*var))
    close(ordinary_arms(R, np.repeat(marks, 2, axis=0), 6), (2*mu, 4*var))
    print("ordinary two-arm, independent and shared bit tests passed")


def mesh_selection():
    h, T, tau = 1/100, 1., 4.
    d = np.array([0., .3, .4, 2., 9., 37.])
    g = np.array([1., 4., 3., 40., 2.e7, 1.e40])
    G = lambda t: log(g @ np.exp(-t*d))
    probs = lambda t: g*np.exp(-t*d-G(t))
    J = G(T)-G(tau)-(tau-T)*(probs(tau) @ d)
    periods = np.arange(200, 301, 2)*h
    cost = [G(v)+G(v-2*h)-2*G(v-h) for v in periods]
    assert sum(cost) <= h*J/(1-2*h)
    u = periods[np.argmin(cost)]-h
    p = probs(u)
    assert np.cosh(h*(p @ abs(d-p@d))) <= exp(min(cost))+1.e-12
    p = probs(tau)
    assert (tau-T)*(p @ abs(d-p@d)) <= 2*(J+log(2.))
    print("integer-period heat selection passed")


def cold_example():
    print("K, S/(n exp(tau*mu)), J/(K log K), cold weight")
    for K in (8, 32, 128, 512, 2048):
        n = K**3
        k = np.arange(K+1, dtype=float)
        c = np.minimum(k+1, K+1-k)**2
        p = c/c.sum()
        diff = np.r_[0., p[:-1]]-p*(k<K)
        S = n**2*np.sum(diff**2/p)
        x = (k-p@k)*(.5*log(K))
        J = x.max()+log(p @ np.exp(x-x.max()))
        assert x.max()+log(p[-1])-1e-9 <= J <= x.max()+1e-10
        # Exact mean-square remainder from the two possible integer indegrees.
        g = [K**j*int(s) for j, s in enumerate(c)]
        residue = np.array([0.]+[(n*s % t)/t for s, t in zip(g, g[1:])])
        assert p @ (residue*(1-residue))*K**2 <= K**2/4
        # Adjacent squared differences divided by current c are <= 9.
        assert S <= n**2*(9*K+16)/c.sum()
        print(K, *(round(z, 6) for z in (S/(n*K), J/(K*log(K)), 1-p[-1])))


if __name__ == "__main__":
    mesh_selection()
    gibbs_exchange()
    row_tests()
    cold_example()
