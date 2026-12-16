"""Finite controls for TH37. No Wilson ensemble simulation."""
import itertools
import math
import numpy as np


def split_control():
    # k overlapping coordinates are obtained by adding residual Gaussian noise.
    j, m = 4, 15
    one = np.ones((j, 1))
    projection = one @ one.T / j
    root = math.sqrt(m - j) * projection + math.sqrt(m) * (np.eye(j) - projection)
    covariance = one @ one.T + root @ root.T
    assert np.allclose(covariance, m * np.eye(j))
    assert not np.allclose(one @ one.T + (m - 1) * np.eye(j), covariance)
    # Analytic Gaussian characteristic functions evaluated on product characters.
    # Variance is E|Y-EY|^2 for a unit norm complex exponential.
    ratios = []
    for q in itertools.product(range(-2, 3), repeat=j):
        if not any(q):
            continue
        freq = np.array(q, dtype=float) * 0.05
        total = float(freq @ covariance @ freq)
        residual = float(np.linalg.norm(root @ freq)**2)
        ratios.append((math.exp(-residual) - math.exp(-total)) / -math.expm1(-total))
    assert max(ratios) < j/m
    assert max(ratios) > 1/m
    print(f'split j={j} m={m} largest tested variance ratio {max(ratios):.8f} ceiling {j/m:.8f}')


def sign_information():
    # A size-three product of two-state stationary chains with unequal
    # positive correlations. This probes the sign-chain argument separately.
    alph = np.array(list(itertools.product((-1., 1.), repeat=3)))
    r = np.array([0.91, 0.7, 0.52])
    P = np.prod((1+alph[:, None, :]*alph[None, :, :]*r)/2, axis=2)
    scale, tau = .4, .5
    A = scale*alph + tau*alph[:, [1, 2, 0]]
    u = 4
    Pi = sum(np.outer(v, v) for v in alph.T)/len(alph)
    w = np.sum((Pi @ A)**2, axis=0) / len(alph)
    eps = .3
    channel = np.prod((1+eps*A[:, None, :]*alph[None, :, :])/2, axis=2)
    law = channel.sum(axis=0) / len(alph)
    pair = channel.T @ np.linalg.matrix_power(P, u) @ channel / len(alph)
    info = np.sum(pair * np.log(pair / np.outer(law, law)))
    ordinary = math.log(np.trace(np.linalg.matrix_power(P, 2*u)))
    residual = np.empty_like(A)
    for k in range(3):
        same = (alph[:, None, :k] == alph[None, :, :k]).all(axis=2)
        post = channel @ same
        predictor = (post.T @ A[:, k]) / post.sum(axis=0)
        residual[:, k] = alph[:, k] - eps*predictor
    pred = channel @ residual
    widths = np.sum((Pi @ pred)**2, axis=0) / len(alph)
    assert np.all(widths >= eps**2*w/4)
    diag = np.diag(residual.T @ pair @ residual)
    assert np.all(diag >= min(r)**u * widths - 1e-14)
    lower = eps**4 * min(r)**(2*u) * np.sum(w*w)/32
    assert lower <= (diag @ diag)/2 <= info <= ordinary
    assert np.linalg.norm(residual.T @ np.outer(law, law) @ residual) < 1e-14
    print(f'paired signs lower={lower:.9g} information={info:.9g} log heat={ordinary:.9g}')


def bridge():
    # Independent numerical quadrature for the adjoint attenuation at 1.
    # Integral representation E|Im q|^2 = 3 int_0^infty
    # (1+2t)^(-3) exp(-z*t/(1+2t)) dt, use v=1/(1+2t).
    x, w = np.polynomial.legendre.leggauss(150)
    v = (1+x)/2
    vals = []
    for z in (1., 10., 100., 1000.):
        att = 1 - np.dot(w, v*np.exp(-z*(1-v)/2))
        closed = 1 - 4/z + 8*(-math.expm1(-z/2))/z**2
        assert math.isclose(closed, att, abs_tol=2e-13)
        assert 0 < att < math.exp(-.25/(1+z))
        vals.append(float(round(z*(1-att), 6)))
    print('bridge z(1-s_z) at 1,10,100,1000:', vals)


def massless():
    # Continuum spectral law 3x^2 dx on [0,1], direct quadrature vs Laplace.
    x, w = np.polynomial.legendre.leggauss(200)
    x = (1+x)/2
    w = 1.5*x*x*w
    ans = []
    for t in (8., 32., 128., 512.):
        c = w @ np.exp(-t*x)
        assert abs(c / (6*(1-math.exp(-t)*(1+t+t*t/2))/t**3)-1) < 1e-10
        ans.append(float(round((w @ np.exp(-(t+1)*x))/c, 7)))
    assert all(b > a for a, b in zip(ans, ans[1:]))
    print('massless unit increment ratios at 8,32,128,512:', ans)


if __name__ == '__main__':
    split_control()
    sign_information()
    bridge()
    massless()
