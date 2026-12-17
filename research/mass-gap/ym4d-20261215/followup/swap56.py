"""Finite conditional line swap test. No assumed continuum law."""
from itertools import product
from math import log, exp, tanh, prod, fsum, isclose
from collections import defaultdict
from fractions import Fraction as F

Q = [(1,0,0,0),(0,1,0,0),(-.6,-.8,0,0)]
V = [(.3,-.5,0,0),(-.5,.3,0,0),(.3,.9,0,0)]
beta = 1.1
paths = list(product(range(3), repeat=3))
dot = lambda u,v: sum(a*b for a,b in zip(u,v))
diff = lambda i,j: tuple(a-b for a,b in zip(Q[i],Q[j]))
def close(x,y):
    assert isclose(x,y,abs_tol=2e-12,rel_tol=2e-12), (x,y)

def raw(left,right):
    d = {}
    for p in paths:
        a = (left,)+p+(right,)
        b = sum(dot(Q[i],Q[j]) for i,j in zip(a,a[1:]))
        d[p] = exp(beta*(b+sum(dot(h,Q[i]) for i,h in zip(p,V))))
    return d

z = lambda d: fsum(d.values())
norm = lambda d: {p:w/z(d) for p,w in d.items()}
def kl(p,q):
    return fsum(x*log(x/q[a]) for a,x in p.items() if x)
def middle(p):
    d = defaultdict(float)
    for a,w in p.items():
        d[a[1]] += w
    return d

P,R = norm(raw(0,1)),norm(raw(2,0))
mu = norm({p:w for p,w in P.items() if p[1]!=0})
swapped, joint = {}, {}
cross = 0
for a,b in product(paths,repeat=2):
    u,v = (a[0],b[1],a[2]),(b[0],a[1],b[2])
    swapped[a,b] = P[u]*R[v]
    joint[a,b] = mu.get(a,0)*R[b]
    h = list(map(diff,a,b))
    cross += beta*joint[a,b]*(dot(h[0],h[1])+dot(h[1],h[2]))
D = kl(joint,swapped)
close(D,kl(mu,P)+cross)
assert D >= kl(middle(mu),middle(R)) and abs(cross)>1e-3
print("Swap KL identity and marginal data processing hold. Crossing cost nonzero.")

def order_test(left,right):
    num, den = [], []
    for ends in (right,right[::-1]):
        A,B = (raw(i,j) for i,j in zip(left,ends))
        den.append(z(A)*z(B))
        signed = 0.
        for a,b in product(paths,repeat=2):
            # Sort each internal pair, leaving both reference orders unchanged.
            gaps = ([diff(*left)]+[diff(*sorted(ij)) for ij in zip(a,b)]+
                    [diff(*right)])
            signed += A[a]*B[b]*prod(tanh(beta*dot(g,h)/2)
                                      for g,h in zip(gaps,gaps[1:]))
        num.append(signed)
    close(sum(num),den[0]-den[1])
    return abs(sum(n/d for n,d in zip(num,den))/2 - sum(num)/sum(den))

errs = [order_test((i,j),(k,l)) for i,j,k,l in product(range(3),repeat=4)]
assert max(errs)>1e-4
print("All 81 endpoint orders satisfy the signed identity. Equal mixing fails.")
for b in (2,77,10**60):
    u = 1+8*b
    steps = (u-1).bit_length()
    for _ in range(steps):
        u = F(u+5,2)
    assert u <= 6
print("Logarithmic boundary price recurrence holds at three scales.")
