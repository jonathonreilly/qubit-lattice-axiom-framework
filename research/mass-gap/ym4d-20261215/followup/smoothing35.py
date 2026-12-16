"""SM35. Small deterministic observation channels, ordinary true-norm tests."""
from itertools import combinations, product
from math import cos, exp, factorial, pi, sqrt

import numpy as np


def vectors(n):
    x = np.array(list(product([-1., 1.], repeat=n)))
    subsets = [s for k in range(n+1) for s in combinations(range(n), k)]
    return x, subsets, np.array([x[:, s].prod(axis=1) for s in subsets]).T


def tensor(mats):
    result = np.array([[1.]])
    for matrix in mats:
        result = np.kron(result, matrix)
    return result


def norm(v, prob):
    return sqrt(prob @ abs(v)**2)


def finite_channel():
    eps = 1.e-10
    n = 5
    x, subsets, basis = vectors(n)
    deg = np.array(list(map(len, subsets)))
    bias = np.array([[.24, -.16, .16, -.19, .21],
                     [-.16, .15, .10, .21, -.15],
                     [.12, -.08, -.25, .11, .20]])
    prior = np.array([.15, .51, .34])
    delta = np.abs(bias).max(axis=0)
    costs = delta**2/(1-delta**2)
    s = costs.sum()
    laws = np.prod((1+bias[:, None, :]*x[None, :, :])/2, axis=2)
    prob = prior@laws
    test = np.array([1., -1., .6])
    test /= norm(test, prior)
    g = (prior*test)@laws/prob
    I = np.eye(2)
    fair = np.full((2, 2), .5)
    avgs = [[np.tile([(1-a)/2, (1+a)/2], (2, 1)) for a in row]
            for row in bias]

    # Direct conditional product projections test the mixed difference cost.
    for subset in subsets[1:]:
        loss = 0.
        for weight, law, av in zip(prior, laws, avgs):
            projector = tensor([I-m if j in subset else I
                                for j, m in enumerate(av)])
            loss += weight * norm(projector@g, law)**2
        b = len(subset)
        assert loss <= 9**b*factorial(b)**2*costs[list(subset)].prod()+eps

    # The two endpoint errors are tested separately with full matrices.
    for t in (.02, .18, .63):
        T = tensor([(1-t)*I+t*fair]*n)
        mismatch = smoothing = 0.
        for weight, law, av in zip(prior, laws, avgs):
            U = tensor([(1-t)*I+t*m for m in av])
            mismatch += weight*norm((T-U)@g, law)**2
            smoothing += weight*norm(g-U@g, law)**2
        assert mismatch <= exp(s*t)-1+eps
        assert smoothing <= s*t+eps

    for k in range(1, n+1):
        # True-norm residual by weighted least squares, without inverse tilt.
        low = basis[:, deg < k]
        coeff = np.linalg.lstsq(np.sqrt(prob[:, None])*low,
                                np.sqrt(prob)*g, rcond=None)[0]
        F = g-low@coeff
        F /= norm(F, prob)
        assert np.linalg.norm((prob*F)@low) < eps
        assert abs((prob*F)@g - (prior*test)@(laws@F)) < eps
        # Expansion computed independently of the Kronecker noise matrix.
        fourier = ((prob*F)@basis)*(basis.T@g)/len(prob)
        assert np.linalg.norm(fourier[deg < k]) < eps
        omega = 1.19
        exponent = pi/(2*omega)
        for radius, theta in product((.03, .24, .69, 1.15, 2.), (-.9, 0., .62)):
            w = radius*np.exp(1j*theta)
            z = (1-w)/(1+w)
            T = tensor([fair+z*(I-fair)]*n)
            val = (prob*F)@T@g
            assert abs(val-fourier@(z**deg)) < eps
            bound = exp(.5*s*w.real/cos(omega)**2)
            bound *= abs((1-w**exponent)/(1+w**exponent))**k
            assert abs(val) <= bound+eps
        print('k', k, 'actual residual pairing', round(float((prob*F)@g), 10))


def counterexample():
    x, _, basis = vectors(3)
    for delta in (.10, .25, .40):
        signs = np.array([-1., 1.])
        joint = .5*np.prod((1+delta*signs[:, None, None]*x[None, :, :])/2,
                           axis=2)
        prob = joint.sum(axis=0)
        F = x.prod(axis=1)/(8*prob)
        # The wrong subspace and its putative Bernoulli bound both fail.
        assert max(abs((prob*F)@basis[:, :-1])) < 1.e-12
        assert max(abs(F@basis[:, :-1]/8)) > 1.e-4
        obtained = (signs@joint@F/norm(F, prob))**2
        d = delta**2
        formula = 4*d**3*(1-d)/((1+3*d)*(1+2*d))
        assert abs(obtained-formula) < 1.e-12
        assert obtained > d**3
        print('delta', delta, 'ratio to proposed tail', round(obtained/d**3, 8))


if __name__ == '__main__':
    finite_channel()
    counterexample()
