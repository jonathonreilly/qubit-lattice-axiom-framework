"""CM121 finite controls. Python 3 and NumPy, deterministic enumerations."""
from itertools import product
from math import exp, log
import numpy as np


def circle(n, p):
    """Full cyclic weight, then both skeleton disintegrations."""
    a = exp(-1)
    k = a * np.eye(2) + (1-a) * np.array([1-p, p])
    words = np.array(list(product((0, 1), repeat=n)))
    prob = k[words, np.roll(words, -1, axis=1)].prod(axis=1)
    np.testing.assert_allclose(prob.sum(), 1+a**n, rtol=1e-13)
    prob /= prob.sum()
    radix = 2**np.arange(n//2-1, -1, -1)
    odd, even = words[:, 1::2] @ radix, words[:, ::2] @ radix
    j = np.zeros((2**(n//2),)*2)
    np.add.at(j, (odd, even), prob)
    pi = (j.sum(axis=1), j.sum(axis=0))
    kernels = (j / pi[1], j.T / pi[0])
    joint = np.zeros((2, len(j)))
    np.add.at(joint, (words[:, 0], odd), prob)
    mu = joint.sum(axis=1)
    np.testing.assert_allclose(mu[1], (p+(1-p)*a**n)/(1+a**n), rtol=1e-13)
    return pi, kernels, mu, joint/mu[:, None]/pi[0]


def law_tests():
    a, alpha = exp(-1), 0.05
    eta = 2*a/(1+a*a)
    assert alpha < (1-eta*eta)/8
    n = 8
    pi, kernels, mu, r = circle(n, 0.5)
    spins = 2*np.array(list(product((0, 1), repeat=n//2)))-1
    x = spins.T
    y = x @ kernels[0]
    g = (x*pi[0]) @ x.T
    gp = (y*pi[1]) @ y.T
    eig = np.linalg.eigvals(np.linalg.solve(g, gp))
    np.testing.assert_allclose(np.max(eig.real), eta**2, rtol=1e-12)
    np.testing.assert_allclose(r[1]-1, eta*(x[0]+x[-1])/2, atol=1e-14)
    first = None
    for i in range(n+1):
        k, pn = kernels[i%2], pi[1-i%2]
        gamma = (1+alpha)/2
        b = (mu @ (r**gamma @ k)**2) @ pn
        twins = (k*pn) @ k.T
        h = sum(mu[j]*(np.minimum.outer(r[j], r[j])**(1+alpha)*twins).sum()
                for j in range(2))
        assert 0 < h <= b+1e-13 and b <= 1+1e-13
        if first is None:
            first = (h, b)
        r = r @ k
    return first


def reveal_test():
    """Direct two-sided posterior with relative signs fixed."""
    m, n, a = 8, 8, exp(-1)
    f = np.array([1, -1, -1, 1, -1, 1, -1, 1])
    signs = np.array(list(product((-1, 1), repeat=2*m)))
    left, right = signs[:, :m], signs[:, m:]
    law = []
    for pivot in (-1, 1):
        y = pivot*f
        law.append((((1+a*y*left)*(1+a*y*right)
                     *(1+a**(n-2)*left*right)/(4*(1+a**n))).prod(axis=1)))
    np.testing.assert_allclose(np.sum(law, axis=1), 1, atol=1e-14)
    prob = (law[1]+law[0])/2
    pred = (law[1]-law[0])/(2*prob)
    loss = 1-prob @ pred**2
    majority = np.where(right @ f > 0, 1, -1)
    majority_loss = ((law[0] @ (majority+1)**2)+(law[1] @ (majority-1)**2))/2
    assert 0 < loss <= majority_loss <= 4*exp(-m*a*a/2)
    return loss


def rare_test():
    n, p, alpha = 8, 1e-13, 0.5
    pi, kernels, mu, r = circle(n, p)
    w = mu[1]
    prior = np.kron(mu, mu)
    t = (3*w)**-2
    worst = float("inf")
    for i in range(n+1):
        k, pn, po = kernels[i%2], pi[1-i%2], pi[i%2]
        assert r[1, -1] > 1/(2*w)
        event = (np.kron(r, r) > t).astype(float)
        pt = prior @ event @ np.kron(po, po)
        ct = prior @ (event @ np.kron(k, k))**2 @ np.kron(pn, pn)
        assert 0 < pt <= (18*w*w)**2 and ct >= (w*w/8)**2
        worst = min(worst, log(ct)-(1+alpha)*log(pt))
        r = r @ k
    assert worst > 0
    return worst


if __name__ == "__main__":
    print("fair initial minimum and geometric costs", law_tests())
    print("last-sign projection loss", reveal_test())
    print("rare minimum necessary log defect", rare_test())
