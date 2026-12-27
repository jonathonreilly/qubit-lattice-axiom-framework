"""PC227. Exact projection controls and floating calibrations. Python 3."""
from fractions import Fraction as F
from math import cos, pi, sin, sqrt, tan

# Ring with noncommuting conditional resamplings and a two-spin admixture.
L = 9
states = range(1 << L)

def spin(x, i):
    return 2 * ((x >> (i % L)) & 1) - 1

p = [2**sum(spin(x,i) == spin(x,i+1) for i in range(L)) for x in states]
Z = sum(p)

def avg(a):
    return sum(F(z)*u for z,u in zip(a,p))/Z

def prod(a,b):
    return [x*y for x,y in zip(a,b)]

def inner(a,b):
    return avg(prod(a,b))

def sq(a):
    return inner(a,a)

def cond(a,i):
    return [F(p[x]*a[x]+p[y]*a[y], p[x]+p[y])
            for x in states for y in [x ^ (1 << (i % L))]]

def res(a,i):
    return [x-y for x,y in zip(a,cond(a,i))]

def linear(rows,c):
    return [sum(x*y for x,y in zip(v,c)) for v in zip(*rows)]

f = [sum(spin(x,i) for i in range(L)) + F(spin(x,0)*spin(x,4),100)
     for x in states]
g = [res(f,i) for i in range(L)]
assert cond(cond(f,0),1) != cond(cond(f,1),0)
D = sum(map(sq,g))
H2 = sq(linear(g,[1]*L))
assert inner(f,linear(g,[1]*L)) == D
# Window (1,2,1), length 3. Overlaps are 1, 2/3, 1/6, then zero.
weights = [[(1,2,1,0,0,0,0,0,0)[(i-z)%L] for i in range(L)] for z in range(L)]
local = sum(sq(linear(g,c)) for c in weights)/6
far = F(0)
for i in range(L):
    for j in range(L):
        if min((i-j)%L,(j-i)%L) >= 3:
            q = sq(res(g[i],j))
            assert inner(g[i],g[j]) == q
            far += q
assert far > 0 and H2 < local+far <= H2+F(2,3)*D
# Omitting the localization cost fails above.
# Two visits to each of two collar sites. The pin depends on them.
mass, refreshed, drift = F(0), F(0), F(0)
for z,c in enumerate(weights):
    js = [(z-3)%L,(z+5)%L]*2
    b = [int(spin(x,js[0])==1) for x in states]
    tb = b
    for j in reversed(js):
        tb = cond(tb,j)
    assert avg(tb) == avg(b)
    for i,w in enumerate(c):
        if w == 0:
            continue
        v = g[i]
        mass += w*inner(prod(v,v),b)
        refreshed += w*inner(prod(v,v),tb)
        tv = v
        for j in reversed(js):
            assert min((j-i)%L,(i-j)%L) >= 3
            tv = cond(tv,j)
        drift += 2*w*(sq(v)-inner(v,tv))
mult = max(sum(c[i] for z,c in enumerate(weights)
               if j in [(z-3)%L,(z+5)%L]) for i in range(L) for j in range(L))
assert mult == 3 and mass != refreshed
assert (mass+refreshed-drift <= 0 or
        (mass+refreshed-drift)**2 <= 4*mass*refreshed)
assert 0 < drift <= 4*2*mult*far
print("ring: exact localization, far squares, nontrivial pin drift, negative control")

# Four-dimensional geometry and one-dimensional factors of a Gaussian field.
for R in [2,3,7,100,1000]:
    N = 4*R
    v = [sqrt(2/(N+1))*sin(j*pi/(N+1)) for j in range(1,N+1)]
    W = sum(v)**4
    M = 6*R*(6*R+1)**3
    assert abs(sum(a*a for a in v)-1)<1e-12
    assert abs(sum(x*y for x,y in zip(v,v[1:]))-cos(pi/(N+1))) < 1e-12
    assert max(v)/sum(v) <= tan(pi/(2*(N+1))) + 1e-14
    assert 12*tan(pi/(2*(N+1))) < 5/R
    if R >= 100:
        m = R/100
        assert W*W/M/16 > 0.001 + m*m*18*pi*pi/(N+1)**2
    # Scalar Dirichlet first-chaos control on the 6R-site cube.
    u = [sin(j*pi/(6*R+1))**2 for j in range(1,6*R+1)]
    ratio = ((sum(x*y for x,y in zip(v,u[R:5*R])) / sum(v))/(sum(u)/(6*R)))**4
    assert ratio > 1
for m in [10,100,1000]:
    R = 100*m
    def first(mu):
        return (mu**2+16*sin(pi/(2*(6*R+1)))**2)/(8+mu**2)
    assert first(1/m**2) < 1/m**2 < first(4/m)
    assert (4/m)**2/(8+(4/m)**2) > 1/m**2
    assert min(first(1/m**2), first(4/m)) < 1/m**2
print("4D: sine weights, shell mass, threshold, massive, soft and hidden controls")

# A pair has an arbitrarily small update level. Its location matters.
rho = F(127,128)
a = [1,1,-1,-1]
b = [1,-1,1,-1]
p2 = [(1+rho*x*y)/4 for x,y in zip(a,b)]
def pair_res(v,j):
    return [v[x] - (p2[x]*v[x]+p2[y]*v[y])/(p2[x]+p2[y])
            for x in range(4) for y in [x ^ j]]
for v,e in [(list(map(sum,zip(a,b))),1-rho),([x-y for x,y in zip(a,b)],1+rho),
            ([x*y-rho for x,y in zip(a,b)],2)]:
    assert all(s+t == e*z for s,t,z in zip(pair_res(v,1),pair_res(v,2),v))
assert 8*(1-rho) < F(1,10) < 1
# Moving the pair to two central sites in the real Wilson weight geometry.
vmax = sqrt(2/(N+1))*cos(pi/(2*(N+1)))
assert vmax**4*M/W > 1
print("pair: all three excitation energies, boundary multiplicity, central perturbation")
