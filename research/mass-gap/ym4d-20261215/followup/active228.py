"""AC228 and WS228 diagnostics, Python 3, standard library only.
Exact nonneighbor identity on a positive spin ring and conditional
opposite-weight examples. These do not test the Wilson spectrum.
"""
from fractions import Fraction as Q
from itertools import product

states = list(product((-1,1),repeat=5))
def rho(x):
    z = 1
    for a,b in zip(x, x[1:]+x[:1]):
        z *= 7+5*a*b
    return z
def flip(x,i):
    return x[:i]+(-x[i],)+x[i+1:]
def h(i,f):
    return {x:Q(rho(flip(x,i)),rho(x)+rho(flip(x,i)))*(f[x]-f[flip(x,i)]) for x in states}
def dot(f,g):
    return sum(rho(x)*f[x]*g[x] for x in states)
def mul(f,g):
    return {x:f[x]*g[x] for x in states}
def add(*args):
    return {x:sum(f[x] for f in args) for x in states}
f={x:Q(x[0]*x[2]-3*x[1]+x[3]*x[4]+x[2]) for x in states}
gs=[h(i,f) for i in range(5)]
ws=[{x:Q(5+x[i]+2*x[(i+1)%5]+x[i-1]*x[i]) for x in states} for i in range(5)]
vs=[h(i,mul(ws[i],gs[i])) for i in range(5)]
bad=0
mixed=0
for i,j in product(range(5), repeat=2):
    if (i-j)%5 not in (2,3):
        continue
    u=h(j,gs[i])
    cost=dot(mul(ws[i],u),u)
    assert dot(vs[i],gs[j])==cost
    assert dot(vs[i],vs[j])==dot(h(j,vs[i]),h(i,vs[j]))
    bad += dot(mul(ws[i],gs[i]),gs[j])!=cost
    mixed+=cost
assert mixed>0 and bad>0
print("mixed total",mixed,"unprojected failures",bad)
# Exact cost on a common conditional state vs different conditioning.
for a,b in ((Q(16),Q(1)),(Q(2),Q(1,7))):
    prod=(a+b)*(1/a+1/b)/4
    assert prod-1==(a-b)**2/(4*a*b)
    assert prod**8 > 1
    assert a*(1/b)!=1  # two deterministic but different conditions
# Check the dyadic exponents used in WS228, including a failing choice.
def exps(p):
    return 5*p-Q(1,16),Q(25,2)-5*(3-p)
assert max(exps(Q(1,160)))<0 and max(exps(Q(1,40)))>0
for m in (1000,10000):
    from math import cos,pi
    def first(mu):
        return 1-8*cos(pi/(600*m+1))/(8+mu*mu)
    assert first(m**-2)<m**-2<first(4/m)
print("conditional costs, shell exponents, Gaussian thresholds OK")
