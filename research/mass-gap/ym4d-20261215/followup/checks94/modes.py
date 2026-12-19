"""Check SI94 and FP94 by direct time-circle solves and radial integration."""
from itertools import combinations, product

import numpy as np

rng = np.random.default_rng(9407)


def ld(K):
    sign, logdet = np.linalg.slogdet(K)
    assert sign > 0
    return logdet


def rotated_covariances(d, x):
    n = 4*d
    w = x/d
    shift = np.zeros((3*n, 3*n))
    untwisted = np.roll(np.eye(n), 1, axis=1)
    base = 2*np.cosh(w)*np.eye(n)-untwisted-untwisted.T
    twist = np.eye(3)
    for j in range(n):
        O, _ = np.linalg.qr(rng.normal(size=(3, 3)))
        O[:, 0] *= np.linalg.det(O)
        i = (j+1) % n
        shift[3*j:3*j+3, 3*i:3*i+3] = O
        twist = twist @ O
    full = 2*np.cosh(w)*np.eye(3*n)-shift-shift.T
    cov = np.linalg.inv(full)
    clean = np.linalg.inv(base)
    phase = (np.trace(twist)-1)/2
    r = np.exp(-n*w)
    b = (1-r)**2/(1-2*r*phase+r*r)
    err = []
    for k in range(1, 5):
        for subset in combinations(range(0, n, d), k):
            a = [3*j+c for j in subset for c in range(3)]
            T = cov[np.ix_(a, a)]
            Z = clean[np.ix_(subset, subset)]
            err.append(abs(ld(T)-3*ld(Z)-2*np.log(b)))
            for s in (0., .1, 2.):
                diag = np.arange(k)*s*d
                rat = ld(T+np.diag(np.repeat(diag, 3))) - 3*ld(Z+np.diag(diag))
                assert 2*np.log(b)-1e-9 <= rat <= 1e-9
    a = [3*j+c for j in (d, 3*d) for c in range(3)]
    cross = cov[:3, a]
    cond = cov[:3, :3] - cross @ np.linalg.solve(cov[np.ix_(a, a)], cross.T)
    v = np.tanh(x)/(2*np.sinh(w))
    err.append(abs(cond/v-np.eye(3)).max())
    c0 = 1/(np.tanh(2*x)*2*np.sinh(w))
    for t in (0., .03, .7, 5.):
        z = 2*d*t
        info = .5*(ld(cov[:3, :3]+z*np.eye(3))-ld(cond+z*np.eye(3)))
        exact = .5*np.log((c0+z)/(v+z))+np.log((b*c0+z)/(v+z))
        err.append(abs(info-exact))
    return max(err), abs(np.log(b))


def integrate(n, t):
    # x=u^2 resolves the logarithmic endpoint. Construct the reduced
    # covariance by inverting the cyclic four-pin *precision*.
    u = np.arange(1, n+1)*(6/n)
    x = u*u
    A = np.roll(np.eye(4), 1, axis=1)
    P = 1/np.tanh(x)[:, None, None]*np.eye(4) - (A+A.T)/(2*np.sinh(x)[:, None, None])
    C = np.linalg.inv(P)
    Z = 4*t*x[:, None, None]*np.eye(4)
    def logminor(M, indices):
        return np.linalg.slogdet(M[:, indices, :][:, :, indices])[1]
    def mi(M, a, b):
        return .5*(logminor(M, a)+logminor(M, b)-logminor(M, a+b))
    Fs = mi(C+Z*[1, 0, 0, 0], [0], [1, 3])
    Js = mi(C+Z*[1, 0, 1, 0], [0, 2], [1, 3])
    Ms = mi(C+Z, [0, 1], [2, 3])
    # Composite Simpson on [0,6]. All weighted integrands vanish at zero.
    weights = np.where(np.arange(n) % 2, 2., 4.)
    weights[-1] = 1.
    coeff = (6/n)*weights*2*u**5/np.pi**2
    return np.array([coeff @ y for y in (Fs, Js, Ms, 1/(8*x*np.sinh(2*x)))])


if __name__ == '__main__':
    tests = [rotated_covariances(d, x) for d, x in product((2, 5, 9), (.08, .7, 3.))]
    err, omit = np.max(tests, axis=0)
    assert err < 1e-9 and omit > 1
    print("noncommuting circles", len(tests), "nonempty minors", 15*len(tests))
    print("within 1e-9, largest omitted determinant price", f"{omit:.6f}")
    expected = np.r_[np.pi**2*np.array([9/1024, 1/64, 47/(81*64)]), 3/128]
    for n in (768, 1536):
        values = np.array([integrate(n, t) for t in (0., .03, .7, 5.)])
        assert abs(values[0]-expected).max() < 1e-10
        assert np.max(np.diff(values[:, :3], axis=0)) < 0
        print(n, "radial nodes F(0), J(0), M(0), limit of t F(t)")
        print(*(f"{x:.10f}" for x in values[0]))
        print("F(.7), J(.7), M(.7)", *(f"{x:.10f}" for x in values[2, :3]))
