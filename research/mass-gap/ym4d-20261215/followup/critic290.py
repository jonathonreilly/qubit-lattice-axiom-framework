"""Finite controls for MC290, Python 3 and NumPy, no inferred Wilson constants.

Rational shell and scalar identities. Numerical Gaussian quadrature is
cross-checked at two resolutions, not an interval certificate.
"""
from fractions import Fraction as Q
from itertools import product
from math import comb, erfc, isqrt, pi, sqrt

import numpy as np


def shells():
    # pi < 22/7, round square roots up and bound the exponential
    # remainder by a geometric series beyond degree 48.
    total = Q(0)
    shells = [sum(sum(x*x for x in v) == i for v in product(range(-2, 3), repeat=3))
              for i in range(1, 7)]
    assert shells == [6, 12, 8, 6, 24, 24]
    for i, (n, denom) in enumerate(zip(shells, (24, 88, 240, 540, 1140, 2250)), 1):
        t = Q(22, 7) * Q(isqrt(i*10**12) + 1, 10**6)
        term = partial = Q(1)
        for k in range(1, 49):
            term *= t/k
            partial += term
        assert partial + term*t/(49-t) < denom
        total += Q(n, denom)
    assert total == Q(435007, 940500)
    bound = (total*total + Q(6, 24**2))/2
    assert bound > Q(1, 9)
    print("even massless, rigorous excess lower", bound)


def scalar():
    for q in (Q(1, 4), Q(3, 5), Q(97, 100)):
        eta = 2*q/(1+q)
        assert eta/(2-eta) == q
        assert 2/eta-1 == 1 + (1-q)/q
        # Replacing the random length j+L by its mean loses the bound,
        # already on the linear singular direction of a normal pair.
        assert eta**2 < q
        for k in range(1, 25):
            assert eta**k/(2-eta**k) >= q**k
    # One-bit reset. U=(f(X)+f(Y))/2 is a function of D. Input
    # variance 1, output r, hence E Var(U|Z)=(1-r)/2 exactly.
    for m in (4, 16, 256):
        r = 1-Q(1, m*m)
        a = Q(1, m**4)
        assert (1+r)/2-r == Q(1, 2*m*m)
        assert a*(1-a)*m*(1-r)/2 <= Q(1, 2*m**5)
        assert r**m >= 1-Q(1, m)
        # Every stationary bounded D test has this variance coefficient.
        assert 4*(1-((1-a)**2+a*(1-a)*r)) <= 8*a
    print("scalar, fixed-length failure and rare bit verified")


def finite_channel(order, periodic):
    # A four-state positive Gaussian crossing, multiple pairs per mean.
    # Integrate the actual channel kernel without a transfer prediction.
    x = np.arange(-1., 3.)
    b = np.array([.9, 1.27, .57, 1.19])
    beta = 1.3
    j = 4
    t = np.outer(b, b)*np.exp(-beta*(x[:, None]-x[None, :])**2/2)
    r = t/np.linalg.eigvalsh(t)[-1]
    rho, phi = np.linalg.eigh(r)
    rho, phi = rho[::-1], phi[:, ::-1]
    power = np.linalg.matrix_power(r, j)
    heat = np.trace(power)
    h = np.sqrt(np.diag(power)/heat) if periodic else np.abs(phi[:, 0])
    B = h@r@h
    pair = np.outer(h, h)*r/B
    marg = pair.sum(axis=1)
    sym = pair / np.sqrt(np.outer(marg, marg))
    sigma = np.linalg.eigvalsh(sym)[::-1]
    assert 0 < sigma[-1] and sigma[0] < 1+1e-12
    Gram = phi.T @ (((r@h)/h)[:, None]*phi)
    for k in range(1, 5):
        assert np.prod(rho[:k]) <= np.linalg.det(Gram[:k, :k])*np.prod(sigma[:k])+1e-12
    if periodic:
        assert B < .99999
        w = rho**j/heat
        assert -w@np.log(rho) >= -np.log(B)-w@np.log(sigma)-1e-12
    assert heat/B**j <= sum(sigma**j)+1e-12

    d, inv = np.unique((x[:, None]+x[None, :]).ravel()/2, return_inverse=True)
    nu = np.bincount(inv, weights=pair.ravel())
    z, weight = np.polynomial.legendre.leggauss(order)
    z, weight = 10*z, 10*weight
    dens = sqrt(2*beta/pi)*np.exp(-2*beta*(z[:, None]-d)**2)
    kernel = dens.T @ ((weight/(dens@nu))[:, None]*dens)
    K = kernel*np.sqrt(np.outer(nu, nu))
    eta = np.linalg.eigvalsh(K)[::-1]
    assert max(abs(kernel@nu-1)) < 2e-11
    assert np.all(eta[:4] >= 2*sigma/(1+sigma)-2e-11)
    assert eta[-1] > 0
    H = sum((eta/(2-eta))**j)
    assert H >= sum(sigma**j)-2e-11
    cycles = sum(comb(j+l-1, l)*2.**(-j-l)*np.trace(np.linalg.matrix_power(K, j+l))
                 for l in range(100))
    assert abs(cycles-H) < 2e-11
    # Wrong noise scale fails (4). More noise has been charged here
    # without changing the original crossing.
    dens2 = np.sqrt(beta/(2*pi))*np.exp(-beta*(z[:, None]-d)**2/2)
    K2 = (dens2.T @ ((weight/(dens2@nu))[:, None]*dens2))*np.sqrt(np.outer(nu, nu))
    assert np.linalg.eigvalsh(K2)[-2] < 2*sigma[1]/(1+sigma[1])-.01
    if not periodic:
        f = np.array([-2., .4, .3, 1.])
        f -= f@marg
        P = pair/marg[:, None]
        for n in range(4):
            g = np.linalg.matrix_power(P, n)@f
            u = np.bincount(inv, weights=(pair*(g[:, None]+g[None, :])/2).ravel())/nu
            clipping = np.clip(u, -.3, .3)
            loss = ((g[:, None]-g[None, :])**2*pair).sum()/2
            q = g@pair@g
            assert abs((u*nu)@kernel@(u*nu)-q) < 2e-11
            def variance(v):
                return np.dot(nu, v*v)-(v*nu)@kernel@(v*nu)
            assert variance(clipping) <= variance(u)+2e-11
            assert 2*variance(u) <= loss+2e-11
    return np.r_[heat/B**j, sum(sigma**j), H, eta]



def refresh():
    # Three correlated pairs of signs, Gaussian response to their means.
    # The Walsh monomials in independent noises below are orthogonal.
    # Check both conditional refresh forms with all monomial coefficients
    # at once. Each matrix is a quadratic form on output coefficients.
    xy = np.array(list(product((-1., 1.), repeat=6)))
    x, y = xy[:, :3], xy[:, 3:]
    d = (x+y)/2
    masks = np.array(list(product((False, True), repeat=3)))
    v = np.prod(np.where(masks[None, :, :], d[:, None, :], 1), axis=2)
    for beta in (.1, .9, 2.):
        tau = 1/(4*beta)
        prob = np.exp(beta*(x*y).sum(1)+.6*(x.prod(1)+y.prod(1)))
        prob /= prob.sum()
        delta, first = np.zeros((8, 8)), np.zeros((8, 8))
        for s_mask in masks[1:]:
            coeff = np.prod(np.where((masks & ~s_mask)[None, :, :],
                                     d[:, None, :], 1), axis=2)
            coeff[:, np.any(s_mask & ~masks, axis=1)] = 0
            term = tau**sum(s_mask)*(coeff.T*prob)@coeff
            delta += term
            if sum(s_mask) == 1:
                first += term
        def assert_psd(h):
            assert np.linalg.eigvalsh(h).min() > -2e-12
        assert_psd(delta-first)
        assert (delta-first)[-1, -1] > 0
        for base, extra, diameter in [(x, y, 1), (d, d[:, :0], 2)]:
            conditional = np.zeros_like(delta)
            for i in range(3):
                ext = np.c_[np.delete(base, i, axis=1), extra]
                for row in np.unique(ext, axis=0):
                    same = np.all(ext == row, axis=1)
                    weight = prob[same]
                    centered = v[same]-weight@v[same]/weight.sum()
                    conditional += (centered.T*weight)@centered
            a = erfc(diameter*sqrt(beta/2))
            assert_psd((1-a)*first-a*conditional)
    print("summed conditional refresh forms verified on multilinear tests")


def main():
    shells()
    scalar()
    refresh()
    for periodic in (False, True):
        a, b = (finite_channel(order, periodic) for order in (192, 288))
        assert max(abs(a-b)) < 2e-11
        print("periodic" if periodic else "stationary",
              "Z/B^j, pair heat, channel upper", *b[:3])
    print("finite diagnostics only")


if __name__ == "__main__":
    main()
