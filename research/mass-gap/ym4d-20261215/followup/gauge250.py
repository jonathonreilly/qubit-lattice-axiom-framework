"""GH250. Finite identities, normalization hazards and window controls."""
from fractions import Fraction as F
from itertools import product
from math import exp, log, pi, sqrt


def multiply(x, y):
    # Q8 in SU(2), indexed by 1,i,j,k and their negatives.
    sign = 1 if x*y > 0 else -1
    table = ((1,2,3,4),(2,-1,4,-3),(3,-4,-1,2),(4,3,-2,-1))
    return sign*table[abs(x)-1][abs(y)-1]


def inv(x):
    return x if abs(x) == 1 else -x


group = (-4,-3,-2,-1,1,2,3,4)
weights = [{g: 1+((g+i)**2+3*i*g) % (5+i) for g in group} for i in range(3)]
# Avoid commutative cancellation by using three directional atoms.
for i in range(3):
    weights[i][i+2] += 13
a, b, c = weights
rows = sum(a[multiply(inv(x),y)]*b[multiply(inv(y),z)]*c[multiply(inv(z),x)]
           for x,y,z in product(group, repeat=3))
correct = sum(a[x]*b[y]*c[inv(multiply(x,y))] for x,y in product(group,repeat=2))
wrong = sum(a[x]*b[y]*c[inv(multiply(y,x))] for x,y in product(group,repeat=2))
assert rows == len(group)*correct and correct != wrong
quotient = F(rows, sum(a.values())*sum(b.values())*sum(c.values()))
assert quotient == F(len(group)*correct, sum(a.values())*sum(b.values())*sum(c.values()))
assert quotient != 1
# Formal coefficients of the Fourier multiplicity sum.
for j in range(12):
    choose2 = lambda n: n*(n-1)//2
    assert choose2(j+2)+choose2(j+1) == (j+1)**2
    if j:
        assert (j+1)**2 > j+1

# Endpoint entries of the influence resolvent. Central support is two sites.
for R in range(1,9):
    theta = F(1,5)
    v = [F(0)]*R + [F(1)]*2 + [F(0)]*R
    boundary = F(0)
    for k in range(36):
        if k < R:
            assert v[0] == v[-1] == 0
        if k == R:
            assert v[0] == v[-1] == (theta/2)**R
        boundary += v[0]+v[-1]
        v = [theta*(x+y)/2 for x,y in zip([0]+v[:-1], v[1:]+[0])]
    assert 0 < boundary <= 2*theta**R/(1-theta)

# The linearized action inequality before taking expectations in GH250 (5).
axis = ((1,0),(-1,0),(0,1),(0,-1))
sq = lambda x: sum(t*t for t in x)
diff = lambda a,b: tuple(x-y for x,y in zip(a,b))
dot = lambda a,b: sum(x*y for x,y in zip(a,b))
energy = lambda u: sum(1-dot(x,y) for x,y in zip(u,u[1:]+u[:1]))
for u in product(axis, repeat=4):
    h = [tuple(x+y-2*z for x,y,z in zip(u[j-1],u[(j+1)%4],u[j])) for j in range(4)]
    assert sum(map(sq,h)) <= 8*energy(u)
    for x in (u, u[::-1], (axis[1],)*4):
        err = [diff(xi,ui) for xi,ui in zip(x,u)]
        assert 2*(energy(x)-energy(u)+sum(map(dot, h, err))) == sum(
            sq(diff(a,b)) for a,b in zip(err,err[1:]+err[:1]))

# Binary controls. A rare sector is not removed by a large temporal buffer.
for g in (0., 0.002, 1.):
    n, m = 11, 17
    r = exp(-g/m)
    z = 0.
    for spin in product((1,-1), repeat=n):
        w = 1.
        for a,b in zip(spin,spin[1:]+spin[:1]):
            w *= (1+r*a*b)/2
        z += w
    assert abs(z-(1+r**n)) < 1e-11
    if g == 0:
        assert z == 2.
print("GH250 finite gauge, influence, action and hidden-label controls passed")

# GH250 (7)-(8). Two joined positive binary rings and interpolation slopes.
for p in (F(1, 20), F(1, 4), F(1, 2)):
    J = 3
    row0 = row1 = F(0)
    mid, delta0, delta1 = 0., 0., 0.
    for c in product((0,1), repeat=2*J):
        def weight(order):
            w = F(1)
            for a,b in enumerate(order):
                w *= (1-p if c[a] == c[b] else p)
            return w
        a = weight((1,2,0,4,5,3))
        b = weight((1,2,3,4,5,0))
        row0 += a
        row1 += b
        change = log(b/a)
        delta0 += float(a)*change
        delta1 += float(b)*change
    r = 1-2*p
    assert row0 == (1+r**J)**2 and row1 == 1+r**(2*J)
    assert 1+r**J <= row0/row1 <= (1+r**J)**2
    assert delta0/float(row0) <= log(row1/row0)+1e-12 <= delta1/float(row1)+2e-12
print("GH250 joined-pair and signed integral controls passed")
