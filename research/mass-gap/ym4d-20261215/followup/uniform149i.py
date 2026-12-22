"""UV149i. Finite controls for two identities, no infinite-range test."""

from itertools import product
import os
import resource

import mpmath as mp
import numpy as np


def paired(beta):
    # Four values per variable. The middle variable touches both other
    # variables. Project the whole row by a common half-turn.
    n = 4
    x = np.arange(n)*np.pi/2
    pair = 1-np.cos(x[:, None]-x)
    eye = np.eye(n)
    def conv(k):
        m = np.exp(-k*pair)
        return m/m[0].sum()
    ca, cb, co = (conv(k*beta) for k in (.9, .7, .8))
    do = np.diag(np.exp(-.13*beta*(1-np.cos(2*x))))
    to = do @ co @ do
    cs = np.kron(ca, cb)
    A = np.kron(cs, to)
    star = np.exp(-.18*beta*pair)
    dl = (star[:, :, None]*np.exp(-.21*beta*pair)[None, :, :]).ravel()
    T = dl[:, None]*A*dl
    rot = np.roll(eye, 2, axis=0)
    proj = (np.eye(n**3)+np.kron(np.kron(rot, rot), rot))/2
    assert np.max(abs(proj@T-T@proj)) < 1e-14
    J = np.sqrt(2)*proj[:, :n**3//2]
    lam, eig = np.linalg.eigh(J.T@T@J)
    psi = J@eig
    assert lam.min() > 0 and np.max(abs(T@psi-psi*lam)) < 1e-14
    col = np.kron(np.ones((1, n**2))/n, eye)
    b = col@(dl[:, None]*psi)
    inv = psi/dl[:, None]
    mark = np.cos(2*x)
    f = psi.T@(np.repeat(mark, n*n)[:, None]*psi)
    E = np.kron(np.linalg.solve(ca, mark[:, None]*ca), eye)
    E = E*star.ravel()**2/star.ravel()[:, None]**2

    for alpha in (0., .21, .27, 1.):
        def power(m, a):
            val, vec = np.linalg.eigh(m)
            return (vec*val**a)@vec.T
        weighted = (power(to, alpha)@b)*lam**(-alpha)
        B = power(A, -alpha)@inv*lam**alpha
        assert np.linalg.norm(weighted, 2) <= 1/dl.min()+1e-11
        assert np.linalg.norm(B, 2) <= 1/dl.min()+1e-11
        assert np.max(abs(power(A, alpha)@B-inv*lam**alpha)) < 1e-11

    def local(columns, p):
        return np.einsum('xoj,oj,j->x', columns.reshape(n*n, n, -1), b, p)

    ratio = lam[None, :]/lam[:, None]
    errors = []
    for t in (1, 2, 5, 11):
        # Full-space kernel, independent of spectral decomposition.
        K = proj@np.linalg.matrix_power(T, t)
        p = lam**t/sum(lam**t)
        norm = np.trace(K)
        kernel = (K*dl/dl[:, None]).reshape(n*n, n, n*n, n)
        direct = np.einsum('xoyo->x', kernel)/(n*norm)
        H = local(inv, p)
        L = local(inv@(f*ratio), p)
        errors.extend([np.max(abs(direct-H)), np.max(abs(L-E@direct))])
        assert min(H) > 0
        assert np.max(abs(local(inv@(f/ratio), p)-E@direct)) > 1e-3
        bare = np.einsum('xoyo->x', K.reshape(n*n, n, n*n, n))/(n*norm)
        assert np.max(abs(bare-H)) > 1e-5
    assert max(errors) < 1e-11
    return max(errors)


def boundary():
    # Differentiate the regular solution at fixed transverse coordinate.
    # Compare to the coefficients of adjacent characters. No differentiation
    # of Bessel recurrences is used on the character side.
    mp.mp.dps = 55
    def U(l, x):
        p, q = 0, 1
        for _ in range(l+1):
            p, q = q, 2*x*q-p
        return p

    count = 0
    worst = mp.mpf(0)
    for beta, l, k in product((1, 4, 19), (0, 1, 3, 8, 16), (-9, -3, 0, 7, 10)):
        x = mp.mpf(k)/10
        def solution(y):
            r = mp.sqrt(y*y+1-x*x)
            return U(l, y/r)*mp.besseli(l+1, beta*r)/(r*mp.besseli(l+1, beta))
        derivative = mp.diff(solution, x)/beta
        upper = mp.besseli(l+2, beta)*U(l+1, x)
        lower = mp.besseli(l, beta)*U(l-1, x)
        by_shifts = (upper+lower)/(2*mp.besseli(l+1, beta))
        worst = max(worst, abs(derivative-by_shifts))
        count += 1
    assert worst < mp.mpf("1e-45")
    return count, mp.nstr(worst, 4)


if __name__ == "__main__":
    assert __debug__ and os.getpriority(os.PRIO_PROCESS, 0) > 0
    assert os.environ["OPENBLAS_NUM_THREADS"] == os.environ["OMP_NUM_THREADS"] == "1"
    err = [paired(beta) for beta in (1., 1.7, 2.6)]
    print("Projected kernels", len(err)*4, "max error", float(max(err)))
    print("Reversed ratios and omitted half weights rejected at all periods")
    print("Boundary derivative checks and max error", *boundary())
    print("Peak process ru_maxrss", resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
