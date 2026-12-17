"""RR46 exact one-sided disclosure test and controls."""
from fractions import Fraction as Q
from itertools import product, combinations
from math import prod, log, log1p, exp, pi

# Given the shared sign c, the opposite rows are iid.
spin = list(product((-1, 1), repeat=3))
rho = Q(1, 4)
def f(a, p, t=rho):
    return prod((1+t*x*y)/2 for x,y in zip(a,p))
def m(a,s):
    return prod(a[i] for i in s)
law = {(a,b):sum(f(a,c,Q(1,2))*f(b,c,Q(1,2)) for c in [(-1,)*3,(1,)*3])/2
       for a,b in product(spin, repeat=2)}
mass = {(p,t):sum(w*f(a,p)*f(b,t) for (a,b),w in law.items())
        for p,t in product(spin,repeat=2)}
pp = {p:sum(mass[p,t] for t in spin) for p in spin}
chi = sum(8*v*v/pp[p] for (p,t),v in mass.items())
kl = sum(float(v)*log(float(8*v/pp[p])) for (p,t),v in mass.items())
total = Q(0)
for k in range(4):
    for s in combinations(range(3), k):
        lhs = sum(sum(w*f(a,p)*m(b,s) for (a,b),w in law.items())**2
                  / pp[p] for p in spin)
        rhs = sum(w*m(a,s)*m(b,s) for (a,b),w in law.items())
        assert lhs <= rhs
        if k == 1:
            assert lhs > 0  # marginal substitution fails here
        total += rho**(2*k)*lhs
pair = sum(w*prod(1+rho**2*x*y for x,y in zip(a,b))
           for (a,b),w in law.items())
assert chi == total and kl <= log(float(chi)) and 1 < chi < pair
print("conditional KL, squared density, reflection",
      *(f"{float(x):.9f}" for x in (kl,chi,pair)))
assert sum(prod((1+rho**2*x)**2 for x in p) for p in spin)/8 == (1+rho**4)**3 > 1

n,s,k = 60000002, 40000, 1
r = n//(100*s)
for i in range(r):
    pts = [(4*s*i,4*s*j) for j in range(r)]
    pts += [(2*(4*s*i-s)-y,z) for y,z in pts]
    levels = sorted((y+z) % n for y,z in pts)
    gaps = [y-x for x,y in zip(levels, levels[1:]+[levels[0]+n])]
    assert min(gaps) == 2*s and all(x % 2 == 0 for x in levels)
    assert len({z for _,z in pts}) == r < 2*r
    assert (k+k)//2 == k and (-k+k)//2 == 0
print("diagonal levels, axial levels", len(levels),r)

for p in (10,16,24):
    L = 2**p
    A = 1 + L**3*log1p(exp(-1.5*log(L)))
    D = 1 + L**3*log1p(exp(-1.5*L/2))
    assert L < A < L**2 and D < 1.00001
    j = int(L/(12*log(L)))
    assert 2*pi*(3**.5)*j*log(L)/L < 1
    lower = -((2*j+1)**3-1)*log1p(-exp(-1))
    c = lambda s: (1-L**-8)*exp(-s)+L**-8*exp(-s/L**2)
    w = 16*log(L)
    assert c(1) < .38 and c(w+1)/c(w) > .99
    print("L, short/L, massless floor/L^2, late ratio", L,
          *(f"{x:.9g}" for x in (A/L,lower/L**2,c(w+1)/c(w))))
assert lower > L**2
