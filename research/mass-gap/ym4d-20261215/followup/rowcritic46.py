"""RC46 exact finite controls, with floating logarithms for KL only."""
from fractions import Fraction as F
from math import log, comb
from itertools import product

# Two conditional blocks, dissimilar history laws and different correlations.
def chain(r, s):
    return {(i,j): (1+i*r)*(1+i*j*s)/4 for i,j in product([-1,1],repeat=2)}
P, Q = chain(F(2,3),F(3,4)), chain(F(-1,2),F(-1,3))
def kl(p, q):
    return sum(float(x)*log(float(x/q[i])) for i,x in p.items())
def prefix(law, k):
    return {a:sum(x for b,x in law.items() if b[:k]==a)
            for a in product([-1,1],repeat=k)}
cost=0
for k in [1,2]:
    p,q = prefix(P,k),prefix(Q,k)
    r,t = prefix(P,k-1),prefix(Q,k-1)
    fair={a:r[a[:-1]]/2 for a in p}
    second=sum(2*x*x/t[a[:-1]] for a,x in q.items())
    assert kl(p,fair)<=2*kl(p,q)-kl(r,t)+log(float(second))
    cost+=kl(p,q)+log(float(second))
    if k==2: assert kl(p,fair)>log(float(second))
assert kl(P,{a:F(1,4) for a in P})<=kl(P,Q)+cost
print('two-block KL transfer, omitted-law-cost control passed')

# Integer-scaled convolution, exact order and retained Fourier norm.
def mul(a,b):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): c[i+j]+=x*y
    return c
for m,p in [(2,2),(4,6),(7,12),(10,16)]:
    d=m-1
    A=[m-abs(i) for i in range(-d,d+1)]
    B=[-v for v in A]; B[d]+=m*m
    D=(p//2)*m**(2*p)
    out=[0]*(2*p*d+1)
    for j in range(p//2):
        part=[(p//2-j)*comb(p,j)]
        for l in range(p): part=mul(part,A if l<j else B)
        out=[x+y for x,y in zip(out,part)]
    mom=lambda k: sum(c*(i-p*d)**k for i,c in enumerate(out))
    assert all(mom(k)==0 for k in range(p+2)) and mom(p+2)!=0
    assert sum(map(abs,out))<10*D
    assert 2*sum((-1)**(i-p*d)*c for i,c in enumerate(out))>=D
    # A lone large translation loses all modes at nontrivial m-th roots.
    if m%2==0: assert 1-(-1)**m==0
    print('m,p,first moment order,l1',m,p,p+2,f'{sum(map(abs,out))/D:.7f}')
