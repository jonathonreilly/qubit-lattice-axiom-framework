"""Deterministic controls for OP320. No Wilson measurements or gap estimate."""
from fractions import Fraction as F
from itertools import product
from math import atanh, cos, cosh, exp, log, sin, sqrt
import numpy as np


def close(x, y):
    assert abs(x-y) < 2e-10, (x, y)


def h(x):
    return -x*log(x)-(1-x)*log(1-x)


def sharp():
    # Enumerate the full pair of paths from the latent sign, using rational masses.
    levels = [F(0), F(1, 7), F(2, 5), F(1, 2), F(4, 5)]
    support = list(product([-1, 1], repeat=len(levels)-1))
    law = {}
    for u in support:
        prob, a = F(1), F(0)
        for s, b in zip(u, levels[1:]):
            prob *= (1+s*a/b)/2
            a = s*b
        law[u] = prob
    assert sum(law.values()) == 1
    joint = {(u, v): sum(law[u]*law[v]*(1+y*u[-1]*levels[-1])*
                          (1+y*v[-1]*levels[-1])/2 for y in [-1, 1])
             for u, v in product(support, repeat=2)}
    assert sum(joint.values()) == 1
    def mass(a, b):
        return sum(p for (u, v), p in joint.items()
                   if u[:len(a)] == a and v[:len(b)] == b)
    increments = []
    for j in range(1, len(levels)):
        for a in product([-1, 1], repeat=j-1):
            double, single = mass(a, a), mass(a, ())
            D = double/single**2
            I = J = F(0)
            for s in [-1, 1]:
                z = a+(s,)
                m, hm, q = mass(z, ())/single, mass(z, a)/double, mass(z, z)/double
                I += (q-hm**2)/hm
                J += (m-hm)**2/hm
                assert D*q/m**2 == 1+levels[j]**2
            assert J == I*(D-1)
            assert (1+I)*D == (1+J)*(1+levels[j]**2)
            if all(s == 1 for s in a):
                increments.append(atanh(I))
    close(sum(increments), atanh(levels[-1]**2))
    assert sum(increments) > log(1+float(levels[-1])**2)
    print("Binary path product and all prefixes verified exactly")


def inspect(kernel):
    # Counting measure, static transfer chosen through a fourth power.
    w = kernel / np.linalg.norm(kernel)
    joint = w**2
    mu = joint.sum(1)
    p = np.linalg.eigvalsh(w)**2
    entropy = -sum(x*log(x) for x in p if x > 0)
    purity = sum(p*p)
    pin = sum(mu*np.log(np.diag(joint)/mu**2))
    assert entropy <= pin+1e-12
    if purity >= .5:
        assert h((1+sqrt(2*purity-1))/2) <= entropy+1e-12
    else:
        assert log(2) <= entropy+1e-12
    n = int(log(len(mu), 2))
    total = trial = 0.
    for j in range(n):
        width = 2**(n-j)
        for i in range(0, len(mu), width):
            s = slice(i, i+width)
            cells = [slice(i, i+width//2), slice(i+width//2, i+width)]
            m = np.array([mu[z].sum()/mu[s].sum() for z in cells])
            hm = np.array([joint[z,s].sum()/joint[s,s].sum() for z in cells])
            q = np.array([joint[z,z].sum()/joint[s,s].sum() for z in cells])
            D = joint[s,s].sum()/mu[s].sum()**2
            I, J = np.sum(q/hm)-1, np.sum((m-hm)**2/hm)
            assert J <= (D-1)*min(I, 1)+1e-11
            L = np.sum(m*np.log(q/m**2))
            total += mu[s].sum()*L
            for g0, phi in [(m, np.log(q/m**2)), (hm, np.array([.15, -.25]))]:
                r = q*np.exp(-phi)/(g0*m)
                f = np.sum(m*phi+q*np.exp(-phi)/g0)-1
                close(f-L, np.sum(m*(np.log(m/g0)+r-1-np.log(r))))
                assert f >= L-1e-11
            trial += mu[s].sum()*f
    close(total, pin)
    assert trial >= pin-1e-11
    return pin, purity


def controls():
    # Deterministic nonbinary kernels with no latent one-sign simplification.
    for k in range(7):
        a = np.array([[.1+sin((i+3)*(j+k+1))**2 for j in range(8)]
                      for i in range(8)]) + (2+k)*np.eye(8)
        inspect(np.linalg.matrix_power(a @ a.T, 4))
    target = h((1+sqrt(.58))/2)
    z = .89
    a = .01
    rot = np.array([[cos(a), -sin(a)], [sin(a), cos(a)]])
    w = rot @ np.diag([sqrt(z), sqrt(1-z)]) @ rot.T
    score, purity = inspect(w)
    assert w.min() > 0 and score < target < 2*log(np.trace(w)) and purity > .79
    parity = np.array([(-1)**sum(u) for u in product([0, 1], repeat=4)])
    for c in [1/3, 1/cosh(4), 1/cosh(.001)]:
        w = np.sqrt(1+c*np.outer(parity, parity))
        score, purity = inspect(w)
        close(score, log(1+c))
        close(purity, 1-c*c/2)
        if c == 1/3:
            assert score < target and exp(-2*score) < .79 < purity
        elif c > .99:
            assert score > target and purity < .79
            # Independent conditioning at the final link erases the sign.
            wrong = np.sum(.5*np.log(np.array([.25, .25])/.5**2))
            assert wrong < target
        else:
            assert score < target and purity > .79
    print("Signed telescoping, trial errors, rotated and parity controls verified")



def validation():
    # Countable replacement of the two conditioned exterior draws in (5).
    # Conditional on a hidden sign, each row's last link uses the same law.
    kernels = np.array([[.06, .94], [.94, .06]])
    weights = np.array([.5, .5])
    m = weights @ kernels
    q = weights @ (kernels**2)
    phi = np.array([.12, -.07])
    g0 = np.array([.45, .55])
    u = kernels**2 @ (np.exp(-phi)/g0)
    joint = np.outer(m, weights)
    score = phi[:, None] + u[None, :] - 1
    theta = (score * joint).sum()
    close(theta, m @ phi + q @ (np.exp(-phi)/g0) - 1)
    k = np.max(abs(phi))
    b = np.max(kernels)*np.max(np.exp(-phi)/g0)
    assert np.max(u) <= b
    assert ((score-theta)**2 * joint).sum() <= 2*k*k+2*b*(1+k+theta)
    target = h((1+sqrt(.58))/2)
    erased = m @ phi + (m**2) @ (np.exp(-phi)/g0) - 1
    assert erased < target < m @ np.log(q/m**2) <= theta
    print("Conditional exterior score and independent-exterior false pass verified")


if __name__ == "__main__":
    sharp()
    controls()
    validation()
