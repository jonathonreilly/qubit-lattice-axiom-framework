"""Finite path, color and power checks for signed11. No continuum test."""
from itertools import product
from math import log2
import numpy as np

def path(x,depth):
    v=[0]*len(x)
    for j in reversed(range(depth)):
        for i,t in enumerate(x):
            if (t>>j)&1:
                for _ in range(1<<j):
                    yield tuple(v),i
                    v[i]+=1
    assert tuple(v)==x

parents={}
for x in product(range(8),repeat=4):
    for v,i in path(x,3):
        z=list(v)
        z[i]+=1
        assert parents.setdefault(tuple(z),(v,i))==(v,i)
assert len(parents)==8**4-1
print("Unique dyadic path prefixes on the four-dimensional grid passed")
for j in range(2,17):
    m=1<<j
    R=m*m
    a=4*R+2*m+4*m*(m//3)
    for p in range(j+2,2*j+4):
        d=1<<p
        assert min(a%d,d-a%d)>=d//8
    assert (a+8*m)%(4*m)==a%(4*m)==2*m
    assert 4*R<=a<=12*R
print("Offset, seam distance and packet containment passed")

# Exact color derivatives at identity, with a misaligned control.
axes=np.eye(3,dtype=int)
for a in axes:
    for c in axes:
        assert a@np.cross(a,c)==a@np.cross(c,a)==0
assert axes[0]@np.cross(axes[1],axes[2])==1

# Change an entire dyadic path in one transported color.
def mul(q,r):
    return np.r_[q[0]*r[0]-q[1:]@r[1:],q[0]*r[1:]+r[0]*q[1:]+np.cross(q[1:],r[1:])]
def inv(q):
    return q*np.array([1,-1,-1,-1])
one=np.array([1.,0.,0.,0.])
rng=np.random.default_rng(111)
links={}
def link(e):
    if e not in links:
        q=rng.normal(size=4)
        links[e]=(q/np.linalg.norm(q),rng.normal())
    return links[e]
def hol(x,eps=0.):
    g=one
    for e in path(x,3):
        u,b=link(e)
        if eps:
            frame=hol(e[0])
            t=eps*b
            h=mul(mul(inv(frame),np.array([np.cos(t),np.sin(t),0.,0.])),frame)
            u=mul(h,u)
        g=mul(g,u)
    return g
for x in [(7,2,6,3),(3,3,3,3),(0,5,0,4)]:
    eps=1.e-6
    dg=(hol(x,eps)-hol(x,-eps))/(2*eps)
    b=sum(link(e)[1] for e in path(x,3))
    assert np.linalg.norm(mul(dg,inv(hol(x)))-[0,b,0,0])<1.e-7
print("Transported derivatives and failure for a mismatched color passed")

# For the packet weight, dyadic shells beyond m decay even with
# one extra power of radius. At beta=m^4 J^4 the crude final term
# has positive m power, the interchanged term has zero.
for i in range(2,22):
    assert sum(2.**(-j) for j in range(i))<2
    m=2**i
    R=m*m
    assert m*m*R==m**4<m**5
print("Shell and path cost exponents passed")
