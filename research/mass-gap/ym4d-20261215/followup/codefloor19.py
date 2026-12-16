from fractions import Fraction as F
from itertools import product

def dot(a,b):return sum(x*y for x,y in zip(a,b))%2
def xor(a,b):return tuple(x^y for x,y in zip(a,b))
def code(n,gens):
    out={(0,)*n}
    for g in gens:out|={xor(b,g) for b in out}
    return out
def probability(p,C):
    ans=F(0)
    for c in C:
        v=F(1)
        for x,a in zip(c,p):v*=a if x else 1-a
        ans+=v
    return ans
cases=[(4,[(1,1,0,0),(0,0,1,1)]),(5,[(1,0,1,1,0),(0,1,1,0,1)]),(6,[(1,1,1,1,1,1)]),(3,[(1,0,0),(0,1,0),(0,0,1)]),(3,[])]
ct=0
for n,gens in cases:
    C=code(n,gens); vectors=list(product((0,1),repeat=n))
    D=[v for v in vectors if all(dot(v,c)==0 for c in C)]
    assert len(D)*len(C)==2**n
    for q in (F(1,7),F(1,3),F(1,20)):
        maxprob=probability([q]*n,C)
        w=q/(1-q)
        assert maxprob==(1-q)**n*sum(w**sum(c) for c in C)
        for x in vectors:
            p=[1-q if a else q for a in x]
            r=probability(p,C)
            f=sum((-1)**dot(v,x)*(1-2*q)**sum(v) for v in D)/len(D)
            assert r==f and r<=maxprob
            ct+=1
        assert probability([F(1,2)]*n,C)<=maxprob
print("Exact Fourier probability and simultaneous Bernoulli box vertices:",ct)
print("Extreme linear code and exact partition normalization: pass")
