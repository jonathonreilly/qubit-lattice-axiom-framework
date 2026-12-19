"""Deterministic small-model checks, with no claim about a Wilson spectrum."""
from math import cos, sin, sqrt
import os
import resource
import sys

import numpy as np


def memory():
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    if sys.platform != 'darwin':
        peak *= 1024
    assert peak < 1_000_000_000
    return peak


def quad(order, dim):
    x, w = np.polynomial.hermite_e.hermegauss(order)
    w /= w.sum()
    idx = np.indices((order,) * dim).reshape(dim, -1).T
    return x[idx], np.prod(w[idx], axis=1)


def mul(x, y):
    return np.r_[x[0]*y[0]-x[1:]@y[1:],
                 x[0]*y[1:]+y[0]*x[1:]+np.cross(x[1:], y[1:])]


def unit(x):
    return x / np.linalg.norm(x)


def posterior(prior, signals, points):
    log_density = points @ signals.T - 0.5*np.sum(signals**2, axis=1)
    weighted = np.exp(log_density) * prior
    return weighted / weighted.sum(axis=1, keepdims=True), np.log(weighted.sum(axis=1))


def cov(prob, a, b):
    return prob @ (a*b) - (prob @ a)*(prob @ b)


def frame(order):
    # One pin, true unit-quaternion exponential weights, a discrete interior.
    z, w = quad(order, 3)
    atoms = np.array([unit(v) for v in ([2, 1, -2, 1], [1, 0, 2, 2],
                                         [-1, 3, 1, -1], [1, -3, 2, 1])])
    mass = np.array([2., 5., 1., 3.])
    x = unit([1., -2., 1., 3.])
    e = np.eye(4)[1:]
    beta, r, actual = 1.13, .22, 2

    def at(y):
        prior = mass * np.exp(beta*atoms@y)
        prior /= prior.sum()
        a = beta*atoms@np.stack([mul(b, y) for b in e]).T
        h = sqrt(r)*a
        prob, _ = posterior(prior, h, z+h[actual])
        means = prob @ a
        second = (a.T*(w@prob))@a - (means.T*w)@means
        return prior, a, prob, means, second

    prior, a, prob, avg, second = at(x)
    hermite = (avg.T*w)@z / sqrt(r)
    first_err = np.max(abs(hermite-second))
    no_correction = correct = derivative = 0.
    step = 1.e-5
    for k in range(3):
        p = beta*atoms@np.stack([mul(b, mul(e[k], x)) for b in e]).T
        plus = at(cos(step)*x + sin(step)*mul(e[k], x))
        minus = at(cos(step)*x - sin(step)*mul(e[k], x))
        ds = (plus[-1]-minus[-1])/(2*step)
        dg = w@(plus[-2]-minus[-2])/(2*step)
        for i in range(3):
            W = prob@p[:, i] + cov(prob, a[:, i], a[:, k])
            for b in range(3):
                W += r*(cov(prob, a[:, i], a[:, b])*(p[actual, b]-prob@p[:, b])
                        + cov(prob, a[:, i], p[:, b])*(a[actual, b]-avg[:, b]))
            derivative = max(derivative, abs(w@W-dg[i]))
            rhs = (w*W)@z/sqrt(r)
            no_correction = max(no_correction, np.max(abs(rhs-ds[i])))
            rhs += np.array([w@cov(prob, a[:, i], p[:, j]) for j in range(3)])
            correct = max(correct, np.max(abs(rhs-ds[i])))
        memory()

    # Integrate the two posterior draws for QP93 directly, one draw at a time.
    v = a - prior@a
    pair = np.empty((len(prior), len(prior)))
    divergence = 0.
    gain = 0.
    for i, pi in enumerate(prior):
        post, ratio = posterior(prior, sqrt(r)*v, z+sqrt(r)*v[i])
        pair[i] = pi*(w@post)
        divergence += pi*(w@ratio)
        gain += pi*(w@np.sum((post@v)**2, axis=1))
    kl = np.sum(pair*np.log(pair/np.outer(prior, prior)))
    cross = np.sum(pair*(v@v.T))
    slack = r*cross-divergence-kl
    print('frame', order, 'S g-prime S-prime dropped-term',
          *(f'{x:.3g}' for x in (first_err, derivative, correct, no_correction)),
          'duplicate slack', f'{slack:.9g}', 'gain-cross', f'{abs(gain-cross):.3g}')
    assert slack > 0. and no_correction > 1.e-2
    if order >= 24:
        assert max(first_err, derivative, correct, abs(gain-cross)) < 2.e-7


def channels(order):
    # Two correlated binary unit transports. With the pin held fixed, each
    # pair of Gaussian readings reduces to one scalar sufficient statistic.
    z, w = quad(order, 2)
    q = np.array([[1., 1.], [1., -1.], [-1., 1.], [-1., -1.]])
    prior = np.array([.42, .06, .15, .37])
    tangent = np.array([.71, 1.09])
    select = np.array([.8, .33, .61, .17])

    def evaluate(s, t):
        scale = np.sqrt(s*tangent**2 + t)
        full = q*scale
        K = Uq = Ul = info = Ud = 0.
        for i, pi in enumerate(prior):
            y = z+full[i]
            post, ll = posterior(prior, full, y)
            means = post@q
            for j in range(2):
                tile, logtile = posterior(prior, full[:, j:j+1], y[:, j:j+1])
                ll -= logtile
                gain = pi*w@(means[:, j]-tile@q[:, j])**2
                Uq += gain
                Ul += gain*tangent[j]**2
            K += pi*w@ll
            for label in (select, 1.-select):
                p = post@label
                pred = (post*label)@q/p[:, None]
                info += pi*label[i]*(w@np.log(p/(prior@label)))
                Ud += pi*label[i]*(w@np.sum((pred-means)**2, axis=1))
        return np.array([K, Uq, Ul, info, Ud])

    s, t, step = .12, .17, 1.e-5
    K, Uq, Ul, info, Ud = evaluate(s, t)
    ds = (evaluate(s+step, t)-evaluate(s-step, t))/step
    dt = (evaluate(s, t+step)-evaluate(s, t-step))/step
    errors = [abs(ds[0]-Ul), abs(dt[0]-Uq), abs(dt[3]-Ud)]
    # Total correlation and label information by density quadrature versus
    # the integrated gain on two distinct paths through the precision plane.
    points, weights = np.polynomial.legendre.leggauss(18)
    KP = IP = 0.
    for u, weight in zip((points+1)/2, weights/2):
        _, gq, gl, _, _ = evaluate(s*u, t*u)
        KP += weight*(t*gq+s*gl)/2
        IP += weight*t*evaluate(0, t*u)[4]/2
    errors += [abs(K-KP), abs(evaluate(0, t)[3]-IP)]
    print('channel', order, 'K I', f'{K:.9g}', f'{info:.9g}',
          'two partials, label partial, two paths', *(f'{x:.3g}' for x in errors))
    assert min(Uq, Ul, Ud, info, K) > 0.
    if order >= 40:
        assert max(errors) < 3.e-7
    memory()


def exponents():
    H = 2048
    # Compare the powers of two exactly, never form a spatial volume.
    assert 12**2 - 24*2**2 == 48
    slack = H**2//4 - 30*24*13**2
    assert slack > 0
    for i in range(2, 5000):
        assert (i+1)**2-i**2-i >= i
    for j in range(1, 48):
        # Recurrence with a deliberately large common comparison constant.
        if j == 1:
            cost = 0
        else:
            h = H**(j-1)
            cost = 21+max(cost-11*(j-1), -h//2)
        assert cost <= 21*(j-1)-11*j*(j-1)//2
    print('scale exponent margins', 48, slack, 'recurrence stages', j)


if __name__ == '__main__':
    assert os.getpriority(os.PRIO_PROCESS, 0) >= 1
    for key in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS',
                'NUMEXPR_NUM_THREADS', 'VECLIB_MAXIMUM_THREADS'):
        assert os.environ[key] == '1'
    print('Python', sys.version.split()[0], 'NumPy', np.__version__,
          'nice', os.getpriority(os.PRIO_PROCESS, 0))
    for order in (12, 24, 32):
        frame(order)
    for order in (20, 40, 56):
        channels(order)
    exponents()
    print('Finite diagnostics only. No Wilson spectral claim.')
    print('peak resident bytes', memory(), file=sys.stderr)
