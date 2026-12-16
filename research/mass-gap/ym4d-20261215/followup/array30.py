"""Finite checks for array30.md. No Monte Carlo or theorem certification."""
from fractions import Fraction as F
from itertools import product
from math import exp, sqrt, asinh, pi, sin, log
from collections import defaultdict

for j in range(1, 100):
    eps = F(j, 200)
    eta = eps/8
    k = int(4/eta)+1
    assert k*eta/2 > 2
    assert 5*eta-2*eps < 0 and 6*eta-4*eps < 0
    assert F(1, 2)-eps+eta < F(1, 2)
print("99 slack budgets passed")

# Time Fourier recurrence and a finite spatial quadrature for orientation 23.
def kernel(t, d):
    return exp(-abs(d)*2*asinh(sqrt(t)/2))/sqrt(t*(t+4))


for t in (0.001, 0.1, 1, 8, 12):
    for j in range(-6, 7):
        assert abs((t+2)*kernel(t,j)-kernel(t,j+1)-kernel(t,j-1)
                   -int(j == 0)) < 1e-11
for n in (8, 16, 32):
    modes = [4*sin(pi*(i+.5)/n)**2 for i in range(n)]
    c = sum((a+b)*kernel(a+b+d,5)
            for a,b,d in product(modes,repeat=3))/n**3
    gamma = ((4-4*c*c)**(-1.5) - 1/8)/4
    assert 0 < c < .5 and gamma > 0
    print("spatial quadrature", n, "c %.6g gamma %.6g" % (c,gamma))

# Independent binary symmetric pairs. Test rank-count normalization and
# delete an earlier-label predictor on a non-product, asymmetric law below.
for h in range(1,6):
    chi = sum((F(3,4)**(h-sum(x))*F(1,4)**sum(x))**2
              for x in product((0,1), repeat=h))*2**h
    assert chi == F(5,4)**h
    assert chi > 1
    assert sum(F(1,2**h)**2 for _ in range(2**h))*2**h == 1

joint = {}
for e,g,y in product((0,1), repeat=3):
    joint[e,g,y] = (F(1,3) if e else F(2,3)) * (
        F(4,5) if e == g else F(1,5)) * (
        F(3,4) if g == y else F(1,4))
def marginal(keys, data):
    out = defaultdict(F)
    for x,p in data.items():
        out[tuple(x[i] for i in keys)] += p
    return out


E,G,Y,EG = (marginal(k,joint) for k in [(0,),(1,),(2,),(0,1)])
cap = F(3,2)
keep = {x:p for x,p in joint.items() if EG[x[:2]] <= cap*E[x[:1]]*G[x[1:2]]}
mu = marginal((1,2), keep)
mass = sum(mu.values())
assert F(1,2)<mass<1
removed = sum(p*p/(E[e,]*G[g,])
              for (e,g),p in marginal((0,1),keep).items())
assert removed <= cap
cost = sum(p*p/(G[g,]*Y[y,]) for (g,y),p in mu.items())
div = sum(float(p/mass)*log(float(p/mass/G[g,]/Y[y,]))
          for (g,y),p in mu.items())
assert float(cost) >= float(mass**2)*exp(div)-1e-14
print("retained mass", mass, "predictor HS squared", removed,
      "channel HS squared", cost)
