"""Finite identities and adverse controls for ME246. Python 3, standard library."""
from fractions import Fraction as F
from itertools import product
from math import prod, exp, asinh

# Rare, correlated labels and a much less rare latent sign.
n, p = 5, F(1, 8)
rows = list(product((0, 1), repeat=n))
prior = (1 - F(1, 10**8), F(1, 10**8))
prob = (F(1, 12), F(3, 4))
mu = {(z, x): prod(prob[z] if t else 1-prob[z] for t in x)
      for z in range(2) for x in rows}
r = {(z, x): prod(1-p+p/(2*(prob[z] if t else 1-prob[z])) for t in x)
     for z in range(2) for x in rows}
f = {x: F(10**6 if sum(x)==5 else 2*sum(x)-3) for x in rows}
g = [sum(mu[z, x]*f[x] for x in rows) for z in range(2)]
H = sum(prior[z]*mu[z,x]*(f[x]-g[z])**2 for z,x in mu)
pi = {x: sum(prior[z]*mu[z,x] for z in range(2)) for x in rows}
ys = list(product((-1,0,1), repeat=n))
valid = {y: [x for x in rows if all(t in (-1,u) for t,u in zip(y,x))] for y in ys}
law = {k:F(0) for k in mu}
loss = bad = medcost = accepted = rejected = F(0)
for y in ys:
    xs = valid[y]
    masks = p**y.count(-1)*(1-p)**(n-y.count(-1))
    med = sorted(f[x] for x in xs)[(len(xs)-1)//2]
    good = []
    for z in range(2):
        q = sum(mu[z,x] for x in xs)*masks
        for x in xs:
            law[z,x] += q/len(xs)
        good.append(4*sum(r[z,x] <= 2 for x in xs) >= 3*len(xs))
        if not good[z]:
            bad += prior[z]*masks*sum(mu[z,x]*f[x]**2 for x in xs)
    yes = [x for x in xs if 2*sum(prior[z]*mu[z,x] for z in range(2) if good[z]) >= pi[x]]
    weight = sum(pi[x] for x in yes)
    mean = sum(pi[x]*f[x] for x in yes)/weight if weight else 0
    for x in xs:
        w = masks*pi[x]
        if x in yes:
            accepted += w
            medcost += w*(f[x]-med)**2
            loss += w*(f[x]-mean)**2
        else:
            rejected += w*f[x]**2
assert all(law[k] == mu[k]*r[k] for k in mu)
assert 0 < accepted < 1 and rejected <= 2*bad
assert 0 < loss <= medcost <= (16*2+4)*H
assert min(g) < max(g)
print('exact mixed density and provisional flag', float(accepted), float(loss/H))

q = F(1, 8)
mixed = sum(a*(1-q+q/(2*a))**2 for a in (F(1,4),F(3,4)))
shared = 1-q+q*sum(1/(4*a) for a in (F(1,4),F(3,4)))
assert mixed == 1+q*q/3 and shared == 1+q/3 and mixed < shared
for j in range(2, 10):
    assert sum(q**sum(bits)*(1-q)**(j-sum(bits)) for bits in product((0,1),repeat=j)
               if any(bits)) == 1-(1-q)**j > q
for m in (100, 10000):
    gap = [2*m*asinh(1/(2*m**a)) for a in (1,2)]
    assert exp(-2*gap[0]) < .14 and exp(-2*gap[1]) > .97
print('mixed, shared, parity and fixed-time controls', mixed, shared)
