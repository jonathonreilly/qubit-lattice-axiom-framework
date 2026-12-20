"""Deterministic finite controls for RP112. Python 3 with NumPy."""
from itertools import product
from math import sqrt
import numpy as np


def sign_transfer(beta):
    # Z2, 2 x 2 spatial, temporal links integrated, five off-tree signs.
    sites = list(product(range(2), repeat=2))
    def shift(x, i):
        return x[:i] + (1-x[i],) + x[i+1:]
    links = [(x, i) for x in sites for i in range(2)]
    order = [((1, 0), 0), ((0, 1), 1), ((1, 0), 1),
             ((1, 1), 1), ((1, 1), 0)]
    labels = np.array(list(product(range(2), repeat=5)))
    edges = np.ones((len(labels), len(links)))
    for i, e in enumerate(order):
        edges[:, links.index(e)] = 1-2*labels[:, i]
    def flux(x):
        ids = [links.index(e) for e in [(x, 0), (shift(x, 0), 1),
                                         (shift(x, 1), 0), (x, 1)]]
        return edges[:, ids].prod(axis=1)
    H = np.zeros_like(labels, dtype=float)
    for i, x in enumerate([(0, 0), (0, 1), (1, 0)], 2):
        H[:, i] = beta*(1-flux(x))
    spatial = beta*sum(1-flux(x) for x in sites)
    half = np.exp(-spatial/2)
    T = np.zeros((len(labels), len(labels)))
    for gauge in product((-1, 1), repeat=len(sites)):
        twists = [gauge[sites.index(x)]*gauge[sites.index(shift(x, i))]
                  for x, i in links]
        T += np.exp(beta*((edges*twists)@edges.T-len(links)))/16
    T *= np.outer(half, half)
    assert np.linalg.eigvalsh(T).min() >= -1e-13
    return T, H, labels


def check(beta, B):
    T, H, words = sign_transfer(beta)
    R = np.linalg.matrix_power(T, B)
    P = R.diagonal()/np.trace(R)
    Q = R**2/Q_norm(R)
    root = np.linalg.norm(R)/np.trace(R)
    ell = beta
    eps = .5
    a = eps/12
    p, q, f, charge, child, sub = [np.zeros_like(H) for _ in range(6)]
    for i in range(H.shape[1]):
        for v in product(range(2), repeat=i):
            parent = np.all(words[:, :i] == v, axis=1)
            ch = [parent & (words[:, i] == b) for b in range(2)]
            def mass(l, r):
                return Q[np.ix_(l, r)].sum()
            for c in ch:
                p[c, i] = P[c].sum()/P[parent].sum()
                q[c, i] = mass(c, parent)/mass(parent, parent)
                f[c, i] = mass(c, c)/mass(c, parent)
                child[c, i] = root*sqrt(mass(c, c))/P[c].sum()
                assert np.ptp(H[c, i]) == 0
            ids = [np.flatnonzero(c)[0] for c in ch]
            good = H[ids, i] <= ell
            d = np.sqrt(q[ids, i]*f[ids, i])
            e = ((d-q[ids, i])*good).sum()
            charge[parent, i] = np.log1p(e)
            outside = np.exp(-a*H[ids, i])*(~good)
            sub[parent, i] = 1+e+outside.sum()
            assert (d*good+outside).sum() <= 1+e+outside.sum()+1e-14
    d = np.sqrt(q*f)
    b = np.sqrt(q/f)
    assert np.min(f-q) >= -1e-12
    W = q.prod(axis=1)
    assert np.allclose(W, P*b.prod(axis=1)/root, atol=1e-13, rtol=1e-12)
    J = charge.sum(axis=1)
    D = P@np.exp(-J)
    omitted = np.where(H > ell, b, 1.).prod(axis=1)
    errors = [abs(P@(np.exp(-J)*omitted)-root),
              np.max(abs(root*(d/p).prod(axis=1)-1))]
    assert D-root <= P@(np.max(H, axis=1)>ell)+1e-14 and D >= root-1e-14
    Ttail = (H*(H>ell)).sum(axis=1)
    Z0 = np.max(sub/np.exp(charge), axis=0).prod()
    tilted = P@np.exp(-J-a*Ttail)
    assert tilted/Z0 <= root+1e-12
    assert D**(1+eps) <= tilted*(P@np.exp(Ttail/12))**eps+1e-12
    # Exact enumeration for a nonnegative noisy factor, including zeros.
    noise = np.array(list(product([0., .8, 2.4], repeat=5)))
    probs = np.where(noise == 0, .2, np.where(noise == .8, .575, .225)).prod(axis=1)
    EZ = EZ2 = cost = max2 = 0.
    for r in range(len(P)):
        X = noise*b[r]
        F = np.cumprod(X, axis=1)
        S = np.column_stack((np.cumprod(X[:, ::-1], axis=1)[:, -2::-1],
                             np.ones(len(noise))))
        surv = np.minimum.accumulate(S[:, ::-1], axis=1)[:, ::-1]
        out = np.divide(F[:, -1], surv[:, 0], out=np.zeros(len(noise)),
                        where=surv[:, 0] > 0)
        wt = P[r]*probs
        EZ += wt@(surv[:, 0]*out)
        EZ2 += wt@(surv[:, 0]*out**2)
        max2 += wt@(F[:, -1]*F.max(axis=1))
        cost += wt@(surv@(1/np.sqrt(d[r])))
        for i in range(5):
            c = np.all(words[:, :i+1] == words[r, :i+1], axis=1)
            errors.append(abs(P[c]@b[c, i+1:].prod(axis=1)/P[c].sum()-child[r, i]))
    errors += [abs(EZ-root), abs(EZ2-max2)]
    assert max(errors) < 1e-10
    assert cost <= P@(1/np.sqrt(p)).sum(axis=1)+1e-11
    print(f'Z2 2x2x{B}, beta={beta:.2f} root={root:.8f} D={D:.8f} '
          f'reverse E2={EZ2:.8f} max residual={max(errors):.2g}')


def Q_norm(R):
    return np.sum(R**2)


def label_moments():
    # Sum the success-label law in (8), including waiting-time second moments.
    for q, f in ((.08, .4), (.42, .42), (.35, .99)):
        w, z = (q+f)/2, q/(q+f)
        j = np.arange(1., 501.)
        a = np.cumprod(np.r_[1., (2*j[:-1]-1)/(2*j[:-1])])
        success = z*a*(1-z)**(j-1)
        V = np.cumsum(a)
        fail = (1-z)*z**(j-1)
        assert abs(success.sum()-sqrt(z)) < 1e-13
        assert abs(success.sum()*(fail@V)-sqrt(q/f)) < 1e-12
        n = j[:, None]+j
        c2 = (n**2+n*(1-w))/w**2
        mixed = success@c2@(fail*V**3)
        assert mixed > 0
        print(f'q={q:.2f} f={f:.2f} E[M^3 C^2] q^2/b={mixed*q*q/sqrt(q/f):.8f}')



def diagonal_coins():
    # Conditional pair is an equal mixture of two product Bernoulli laws.
    # Counting measure, cap set both outcomes, b_*=1, K=2.
    errors = []
    for u, v in ((.2, .2), (.00001, .01), (.15, .95)):
        d2 = np.array([(u*u+v*v)/2, ((1-u)**2+(1-v)**2)/2])
        for M in (16, 4096):
            j = np.arange(1., M+1)
            a = np.cumprod(np.r_[1., (2*j[:-1]-1)/(2*j[:-1])])
            mass = d2[:, None]*(1-d2[:, None])**(j-1)/j
            y1, y2 = mass@(j*a), mass@(j*a)**2
            assert np.max(np.sqrt(d2)-y1) <= 1/sqrt(M)+1e-12
            assert np.min(np.sqrt(d2)-y1) >= -1e-12
            assert y2.max() <= 1+1e-12
            c = 2/sqrt(M)-1
            e1 = 2*y1.mean()+c
            e2 = 4*y2.mean()+4*c*y1.mean()+c*c
            exact = np.sqrt(d2).sum()-1
            assert exact-1e-13 <= e1 <= exact+2/sqrt(M)+1e-13
            # Mixing Poisson(k*t) over t of law Exp(1) gives geometric counts.
            k = 20
            n = np.arange(1500)
            mass_n = (k/(k+1))**n/(1+k)
            errors += [abs(mass_n@((1-e1/k)**n)-1/(1+e1)),
                       abs(mass_n@((1-2*e1/k+e2/k**2)**n)-1/(1+2*e1-e2/k))]
    assert max(errors) < 1e-11
    print('Paired diagonal, truncation and exponential-Poisson formulas, '
          f'max residual={max(errors):.2g}')


if __name__ == '__main__':
    for coupling in (.40, .80, 1.30):
        for period in (4, 8):
            check(coupling, period)
    label_moments()
    diagonal_coins()
