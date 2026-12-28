"""AT234. Finite algebra and quadrature controls. Python 3 with NumPy."""
from itertools import product, combinations
from math import pi, exp, log, acos
import numpy as np


def near(x, y, tol=2e-11):
    assert np.allclose(x, y, atol=tol, rtol=tol), (x, y)


def star(n):
    # Central SU(2) staples with sums 6,-2,0. Haar scalar x=cos(theta).
    u, w = np.polynomial.legendre.leggauss(n)
    beta = .7
    strengths = np.array([[6.], [-2.], [0.]])
    s, t, discarded = prior = np.array([.25, .7, .05])
    assert discarded <= s/4

    def raw(a, b):
        theta = a + (u+1)*(b-a)/2
        haar = w * (b-a)/pi * np.sin(theta)**2
        return haar * np.exp(beta*(strengths*np.cos(theta) - 6))

    Z = raw(0., pi).sum(axis=1)
    # The two likelihoods cross here. Split first for the nonsmooth integral.
    cut = acos(log(t*Z[0]/(s*Z[1]))/(8*beta))
    rows = np.hstack((raw(0., cut), raw(cut, pi))) / Z[:, None]
    near(rows.sum(1), 1)
    x, y, z = rows
    bayes = np.minimum(s*x, t*y).sum()/s
    near(bayes, (t*y[:n].sum()+s*x[n:].sum())/s)
    harmonic = (s+t)*(x*y/(s*x+t*y)).sum()
    assert bayes/2 <= harmonic <= 2*bayes
    # Two retained lists, direct posterior operator under their renormalized law.
    keep = prior[:2]/(s+t)
    flow = (rows[:2]/(keep @ rows[:2])) @ rows[:2].T * keep
    near(flow.sum(axis=1), 1)
    near(harmonic, 1-np.linalg.eigvals(flow).min())
    wrong = (s+t)*(x*y/(prior @ rows)).sum()
    rawcut = acos(log(t/s)/(8*beta))
    pooled = (t*raw(0.,rawcut)[1].sum()+s*raw(rawcut,pi)[0].sum())/min(s*Z[0],t*Z[1])
    assert abs(wrong-harmonic) > .001 and abs(pooled-bayes) > .01
    return bayes, harmonic, wrong, pooled


def cycle(n, leakage):
    # q_i supported originally on i,i+1. The two empty boundary sites are
    # excluded from the retained sample only.
    q = (np.eye(n)+np.roll(np.eye(n), 1, axis=1))*.5
    q = (1-leakage)*q+leakage/n
    g = q @ q.T
    spec = np.linalg.eigvalsh(g)
    near(spec[-2], (1-leakage)**2*np.cos(pi/n)**2)
    a = np.arange(n) < n//2
    phi = g[a][:, ~a].sum() / (a.sum()*(1-a.mean()))
    near(phi, (1-leakage)**2*2/n + 1-(1-leakage)**2)
    left, right = np.arange(n//2-1), np.arange(n//2,n-1)
    assert 2 <= len(left)*.5
    bayes = np.minimum(q[left].mean(0),q[right].mean(0)).sum()
    near(bayes, leakage)
    assert bayes < phi/100
    if n == 10:
        cuts = []
        for bits in product([0,1], repeat=n-1):
            mask = np.array([True]+list(bits), dtype=bool)
            if not mask.all():
                cuts.append(g[mask][:,~mask].sum()/(mask.sum()*(1-mask.mean())))
        near(min(cuts), phi)


def rare():
    p = 1.e-7
    # A mass p always reports one, a mass sqrt(p) supplies weak false positives.
    w = np.array([p,np.sqrt(p),1-p-np.sqrt(p)])
    x = np.array([1.,p**.25,0.])
    b = w @ x
    s = (w @ (x-b)**2)/(b*(1-b))
    assert s < 2*p**.25 and x[0] == 1 and x[2] == 0
    q = np.array([x,1-x]).T
    losses = []
    for lab in product(range(3),repeat=3):
        l = np.asarray(lab)
        a,c = w*(l==0),w*(l==1)
        if 0 < a.sum() <= c.sum() and w[l==2].sum() <= .5*a.sum():
            losses.append(np.minimum(a@q,c@q).sum()/a.sum())
    assert min(losses) > .95
    return s, min(losses)


def hinge():
    # A uniform record allows exact enumeration of all threshold-set sizes.
    n, th = 8, .05
    q = .99*np.eye(n)+.01/n
    q[2:6] = .5*q[2:6]+.5*np.roll(q[2:6], 1, axis=0)
    near(q.mean(axis=0), np.ones(n)/n)
    direct, dual = 0., 0.
    for bits in product([False, True],repeat=n):
        mask = np.array(bits)
        if 0 < mask.sum() <= 3*n//4:
            x = q[:,mask].sum(axis=1)
            direct = max(direct,np.maximum(0,1-(1-x)/th).mean()/mask.mean())
        best = np.sort(q[mask].sum(axis=0))[::-1].cumsum()
        for j in range(1,3*n//4+1):
            dual = max(dual,(best[j-1]-(1-th)*mask.sum())/(th*j))
    near(direct,dual)
    assert .8 < direct < 1


def majority():
    corners = list(product([0,1], repeat=3))[:5]
    for triple in combinations(corners, 3):
        assert any(len(set(ax))==2 for ax in zip(*triple))
    p = 1.e-6
    # Common hidden law, then conditionally independent errors.
    rate = np.array([.03,p*.03])
    prob = np.array([p,1-p])
    actual = 0.
    for bits in product([0,1],repeat=5):
        k = sum(bits)
        if k >= 3:
            actual += prob @ (rate**k * (1-rate)**(5-k))
    near(actual, prob @ (10*rate**3-15*rate**4+6*rate**5), 1.e-18)
    assert actual <= 10*(prob @ rate**3)
    assert actual > 1000*10*(prob @ rate)**3
    # A perfectly shared error instead violates a product-only estimate.
    assert rate[0] > 10*rate[0]**3
    # Nonstatic rates, on and off a common observed static bit.
    for k in (4,8,16):
        for b in (exp(-.05*k*k), (1+k*k)**-2):
            a = np.array([[1+b,1-b],[1-b,1+b]])/2
            q = np.ones((2,2))/2
            for d in (1,2):
                A, Q = np.kron(np.eye(d), a), np.kron(np.eye(d), q)
                near(np.linalg.norm(A-Q, 2), b)
                near(np.linalg.eigvalsh(Q)[-2], d-1)
        near(-log(exp(-.05*k*k))/(k*k), .05)
        near(-log((1+k*k)**-2)/(k*k), 2*log(1+k*k)/k**2)


if __name__ == '__main__':
    values = star(64)
    near(values, star(128))
    print('Star: relative error, retained harmonic, old denominator, pooling', values)
    print('Rare: centered norm, relative minimum loss', rare())
    for n in (10, 32, 64):
        cycle(n, exp(-n))
    hinge()
    majority()
    print('Hinge, cycle, majority, static, gapped and massless controls passed.')
