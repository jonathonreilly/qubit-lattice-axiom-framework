"""Exact scalar envelope checks for TC103. Python 3, no third-party packages."""
from fractions import Fraction as Q
from itertools import combinations

b = Q(17,40)
h = Q(6,5)
w = Q(51,1000)
d = 1-w*(Q(1,4)+h*h/16)
v = Q(255,1000)
y = Q(26,100)
s = Q(305,1000)
def U(t):
    return Q(1,4)-t/(96+6*t)
assert 30*b*b*U(25*b*b) < h
assert 150*b**4/96 < w and d > Q(982,1000)
assert s*s > 1/(4*Q(27,10))
d = Q(982,1000)
assert y*y*d*d*Q(27,10) > Q(17,100)
A = (1-w/2)/4+w*s/2
assert (1-w/2)/120*(1-w/4) > A*w/16
assert A/(1-w/4)+s*w*w/(4*d*d) < v
# All four directions, all sixteen parities. Check every plaquette in the two families.
lines = [int(x) for x in '0023312112133200']
for p in range(16):
    assert lines[p] != lines[p^3]
    assert lines[p^(1<<lines[p])] == lines[p]
    for i,j in combinations(range(4),2):
        for r in [p,p^3]:
            assert sum((lines[r] in (i,j),lines[r^(1<<i)] == j,lines[r^(1<<j)] == i)) == 1

def cells(mesh=1000):
    direct, indirect = [], []
    for i in range(5*mesh):
        l, r = Q(i,mesh), Q(i+1,mesh)
        lo = b*b*max(l-1,0)**2
        G = (1+(1+lo/8)**-2)/192
        X = v*U(b*b*(1+l*l))
        direct.append(b*b*r*(X+y*2*b*b*r*G))
        indirect.append(b*b*(X+y*(2*b*b*r/96+2*b**4*r**3/768)))
    tail = indirect[:]
    for i in reversed(range(len(tail)-1)):
        tail[i] = max(tail[i],tail[i+1])
    local = 6*max(x+10*tail[max(i-2*mesh,0)] for i,x in enumerate(direct))
    global_bound = 6*(max(direct)+10*max(indirect))
    assert local < Q(997,1000)
    A5 = 5*b*b*(v*U(26*b*b)+y*10*b*b*(1+(1+2*b*b)**-2)/192)
    J1 = b*b*(v*U(2*b*b)+y*(2*b*b/96+2*b**4/768))
    assert global_bound >= 6*(A5+10*J1) > 1
    print("star bound < 997/1000, separate envelope > 1")
    print("upper bounds rounded up to millionths", *[-((-10**6*z)//1) for z in (local,global_bound)])
cells()
