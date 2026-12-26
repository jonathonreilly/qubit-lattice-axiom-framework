"""Finite controls for MA198. Python 3, NumPy. No Wilson sampling."""
from itertools import product
from math import exp, log, sqrt
import numpy as np


def check():
    pi = np.array([.12, .26, .62])
    rho = .83
    H, r = 10, 2
    j, t = H//2, H//2-r
    def k(l):
        return 1 + rho**l * (np.diag(1/pi) - 1)
    Z = 1 + 2*rho**H
    # Independent computation with Haar replaced by counting measure.
    T = np.sqrt(pi[:, None]*pi[None, :])*k(1)
    assert np.allclose(T @ np.sqrt(pi), np.sqrt(pi))
    J = np.einsum('xu,uy,yx->xuy', *(np.linalg.matrix_power(T, l)
                                     for l in (r, t, j))) / Z
    assert abs(J.sum()-1) < 1e-14
    xu, xy = J.sum(axis=2), J.sum(axis=1)
    X = xu.sum(axis=1)
    yp = J/xu[:, :, None]
    y0 = xy/X[:, None]
    lam = yp/y0[:, None, :]
    d = (yp*np.log(lam)).sum(axis=2)
    a = np.log(np.outer(np.diag(k(H)), np.diag(k(2*t)))/k(H-r)**2)
    assert np.allclose((yp*lam).sum(axis=2), np.exp(a))
    assert (d >= -1e-13).all() and (a >= d-1e-13).all()
    F = k(r) @ (pi*np.sqrt(np.diag(k(2*t))))
    w = 3*log(np.sum(pi*np.diag(k(H))**(2/3)*F**(2/3))/Z)
    assert abs(3*log(X@(((xu*np.exp(a/2)).sum(axis=1)/X)**(2/3)))-w) < 1e-12
    assert (xu*a).sum() <= w <= log((1+2*rho**(2*t))/Z)
    assert abs(w-3*log(np.sum(pi*np.diag(k(H))**(2/3)
                             *(k(r) @ np.sqrt(np.diag(k(2*t))))**(2/3))/Z)) > .5

    signs = np.array(list(product((-1, 1), repeat=3)))
    means = np.array([[-.86, .65, .32], [.91, -.4, .18], [.1, .2, -.71]])
    prob = ((1+means[:, None, :]*signs)/2).prod(axis=2)
    sx = (xu @ prob)/X[:, None]
    pred = np.zeros((3, len(signs), 3))
    for i in range(3):
        for k0, b in enumerate(signs):
            same = (signs[:, :i] == b[:i]).all(axis=1)
            pred[:, k0, i] = (sx[:, same] @ signs[same, i])/sx[:, same].sum(axis=1)
    U = signs[None, :, :] - pred
    assert np.max(abs(np.einsum('xs,xsi->xi', sx, U))) < 1e-14
    D = np.einsum('us,xsi->xui', prob, U)
    pair = np.einsum('us,xsi,xsk->xuik', prob, U, U)/4
    # The second predictor has actually read the first sign.
    assert np.max(abs(pair[:, :, 0, 1]-D[:, :, 0]*D[:, :, 1]/4)) > .005
    for b in [0., .04, .15, .5, 3.]:
        keep = a <= b
        eps = xu[~keep].sum()
        h2 = -sum(p*log(p) for p in (eps, 1-eps) if p > 0)
        B = np.einsum('xuy,xu,xui->xyi', J, keep, D)/xy[:, :, None]
        L = (xy*(B*B).sum(axis=2)).sum()
        assert L <= 2*((keep*xu*d).sum()+h2)+1e-12
        C = np.einsum('xuy,xu,xuik->xyik', J, keep, pair)/xy[:, :, None, None]
        z = log(1+exp(b))
        assert (xy*np.triu(C*C, 1).sum(axis=(2, 3))).sum() <= (z*z+2*z)/4
        # Compute the selected posterior divergence by enumerating all strings.
        S = np.einsum('xuy,xu,us->xys', J, keep, prob)/xy[:, :, None]
        p = S.sum(axis=2)
        kl = np.zeros_like(p)
        for x, y in product(range(3), repeat=2):
            if p[x, y]:
                q = S[x, y]/p[x, y]
                kl[x, y] = q@np.log(q/sx[x])
        assert (xy*p*p*np.exp(kl)).sum() <= (xu*keep*np.exp(a)).sum()+1e-12
        assert L <= 2*(xy*p*p*kl).sum()+1e-12

    # A common sector mask destroys the unmasked lower if spatial means fluctuate.
    # At fixed resolution one binary factor has a positive information cost.
    p = np.array([[1., -1.], [-1., 1.]])
    def step(l):
        return (1+exp(-l/4)*p)/2
    P = np.einsum('xu,uy,yx->xuy', step(2), step(2), step(4))/(1+exp(-2))
    q = np.sum(P*np.log(P*P.sum(axis=(1, 2))[:, None, None] /
                        (P.sum(axis=2)[:, :, None]*P.sum(axis=1)[:, None, :])))
    assert q > .01
    for L in (8, 30, 100):
        eps, n = 1/log(L), int(np.ceil(L**3*log(L)))
        log_scale = (log(eps/(1-eps))-n*log(1+exp(-2)))/8
        assert abs(exp(8*log_scale+n*log(1+exp(-2)))-eps/(1-eps)) < 1e-9
        assert abs(eps*n*q/L**3-q) <= q/(L**3*log(L))
        # T=1 on the rare static sector, T=0 otherwise, G selects the latter.
        assert (1-eps)**2*eps > 0
        assert 0 >= (1-eps)**2*eps-2*eps*(1-eps)
    print("MA198 conditional moments, deletion, ordered pairs and sector controls passed")


if __name__ == "__main__":
    check()
