"""Finite controls for HV144. No RG, Wilson calibration, or asymptotic inference."""
from fractions import Fraction as F
from itertools import product
from math import exp, log

# Independent biased neutral bit and uniform charged bit. The transition
# refreshes each bit separately, with probability 1-a and 1-b respectively.
a, b, p = F(7, 8), F(5, 6), F(1, 23)
states = list(product(range(2), repeat=2))
pi = lambda x: (p if x[0] else 1-p)/2
for ell in (1, 2, 7, 65):
    def transition(x, y):
        return ((a**ell)*(x[0] == y[0]) + (1-a**ell)*2*pi(y))*(
            b**ell*(x[1] == y[1]) + (1-b**ell)/2)
    q, pstar, raw, overlap = [], [], [], []
    for x, y in product(states, repeat=2):
        q.append(pi(x)*pi(y))
        raw.append(pi(x)*transition(x, y))
        pstar.append(pi(x)*(transition(x, y)+transition(x, (y[0], 1-y[1])))/2)
        overlap.append((x[0]-p)*(y[0]-p))
    assert sum(raw) == sum(pstar) == sum(q) == 1
    chi = lambda P: sum(x*x/y for x, y in zip(P, q))
    assert chi(pstar) == 1+a**(2*ell)
    assert chi(raw) == chi(pstar)*(1+b**(2*ell)) > chi(pstar)
    if ell < 10:
        kl = sum(float(x)*log(x/y) for x, y in zip(pstar, q))
        h = 0.1
        lower = h*sum(x*y for x, y in zip(pstar, overlap))-log(
            sum(float(x)*exp(h*y) for x, y in zip(q, overlap)))
        assert 0 < lower < kl < log(chi(pstar))
        # Wrong use of the same background can change both mean and cost.
        assert sum(x*y for x, y in zip(q, overlap)) == 0
        assert sum(pi(x)*(x[0]-p)**2 for x in states) > 0

# A negative eigenvalue can occur for self-adjoint marked slabs.
for n in (2, 4, 8, 14):
    assert F(-3, 2)**n <= 1 + (-4)**n
assert F(-3, 2)**3 > 1 + (-4)**3
for r, s, B in ((9, 101, 4), (27, 1301, 10), (15, 1024, 6)):
    P = 2*B*s
    J, N = r*P//s, P//B
    assert F(P**4, J**3*N) == B*F(s, r)**3
    for start in range(0, r*s, s):
        first = start+(-start) % r + 3*r
        last = first+(s//r-2*2-6-1)*r
        assert first % r == 0 and start+2*r < first <= last < start+s-2*r
z = 44**(-1/32)
assert .50174 < (1+z*z)/(1+z)**2 < .50175
print("HV144 finite controls passed")
