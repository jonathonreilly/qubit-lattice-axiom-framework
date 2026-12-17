"""VT44. Deterministic checks of local geometry and signs. No Wilson sampling."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
from math import cos, log, pi, sin, sqrt


def flow(S):
    # The x edge is counted positively on the bottom of a face.
    # Signs are fixed below by testing the primal curl independently.
    f, mu = defaultdict(Q), defaultdict(Q)
    for k in range(S//2, S+1):
        pk = Q(1, S//2+1)
        for i in range(k):
            mu[i, k-i] += pk/k
        for j in range(k):
            cuts = sorted({Q(a, b) for b in (j, j+1) if b
                           for a in range(b+1)})
            for lo, hi in zip(cuts, cuts[1:]):
                u = (hi+lo)/2
                x = int(j*u)
                y = j-x
                if int((j+1)*u) > x:
                    f[x+1, y, 1] += pk*(hi-lo)
                else:
                    f[x, y+1, 0] -= pk*(hi-lo)
    assert sum(mu.values()) == 1
    assert sum(v*v for v in mu.values()) <= Q(4,S*S)
    count = 0
    for x, y in product(range(-1,S+2), repeat=2):
        curl = f[x,y,0]+f[x+1,y,1]-f[x,y+1,0]-f[x,y,1]
        assert curl == int(x == y == 0)-mu[x,y]
        count += bool(curl)
    cost = sum(v*v for v in f.values())
    assert 1 <= cost <= 2+log(S)
    assert count == 1+sum(range(S//2,S+1))
    print("dual length, curl support, square price / pi^2", S, count,
          round(float(cost), 8))


def mul(p,q):
    a,b,c,d = p
    w,x,y,z = q
    return (a*w-b*x-c*y-d*z, a*x+b*w+c*z-d*y,
            a*y+c*w+d*x-b*z, a*z+d*w+b*y-c*x)


def adj(p,q):
    return mul(mul(p,q), (p[0],-p[1],-p[2],-p[3]))


def unit(a):
    n = sqrt(sum(x*x for x in a))
    return tuple(x/n for x in a)


def rot(t,a):
    return (cos(t), *(sin(t)*x for x in a[1:]))


def dist(a,b):
    return sqrt(sum((x-y)**2 for x,y in zip(a,b)))


def axes(edges):
    u,v,w = edges
    i = (0.,1.,0.,0.)
    j = (0.,0.,1.,0.)
    # First edge traversed backwards, second forwards.
    a = adj(u, i)
    b = adj((v[0],-v[1],-v[2],-v[3]), a)
    y = unit(tuple(.37*j[k]+.63*b[k] for k in range(4)))
    return i,a,b,y


def move(edges,t,bad=False):
    u,v,w = edges
    i,a,_,y = axes(edges)
    u1 = mul(rot(t,i),u) if bad else mul(u,rot(t,i))
    return u1, mul(rot(-t,a),v), mul(rot(2*t,y),w)


for s in [4,8,16,32]:
    flow(s)

edges = [unit(a) for a in [(1,2,3,4),(3,0,1,-3),(-1,9,-4,2)]]
for theta in [.013, .5, -pi/3]:
    after = move(edges,theta)
    assert max(map(dist,axes(edges),axes(after))) < 3e-14
    assert max(map(dist,edges,move(after,-theta))) < 3e-14
    assert max(map(dist,axes(edges),axes(move(edges,theta,True)))) > .001
print("opposite edge orientation, interpolation and inverse passed")

# Paired estimate vs the planted one-sign error at a moving small scale.
one = (1.,0.,0.,0.)
i, j = (0.,1.,0.,0.), (0.,0.,1.,0.)
for theta in [.01, .001, .0001]:
    z = unit((0.,1.,theta,0.))
    P = rot(theta, j)
    def change(s):
        return P[0]-mul(mul(rot(s*theta,z),rot(-s*theta,i)),P)[0]
    # d phi = 0, axis mismatch ~ theta, |1-P| ~ theta.
    budget = (theta*dist(z,i))**2+(2*theta*dist(one,P))**2
    assert abs(change(1)+change(-1)) <= 8*budget+1e-15
    assert abs(change(1)) > 10*budget
print("single-sign perturbation rejected, paired action estimate passed")
