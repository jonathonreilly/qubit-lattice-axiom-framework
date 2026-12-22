"""S^3 rotor. Direct Haar integrations versus spectral bridge derivatives.
No spatial interaction or gauge averaging here. This tests finite identities.
"""
import numpy as np
from numpy.polynomial import Chebyshev

beta = 2.4
m = 30
theta = np.pi * np.arange(1, m + 1) / (m + 1)
t, r = np.cos(theta), np.sin(theta)
haar = 2 * r**2 / (m + 1)
c, wc = np.polynomial.legendre.leggauss(20)
wc /= 2
az = 2 * np.pi * np.arange(32) / 32
z0, z1, z2 = np.broadcast_arrays(
    t[:, None, None], r[:, None, None] * c[None, :, None],
    r[:, None, None] * np.sqrt(1 - c**2)[None, :, None] * np.cos(az))
weight = np.broadcast_to(haar[:, None, None] * wc[None, :, None] / 32, z0.shape)
pairs = t[:, None, None] * t[None, :, None] + r[:, None, None] * r[None, :, None] * c
d = np.arange(1, 23)
chars = np.sin(theta[:, None] * d) / r[:, None]
lam = (haar * np.exp(beta * t)) @ chars / d
lam /= lam[0]
# Each U_l has Chebyshev T coefficients two at like parity, one at index zero.
basis = np.triu(np.fromfunction(lambda i, j: 2. * ((j - i) % 2 == 0),
                                (len(d), len(d))))
basis[0] *= 0.5
K = {i: Chebyshev(basis @ (d * lam**i)) for i in range(1, 14)}
errors = []


def check(left, right):
    errors.append(np.max(np.abs(left - right)))
    assert errors[-1] < 4e-10, (left, right, errors[-1])


def score(i, u):
    return K[i].deriv()(u) / K[i](u)


def exercise(j, k):
    a, b = j - k, j + k
    norm = K[2*j](1.)
    # x is the north pole. Align z along axis one, then integrate y given z.
    pins = haar * K[a](t) * K[b](t) / norm
    check(pins.sum(), 1.)
    yy = K[k](pairs) * (haar * K[j](t))[None, :, None] * wc
    check(yy.sum((1, 2)), K[b](t))
    yy /= yy.sum((1, 2), keepdims=True)
    sa, sj = score(a, t) * r, score(j, t) * r
    backward = (yy * sj[None, :, None] * c).sum((1, 2))
    check(backward, score(b, t) * r)
    sq = (sa[:, None, None]**2 + sj[None, :, None]**2
          - 2 * sa[:, None, None] * sj[None, :, None] * c)
    force = pins @ (yy * sq).sum((1, 2))
    # Integrate the first step before squaring, retaining the Laplacian term.
    first = (haar * np.exp(beta * t))[None, :, None] * wc * K[a-1](pairs)
    first /= first.sum((1, 2), keepdims=True)
    velocity = (first * beta * r[None, :, None] * c).sum((1, 2))
    check(velocity, sa)
    single = (first * (-3 * beta * t + beta**2 * r**2)[None, :, None]).sum((1, 2))
    check(pins @ (single + velocity**2), force)
    check(pins @ sa**2 - (haar * K[j](t)**2) @ sj**2 / norm, force)
    # Zero subtraction from the other pin, integrated using the opposite order.
    zz = K[k](pairs) * (haar * K[a](t))[None, :, None] * wc
    check((zz * sa[None, :, None] * c).sum((1, 2)), K[j](t) * sj)
    bad = []
    for v, w in [((.6, .8, 0), (.48, -.36, .8)),
                 ((-.8, .6, 0), (0., .8, .6))]:
        zv, zw = (q[0]*z0 + q[1]*z1 + q[2]*z2 for q in (v, w))
        # Direct reference conditional integral over x given the two first links.
        h = -3*beta*zv + beta**2*(1-zv**2 + np.dot(v, w)-zv*zw)
        check(np.sum(weight * np.exp(beta*(zv+zw)) * h), 0.)
        base = weight * K[a-1](zv) * K[a-1](zw)

        def marginal(angle, omit=False):
            dot = np.cos(angle) * z0 + np.sin(angle) * z1
            return np.log(np.sum(base * K[b](dot) / (1 if omit else K[a](dot))))

        step = 2e-5
        direct = (marginal(step) - marginal(-step)) / (2*step)
        miss = (marginal(step, True) - marginal(-step, True)) / (2*step)
        bad.append(abs(miss - direct))
        posterior = base * K[b](z0) / K[a](z0)
        predicted = ((backward - sa) / r)[:, None, None] * z1
        check(direct, np.sum(posterior * predicted) / posterior.sum())
    assert force > 0 and min(bad) > 1e-6
    print(f"j={j} k={k} J={force:.10g} omitted denominator min={min(bad):.8g}")


for split in [(4, 1), (6, 3), (6, 2)]:
    exercise(*split)
print(f"{len(errors)} comparisons, maximum absolute error {max(errors):.5g}")
