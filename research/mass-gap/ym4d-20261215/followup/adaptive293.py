"""AE293 finite checks. Python 3 and NumPy. No Wilson simulation."""
from fractions import Fraction as Q
from itertools import product
from math import ceil, exp, expm1, log, pi, sqrt
import numpy as np


# The two exterior bits are revealed in order until a uniform
# lies in the part already covered by the lower probabilities.
envs = list(product((-1, 1), repeat=2))
law = {e: Q(i, 10) for e, i in zip(envs, (1, 2, 3, 4))}
p = {e: Q(1, 2) + Q(3, 10)*e[0] + Q(1, 20)*e[1] for e in envs}
d = {}
for e in envs:
    previous = (Q(0), Q(0))
    mixed = Q(0)
    for h in range(3):
        visible = [i for i in envs if i[:h] == e[:h]]
        current = min(1-p[i] for i in visible), min(p[i] for i in visible)
        diff = tuple(x-y for x, y in zip(current, previous))
        assert min(diff) >= 0
        mass = sum(diff)
        d[e, h] = sum(current)
        if mass:
            mixed += mass*(diff[1]/mass)
        previous = current
    assert mixed == p[e] and d[e, 2] == 1

mean = sum(law[e]*p[e] for e in envs)
whole = sum(law[e]*p[e]*(1-p[e]) for e in envs)
# In this example the three stopping thresholds are constant across
# environments. The union of transcripts reveals the longest prefix.
assert all(len({d[e, h] for e in envs}) == 1 for h in range(3))
for a in (1, 2, 8, 32):
    loss = Q(0)
    prev = Q(0)
    for h in range(3):
        cum = d[envs[0], h]**a
        for pre in product((-1, 1), repeat=h):
            cell = [i for i in envs if i[:h] == pre]
            weight = sum(law[i] for i in cell)
            mu = sum(law[i]*p[i] for i in cell)/weight
            loss += (cum-prev)*weight*mu*(1-mu)
        prev = cum
    assert whole <= loss <= (1+Q(1, a))*whole
    if a == 1:
        reused = loss
assert reused > (1+Q(1, 32))*whole  # reuse would invalidate (1)


# General noncommuting contractions, including a common fixed vector.
rng = np.random.default_rng(844716)
n = 9
ident = np.eye(n)
for a in (1, 3, 29):
    G = ident.copy()
    K = ident.copy()
    for step in range(321):
        basis = np.eye(n)
        basis[1:, 1:] = np.linalg.qr(rng.normal(size=(n-1, n-1)))[0]
        d = np.r_[0., 10**rng.uniform(-7, -.5, n-1)]
        C = ident-(basis*d)@basis.T
        alt = rng.normal(size=(n, n))
        A = (basis*np.sqrt(d))@alt
        change = (A@A.T)/(a*np.linalg.norm(alt, 2)**2)
        G = C@G
        K = (C-change)@K
        if step in (0, 2, 30, 320):
            for trial in range(8):
                v = rng.normal(size=n)
                L = v@(v-G@v)
                Lhat = v@(v-K@v)
                assert abs(L-Lhat) <= 2*sqrt(L*Lhat)/a + 1e-12
        assert np.allclose(G[:, 0], ident[:, 0]) and np.allclose(K[:, 0], ident[:, 0])
assert np.linalg.norm(G-G.T) > 1e-8

for m in (10**3, 10**5, 10**7):
    beta = 11*log(m)/(3*pi*pi)
    ell = ceil(log(2+beta))
    M = m
    k = ceil((M/ell)**2)
    def deficit(rho, dr):
        y = [ell**2*dr**2, ell**2*(1+rho)**2]
        return min(2*min(1, x)/(1+x) for x in y)
    g = deficit(exp(-1/m), -expm1(-1/m))
    lower = -expm1(-k*g/2)
    def upper(E):
        return (2*sqrt(M*(-expm1(-E/m))) +
                sqrt(2*k*(-expm1(-2*E/m))*ell**2/M))**2
    assert lower > .55 and upper(1/m) < 20/m
    assert upper(2*pi/m) < 120/m
    print(m, "gapped lower", lower, "slow upper", upper(1/m))
print("AE293: lower envelopes, re-used seed failure, products and both rates passed")
