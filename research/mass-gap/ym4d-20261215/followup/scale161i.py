"""Scale, kernel and negative controls for UP and CL. Limits as in check160i."""
from fractions import Fraction as F
import itertools
import math

from check160i import monitor, np


def powers():
    # Rational cost model. log D0/log 2=12, log D/log 2=40.
    gamma, eps, xi, h = F(1, 24), F(1, 24), F(1, 100), F(1, 20000)
    s = F(1, 3)-4*gamma-eps/2
    a = 4-xi
    used = gamma+(s+1)/a+4*h*12
    slack = F(1, 3)-h-used
    assert slack > 0
    assert gamma+(s+1)/3 > F(1, 3)
    # A consistent exponent budget does not bound unknown constants.
    assert 1-4*h < 1-3*h < 1-2*h
    print("UP sample slack", slack, "wrong exponent slack", F(1, 3)-gamma-(s+1)/3)


def gaussian():
    # Check the conditional fourth moment directly by tilted scalar quadrature.
    # For standard X and Y with correlation r the conditional density is
    # exp(-(x-r*y)^2/(2*v)+x^2/2)/sqrt(v).
    xs = np.linspace(-12, 12, 24001)
    weights = np.exp(-0.5*xs*xs)*(xs[1]-xs[0])/math.sqrt(2*math.pi)
    errors = []
    for d, y in itertools.product([2, 3, 5, 11], [0, 1, 4, 7]):
        r = 1/d**2
        v = 1-r*r
        density = np.exp(-(xs-r*y)**2/(2*v)+xs*xs/2)/math.sqrt(v)
        measured = math.log(weights@(density**4))/4
        logbase = -(3*math.log(v)+math.log(1+3*r*r))/8
        shift = 1.5*r*r/(1+3*r*r)
        errors.append(abs(measured-logbase-shift*y*y))
        assert 2*d**4*shift/4 < 1
        assert 2*d**5*shift/4 > 1
    assert max(errors) < 1.e-10
    print("UP max conditional log fourth norm error", max(errors))


def split():
    # A parent pin chooses a joint child law on two bits. The true children
    # are correlated even under a completely ordinary parent.
    a = np.array([[0.60, 0.11, 0.05, 0.24],
                  [0.04, 0.24, 0.13, 0.59],
                  [0.13, 0.08, 0.09, 0.70]])
    p = np.array([0.5, 0.25, 0.25])
    joint = p@a
    w = joint.reshape(2, 2)
    product = np.outer(w.sum(axis=1), w.sum(axis=0)).ravel()
    q = joint/product
    likelihood = a/joint
    z = np.array([1., 0., -2.])
    assert abs(p@z) < 1.e-14
    via_tilt = ((p*z)@a)/product
    via_v = (p*z)@likelihood
    assert np.max(np.abs(via_tilt-q*via_v)) < 1.e-13
    assert abs(product@via_tilt) < 1.e-14
    assert abs(product@via_v) > 1.e-3
    lhs = product@(via_tilt**2)
    rhs = math.sqrt((joint@(via_v**4))*(product@(q**3)))
    assert lhs <= rhs
    # Tensor centered contraction has the largest factor on the mean-zero part.
    k = likelihood*np.sqrt(np.outer(p, joint))
    eig = np.linalg.svd(k, compute_uv=False)
    two = np.linalg.svd(np.kron(k, k), compute_uv=False)
    assert abs(eig[0]-1) < 1.e-13
    assert abs(two[1]-eig[1]) < 1.e-13
    assert abs(two[1]-eig[1]**2) > 0.05
    print("CL split, upper, omitted ratio bias, tensor norm",
          lhs, rhs, product@via_v, two[1])


def parity():
    # Two independent four-bit blocks conditioned on parity zero in each.
    words = np.array(list(itertools.product(range(2), repeat=8)))
    rare = (words.reshape(-1, 2, 4).sum(axis=2) % 2 == 0).all(axis=1)
    p = rare.mean()
    assert p == 0.25
    h = (rare-p)/math.sqrt(p*(1-p))
    q = 1/64
    k = (1+q*np.outer(h, h))/len(words)
    assert k.min() > 0 and np.max(np.abs(k.sum(axis=1)-1)) < 1.e-13
    assert np.linalg.norm(k@h-q*h) < 1.e-12
    tilted = k[rare].mean(axis=0)
    seen = 0
    for width in range(1, 4):
        for cols in itertools.combinations(range(8), width):
            indices = words[:, cols]@(2**np.arange(width))
            masses = np.bincount(indices, weights=tilted)
            assert np.max(np.abs(masses-2.**(-width))) < 1.e-12
            seen += 1
    lag = np.linalg.matrix_power(k, 3)[rare][:, rare].sum()/rare.sum()
    expected = p+(1-p)*q**3
    assert abs(lag-expected) < 1.e-12 and lag > p
    print("Parity unchanged marginals, lag-three excess", seen, lag-p)


if __name__ == "__main__":
    powers()
    gaussian()
    split()
    parity()
    print("Scale tests passed, peak bytes", monitor())
