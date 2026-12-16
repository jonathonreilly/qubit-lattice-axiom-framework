#!/usr/bin/env python3
"""Exact arithmetic diagnostics of norm17; not Wilson simulation."""
from fractions import Fraction as Q
from itertools import product
from collections import Counter

def path(v):
    out=[]
    for i in range(max(v).bit_length()-1,-1,-1):
        for j in range(4):
            if (v[j]>>i)&1:
                out.extend([j]*(1<<i))
    return out

def sort_faces(words):
    words=list(words)
    counts=Counter()
    while 1:
        for k in range(len(words)-1):
            a,b=words[k:k+2]
            if a>b:
                site=tuple(words[:k].count(j) for j in range(4))
                counts[(site,b,a)]+=1
                words[k:k+2]=b,a
                break
        else:
            return counts

def common_side(x,j):
    y=list(x);y[j]+=1
    a=2
    while any(u//a!=v//a for u,v in zip(x,y)):
        a*=2
    return a

for b in (2,4,8):
    seam=Counter()
    for x in product(range(b),repeat=4):
        for j in range(4):
            if x[j]+1>=b: continue
            y=tuple(v+(k==j) for k,v in enumerate(x))
            a=common_side(x,j)
            seam[a]+=3
            if b<=4:
                p,q=path(x)+[j],path(y)
                corner=tuple((v//a)*a for v in x)
                prefix=path(corner)
                assert p[:len(prefix)]==q[:len(prefix)]==prefix
                c,f=sort_faces(p[len(prefix):]),sort_faces(q[len(prefix):])
                assert max(c.values(),default=0)<=1
                assert max(f.values(),default=0)<=1
                assert len(c)+len(f)<=32*a*a
                assert all(max(site)<a and site[i]<a-1 and site[j]<a-1
                           for site,i,j in list(c)+list(f))
    for a,n in seam.items():
        assert n<=24*b**4//a
    for r in (2,4,8):
        assert sum(n*a**r for a,n in seam.items()) <= 48*b**(r+3)
    print('dyadic b=',b,'seam counts=',dict(seam))

# Exact Gaussian inner products for degree one and two Hermite families.
def moment(n):
    if n%2:return 0
    out=1
    for x in range(1,n,2):out*=x
    return out

def inner(p,q):
    ans=0
    for v,a in p.items():
        for w,b in q.items():
            z=1
            for k,l in zip(v,w):z*=moment(k+l)
            ans+=a*b*z
    return ans
d=5
zero=(0,)*d
def mono(*i):return tuple(i.count(k) for k in range(d))
p=[({mono(i):1},1) for i in range(d)]
p += [({mono(i,i):1,zero:-1},2) for i in range(d)]
p += [({mono(i,j):1},1) for i in range(d) for j in range(i+1,d)]
for i,(f,n) in enumerate(p):
    for j,(g,m) in enumerate(p):
        assert inner(f,g)==(n if i==j else 0)
for alpha in (Q(1,100),Q(1,12),Q(1,11)-Q(1,1000000)):
    eta=(1-3*alpha)/4
    exps=(5*alpha-2,2*alpha-eta,Q(7,2)*alpha+eta-Q(1,2),
          7*alpha+2*eta-1,Q(11,2)*alpha+eta-1)
    assert max(exps)<0
    print('alpha=',alpha,'eta=',eta,'exponents=',exps)
alpha=Q(1,11);eta=(1-3*alpha)/4
assert 2*alpha-eta==Q(7,2)*alpha+eta-Q(1,2)==7*alpha+2*eta-1==0
print("Hermite exact inner products and strict-slack exponents passed.")
