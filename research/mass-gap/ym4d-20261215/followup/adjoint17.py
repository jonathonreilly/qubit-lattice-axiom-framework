"""Finite cut, rank and information diagnostics, not a proof of Wilson estimates."""
from itertools import product, combinations
from math import log, exp, comb, sqrt
from fractions import Fraction as Q

def rank(rows):
    basis={}
    for r in rows:
        while r:
            i=r.bit_length()-1
            if i not in basis:
                basis[i]=r
                break
            r^=basis[i]
    return len(basis)

for n,L,j in [(3,4,1),(3,6,2),(4,6,1),(4,8,3)]:
    sites=list(product(range(L),range(n),range(n),range(n)))
    ids={x:i for i,x in enumerate(sites)}
    shape=(L,n,n,n)
    def e(x,a): return 1<<(4*ids[x]+a)
    def sh(x,a): return tuple((v+(k==a))%shape[k] for k,v in enumerate(x))
    S,B,F0,F1=[],[],[],[]
    for x in sites:
        for a,b in combinations(range(4),2):
            r=e(x,a)^e(x,b)^e(sh(x,a),b)^e(sh(x,b),a)
            (S if (x[0]<2*j if a==0 else 0<x[0]<2*j) else B).append(r)
            if a!=0 and x[0]==0:F0.append(r)
            if a!=0 and x[0]==2*j:F1.append(r)
    N=n**3
    assert rank(F0)==rank(F1)==2*N-2
    assert rank(F0+F1)==4*N-4
    assert rank(S+F0+F1)==rank(S)
    assert rank(B+F0+F1)==rank(B)
    assert rank(S)+rank(B)-rank(S+B)-(4*N-4)==3
print("Cut quotient residual three bits, endpoint projection onto both parity spaces passed")

def h(p):return -p*log(p)-(1-p)*log(1-p) if 0<p<1 else 0.
for n in [6,21,100,600]:
    for a in [0.01,0.1,0.25,0.5]:
        r=sum(comb(n,j) for j in range(int(n*a)+1))
        assert log(r)<=n*h(a)+1e-10
for j in range(101):
    d=j/100
    assert 2*(1-sqrt(1-d))<=2*d+1e-12
print("Hamming count and normalized deletion budgets passed")

def entropy(law,inds):
    probs={}
    for x,p in law.items():
        key=tuple(x[j] for j in inds)
        probs[key]=probs.get(key,Q(0))+p
    return -sum(float(p)*log(float(p)) for p in probs.values() if p)
def mi(law,a,b,c=()):
    return entropy(law,a+c)+entropy(law,b+c)-entropy(law,a+b+c)-entropy(law,c)
# B,C signs. Two noisy readings of B xor C, independent once B,C are fixed.
for p in [Q(0),Q(1,100),Q(1,4),Q(1,2)]:
    law={}
    for b,c,x,y in product(range(2),repeat=4):
        pr=Q(1,2)*(p if c else 1-p)
        for z in (x,y):pr*=Q(9,10) if z==(b^c) else Q(1,10)
        law[b,c,x,y]=pr
    assert sum(law.values())==1
    ix=mi(law,(2,),(0,))
    ixy=mi(law,(2,),(3,))
    hc=entropy(law,(0,1))-entropy(law,(0,))
    assert ix+hc>=ixy-1e-12
    assert abs(mi(law,(2,),(3,),(0,1)))<1e-12
    coll=sum(sum(pr for k,pr in law.items() if k[0]==b and k[2]==x)**2/Q(1,4) for b,x in product(range(2),repeat=2))
    assert ix<=log(float(coll))+1e-12
    if p==0:assert ix>0 and hc==0
print("Conditional entropy chain and collision lower bound passed (trivial sign still transmits information)")
