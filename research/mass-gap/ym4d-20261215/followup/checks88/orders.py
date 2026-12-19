"""Finite CT88, JP88 and WP88 algebra checks. Use positive nice and one thread."""
from fractions import Fraction as Q
from itertools import product
import os
import sys

from controls import watch

import numpy as np
from numpy.polynomial.hermite_e import hermegauss


def regression():
    """Exact two-variable posterior with a redundant third coordinate."""
    prior = [Q(i, 10) for i in (1, 2, 3, 4)]
    force = [(1, 0, 1), (1, 1, 2), (-2, 1, -1), (2, -2, 0)]
    channel = [[Q(u, 9), Q(v, 9), Q(9-u-v, 9)]
               for u, v in [(3, 3), (2, 6), (5, 3), (1, 1)]]
    i3 = range(3)
    i4 = range(4)

    def mean(value):
        return sum(prior[a]*value(a) for a in i4)

    post = [[mean(lambda a: channel[a][y]*force[a][j]) /
             mean(lambda a: channel[a][y]) for j in i3] for y in i3]
    g = [[sum(channel[a][y]*post[y][j] for y in i3) for j in i3] for a in i4]

    def cov(u, v):
        return [[mean(lambda a: u[a][i]*v[a][j])
                 - mean(lambda a: u[a][i])*mean(lambda a: v[a][j])
                 for j in i3] for i in i3]

    sigma, gamma, s = cov(force, force), cov(g, force), cov(g, g)
    assert all(gamma[i][j] == gamma[j][i] for i, j in product(i3, repeat=2))
    assert any(sum(sigma[i][k]*gamma[k][j]-gamma[i][k]*sigma[k][j]
                   for k in i3) for i, j in product(i3, repeat=2))
    price = sum(s[i][j]*sigma[i][j] for i, j in product(i3, repeat=2))
    left = sum(gamma[i][j]**2 for i, j in product(i3, repeat=2))
    assert 0 < left < price
    mu = [mean(lambda a: force[a][i]) for i in i3]
    centered = sum(prior[a]*prior[c]*sum((g[a][i]-mu[i])*(force[c][i]-mu[i])
                                         for i in i3)**2
                   for a, c in product(i4, repeat=2))
    assert centered == price
    # If g=(0,a1) and independent centered a1,a2 have variances 4,1,
    # then Cov(g,a) is not symmetric. Its square exceeds the price.
    prior = [Q(1, 4)]*4
    force = [(u, v, 0) for u, v in product((-2, 2), (-1, 1))]
    g = [(0, u, 0) for u, v, _ in force]
    sigma, gamma, s = cov(force, force), cov(g, force), cov(g, g)
    assert sum(gamma[i][j]**2 for i, j in product(i3, repeat=2)) == 16
    assert sum(s[i][j]*sigma[i][j] for i, j in product(i3, repeat=2)) == 4
    return price-left


def joint(n):
    """Two circle coordinates. Evaluate the heat derivative by Fourier modes."""
    a = 2*np.pi*np.arange(n)/n
    x, z = np.meshgrid(a, a, indexing="ij")
    p = np.exp(0.72*np.cos(x) + 0.36*np.sin(z-2*x) - 0.41*np.cos(x+z))
    p /= p.mean()
    k = np.fft.fftfreq(n)*n
    kx, kz = np.meshgrid(k, k, indexing="ij")

    def transform(v, mult):
        return np.fft.ifft2(np.fft.fft2(v)*mult).real

    def derivative(v):
        return np.stack([transform(v, 1j*j) for j in (kx, kz)], axis=-3)

    m = derivative(np.log(p))/2
    dm = derivative(m)
    label = 0.5+0.24*np.sin(z-x)
    weights = np.stack((label, 1-label))
    m_label = derivative(np.log(p*weights))/2
    delta = m_label-m
    pcov = np.einsum("axy,aixy,ajxy->ijxy", weights, delta, delta)
    mean_dm = np.einsum("axy,aijxy->ijxy", weights, derivative(m_label))
    assert np.max(np.abs(mean_dm-dm+2*pcov)) < 1e-9
    assert np.max(np.abs(mean_dm-dm)) > 0.01

    def assess(t):
        kernel = np.exp(-t*(kx*kx+kz*kz))

        def heat(v):
            return transform(v, kernel)

        q = heat(p)
        h = heat(m*p)/q
        c = heat(p*m[:, None]*m[None, :])/q-h[:, None]*h[None, :]
        approx = heat(p*dm)/q
        gradient = derivative(h)
        assert np.max(np.abs(gradient-approx-2*c)) < 1e-9
        assert np.max(np.abs(gradient-approx)) > 0.01
        loss = (p*m**2-q*h**2).sum()/n**2
        return loss, 2*(q*gradient**2).sum()/n**2

    t, e = 0.134, 1.e-5
    rate = assess(t)[1]
    diff = (assess(t+e)[0]-assess(t-e)[0])/(2*e)
    assert abs(rate-diff) < 1.e-8
    return rate


def pilot(n, order):
    """One circle, two labels. Integrate the actual observed Gaussian density."""
    x = 2*np.pi*np.arange(n)/n
    p = np.exp(0.65*np.cos(x)+0.12*np.sin(2*x))
    p /= p.sum()
    b = -0.65*np.sin(x)+0.24*np.cos(2*x)
    db = -0.65*np.cos(x)-0.48*np.sin(2*x)
    label = 0.5+0.2*np.sin(x)
    weights = np.stack((label, 1-label))
    by = b+np.stack((0.2*np.cos(x), -0.2*np.cos(x)))/weights
    k = np.fft.fftfreq(n)*n
    obs, gh = hermegauss(order)
    gh /= np.sqrt(2*np.pi)
    obs = obs[:, None]

    def experiment(t, r):
        def heat(v):
            return np.fft.ifft(np.fft.fft(v)*np.exp(-t*k*k)).real

        tilt = np.exp(np.sqrt(r)*b*obs-0.5*r*b**2)
        shift = np.sqrt(r)*db*(obs-np.sqrt(r)*b)

        def terms(den, score):
            prior = den[:, None, :]
            tilted = tilt*prior
            joint = heat(tilted)
            display = heat(prior)
            assert joint.min() > 0
            mass = gh[:, None]*joint
            given = tilted.sum(-1, keepdims=True)/prior.sum(-1, keepdims=True)
            info = (mass*np.log(joint/display/given)).sum()
            divergence = (mass*np.log(joint/display)).sum()
            pred = heat(tilted*b)/joint
            pred2 = (mass*pred**2).sum()
            score = score[:, None, :]
            change = heat(tilted*score)/joint-heat(prior*score)/display
            fisher = (mass*(change+heat(tilted*shift)/joint)**2).sum()
            missing = (mass*change**2).sum()
            return np.array([divergence, info, pred2, fisher, missing])

        base = terms(p[None, :], b[None, :])
        fine = terms(p*weights, by)
        return fine[0]-base[0], fine[2]-base[2], np.stack([base, fine])

    t, r, e = 0.167, 0.193, 1.e-5
    info, gain, direct = experiment(t, r)
    slope = (experiment(t, r+e)[0]-experiment(t, r-e)[0])/e
    assert abs(slope-gain) < 1.e-8
    time = (experiment(t-e, r)[2][:, 1]-experiment(t+e, r)[2][:, 1])/(2*e)
    assert np.max(np.abs(direct[:, 3]-time)) < 1.e-8
    assert np.min(np.abs(direct[:, 4]-time)) > 1.e-4
    return np.array([2*info/r, gain, *time])


if __name__ == "__main__":
    print("CT88 exact noncommuting singular regression, strict slack", regression())
    first, last = joint(64), joint(80)
    assert abs(first-last) < 1.e-9
    print("JP88 grids 64 and 80, joint heat loss derivative %.9f, errors < 1e-8" % last)
    print("omitting either covariance term gives error > 0.01")
    small, large = pilot(48, 24), pilot(64, 36)
    assert np.max(np.abs(small-large)) < 1.e-9
    print("WP88 normalized information %.9f, gain %.9f" % tuple(large[:2]))
    print("display score gains %.9f and %.9f" % tuple(large[2:]))
    print("time and precision derivative errors < 1e-8")
    print("omitting channel differentiation gives errors > 1e-4")
    print("finite algebra and floating controls only")
    print("nice", os.getpriority(os.PRIO_PROCESS, 0), "peak resident bytes", watch(),
          file=sys.stderr)
