"""EX56 finite falsification. Python 3, NumPy. No Wilson-gap inference."""
from itertools import product
import math as M
import numpy as np


def bridge(T, x, y):
    # Rows are middle values, columns the two ordered neighbors.
    n = len(T)
    J = np.array([[T[x, a]*T[a, u]*T[u, b]*T[b, y]
                   for a, b in product(range(n), repeat=2)] for u in range(n)])
    return J/J.sum()


def spectrum(J, r):
    mu, nu = J.sum(axis=1), J.sum(axis=0)
    centered = (J - np.outer(mu, nu))/np.sqrt(np.outer(mu, nu))
    values, vectors = np.linalg.eigh(centered @ centered.T)
    # Convex quadratic: maximize by testing every corner.
    high = vectors[:, values > r*r]
    d = max(float(np.linalg.norm((np.sqrt(mu)*v) @ high)**2)
            for v in product((0, 1), repeat=len(mu)))
    return values[-1], d


def pinned(x, m=8, r=0.5):
    T = np.array([[1+x, 1-x], [1-x, 1+x]])/2
    l = 2*m-1
    states = np.array(list(product((0, 1), repeat=l)), dtype=int)
    rows = np.column_stack((np.zeros(len(states), int), states, np.ones(len(states), int)))
    mu = T[rows[:, :-1], rows[:, 1:]].prod(axis=1)
    mu /= mu.sum()
    index = np.arange(len(mu))

    def H(f):
        ans = np.zeros(len(mu))
        for i in range(l):
            other = index ^ (1 << i)
            ans += (f-f[other])*mu[other]/(mu+mu[other])
        return ans

    def var(f):
        return mu @ (f-mu @ f)**2

    # Actual averaged charges at every split. Compare H by explicit row flips.
    F = G = 0.
    for L in (4, 8, 16):
        for start in range(0, 2*m-L+1, L//2):
            for a, b in product((0, 1), repeat=2):
                freq = mu[(rows[:, start] == a) & (rows[:, start+L] == b)].sum()
                J = bridge(np.linalg.matrix_power(T, L//4), a, b)
                c2, d = spectrum(J, r)
                expected = 2*x**(L//2)/(1+x**(L//2))**2
                assert abs(c2-expected) < 2e-12
                if L == 4:
                    F += freq*d
                G += freq*spectrum(J, .75)[1]
    kappa = 1-np.sqrt(2)*r
    f = states @ np.sin(np.pi*np.arange(1, l+1)/(l+1))
    Hf = H(f)
    bare = mu @ Hf**2 - kappa*(mu @ (f*Hf))
    assert bare >= -4*F*np.ptp(f)**2-1e-10
    if x > .9:
        assert bare < -1e-3  # planted omission of the fine charge
    else:
        assert abs(F)+abs(G) < 1e-14
    # Check geometric test by enumeration, including both end predictors.
    q, X = np.exp(.46), states[:, 0]
    preds = []
    for z in states.T:
        E = np.bincount(z, mu*X)/np.bincount(z, mu)
        preds.append(E[z]-mu @ X)
    v = np.array([var(g) for g in preds])
    w = q**np.arange(l)
    test = np.diff(np.r_[0, w]) @ np.array(preds)
    variance = var(test)
    assert abs(variance + np.diff(np.r_[v, 0]) @ w**2) < 1e-10
    energy = mu @ (test*H(test))
    assert energy <= v[0]-v[1]+(q-1)**2/(1+q*q)*variance+1e-9
    print('pinned x %.2f F %.6g G %.6g bare surplus %.6g' % (x, F, G, bare))


def hidden():
    p = .1
    asym = 2*p**2/(1+p)**3+p*p/(1+p)**2
    for m in (2, 3, 4):
        eps = np.exp(-float(m*m))
        T = np.array([[1., eps, eps**4], [eps, p, eps], [eps**4, eps, 1.]])
        eig = np.linalg.eigvalsh(T)
        assert eig[0] > 0
        heat = np.sum((eig/eig[-1])**(2*m))
        J = np.linalg.matrix_power(T, 4)*np.linalg.matrix_power(T, 2*m-4)
        J /= J.sum()
        vals = np.array([[spectrum(bridge(T, a, b), .5)[0]
                          for b in range(3)] for a in range(3)])
        assert abs(vals[0, 0]-vals[2, 2]) < 1e-12
        if m == 4:
            assert abs(vals[0, 0]-asym) < 2e-10
            assert heat > 1.99 and vals.max() > .5
        print('hidden m %d heat %.9g typical %.8g thermal excess %.6g' %
              (m, heat, vals[0, 0], np.sum(J*np.maximum(0, vals-.25))))


def deletion():
    J = np.diag([.995, .005])
    c2, d = spectrum(J, .5)
    assert abs(c2-1) < 1e-12 and abs(d-.995*.005) < 1e-12
    # Conditional draws from a hidden persistent label are not independent.
    assert d <= 4*7*.005 and d > 0
    print('deleting rare diagonal: c^2 %.6g d %.6g retained c^2 0' % (c2, d))



def rare_cycle(m):
    # RC55 at physical stride one, retaining positive walk probabilities even
    # at the antipode by summing the Poisson series without cancellation.
    q = 4*m
    x = np.arange(q)
    walk = (np.roll(np.eye(q), 1, axis=0)+np.roll(np.eye(q), -1, axis=0))/2
    term = M.exp(-1/m)*np.eye(q)
    heat = term.copy()
    for i in range(1, 120):
        term = term @ walk/(m*i)
        heat += term
    eps, lam = M.exp(-m**3), M.exp(-m)
    pi = np.repeat([1-eps, eps], q)/q
    T = lam*np.kron(np.eye(2), heat)+(1-lam)*pi[None, :]
    assert np.max(abs(T.sum(1)-1)) < 1e-13
    def path(a, b, s, t):
        left = T[a]**(1-s)*T[b]**s
        right = (T[a]/pi)**(1-t)*(T[b]/pi)**t
        p = np.einsum('i,ij,jk,k->ijk', left, T, T, right)
        return p/p.sum()
    J = path(0, 2*m, .37, .81)
    tv = .5*abs(J-np.einsum('i,j,k->ijk', pi, pi, pi)).sum()
    raw = path(q, q+2*m, 0., 1.)
    sign = np.tile(np.sign(np.sin(np.pi*x/(2*m))), 2)
    sign[::2*m] = 0
    cov = np.einsum('ijk,i,j->', raw, sign, sign)
    mass = np.diag(np.linalg.matrix_power(T, 2*m))
    rare = mass[q:].sum()/mass.sum()
    assert rare <= eps+4*m*M.exp(-2*m*m)
    assert tv < 8*m*lam and cov**2 > .5
    print('fast hidden m %d common TV %.6g rare sign covariance %.6g thermal rare %.6g'
          % (m, tv, cov, rare))

def mixed_rectangle():
    # Integrate endpoint scores of actual geometric boundary factors.
    x = np.exp(-.43)
    T = np.array([[1+x, 1-x], [1-x, 1+x]])/2
    L = 16
    K, inner = np.linalg.matrix_power(T, L), np.linalg.matrix_power(T, L-2)
    law = K.diagonal()/K.trace()
    z, p = np.polynomial.legendre.leggauss(32)
    value = 0.
    for a, b in product((0, 1), repeat=2):
        A = np.log(T[b]/T[a])
        arcs = T[a]*np.exp(np.outer((1+z)/2, A))
        for u, v in product(range(len(z)), repeat=2):
            joint = inner*np.outer(arcs[u], arcs[v])
            joint /= joint.sum()
            cov = A @ joint @ A - (A @ joint.sum(0))*(A @ joint.sum(1))
            value += law[a]*law[b]*p[u]*p[v]*cov/8
    ratio = np.log(K.trace()/np.linalg.eigvalsh(K)[-1])
    assert value >= ratio-1e-13 and value > 0
    assert abs(value-.5*M.log(K[0, 0]/K[1, 0])) < 1e-13
    assert value/2 < ratio  # planted missing factor
    print('log heat %.8g integrated half rectangle %.8g' % (ratio, value))


def oscillators():
    # Regression from covariance conditioned at times 0 and 4.
    for w in (1., 1e-4):
        indices = np.arange(5)
        C = np.exp(-w*np.abs(indices[:, None]-indices))
        V = C[1:4, 1:4]-C[1:4, ::4] @ np.linalg.solve(C[::4, ::4], C[::4, 1:4])
        sq = V[1, ::2] @ np.linalg.solve(V[::2, ::2], V[::2, 1])/V[1, 1]
        assert abs(sq-.5/M.cosh(w)**2) < 2e-10
        print('oscillator omega %.4g squared angle %.9g' % (w, sq))


if __name__ == '__main__':
    pinned(.29)
    pinned(.94)
    hidden()
    deletion()
    for size in (4, 6, 8):
        rare_cycle(size)
    mixed_rectangle()
    oscillators()
