"""IR121, rational controls and moment diagnostics in binary64."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product

# Use reversible kernels relative to stationary probability measure rho.
bad = 0
for a, e in product((F(1,4), F(1,2), F(9,10)), (F(1,2), F(1,101))):
    rho = (1-e, e)
    def k(t,x,y):
        return 1-a**t + (x == y)*a**t/rho[y]
    def heat(t):
        return 1+a**t

    mu, pi, joint = defaultdict(F), defaultdict(F), {}
    for y,u,v in product(range(2),repeat=3):
        p = rho[y]*rho[u]*rho[v]*k(1,u,y)*k(1,y,v)*k(6,u,v)/heat(8)
        mu[y] += p
        pi[u,v] += p
        joint[y,u,v] = p
    assert sum(joint.values()) == 1
    envelope = heat(2)**2*heat(12)/heat(8)**2
    square = F(0)
    mixed = original = 0.
    for (y,u,v),p in joint.items():
        w = rho[y]*k(2,y,y)/heat(2)
        z = rho[u]*rho[v]*k(6,u,v)**2/heat(12)
        square += p*p/(w*z)
        assert p*p/(w*z*envelope) == w*rho[u]*rho[v]*(k(1,y,u)*k(1,y,v)/k(2,y,y))**2
        mixed += float(p)*float(p/(w*pi[u,v]))**.5
        original += float(p)*float(p/(mu[y]*pi[u,v]))**(1/3)
    assert square == envelope
    assert original**3 <= float(square)+1.e-12
    assert mixed**2 <= float(square)+1.e-12
    if original**3 > float(heat(4)**2*heat(12)/heat(8)**2)+1.e-12:
        bad += 1
assert bad > 0
print("IR121: 6 exact reference cancellations, true and mixed moments pass, wrong shorter heat fails",bad)
