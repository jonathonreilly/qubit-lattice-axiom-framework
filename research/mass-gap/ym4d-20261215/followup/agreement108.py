"""HA108 exact finite stochastic controls. Python 3, no Wilson simulation."""
from fractions import Fraction as F
from itertools import product
def mm(A,B):
    return [[sum(x*y for x,y in zip(r,c)) for c in zip(*B)] for r in A]
def trace(A):
    return sum(A[i][i] for i in range(len(A)))
def law(A):
    return [[F(v*v,trace(mm(A,A))) for v in row] for row in A]
# Positive symmetric translation-invariant transfer with four states.
K=[[ [9,3,2,1][i^j] for j in range(4)] for i in range(4)]
W=mm(K,K)
P=law(W)
D=F(trace(mm(W,W)),trace(W)**2)
p=F(1)
for i in (1,2):
    e=sum(P[x][y] for x,y in product(range(4),repeat=2)
          if x>>(2-i)==y>>(2-i))
    a=e/p
    m2=F(0)
    tot=F(0)
    for z,t in product(range(4),repeat=2):
        for v in range(2**(i-1)):
            r=[0,0]
            for x in range(4):
                if x>>(3-i)==v:
                    r[(x>>(2-i))&1]+=K[z][x]*K[x][t]
            m2+=(r[0]-r[1])**2
            tot+=sum(r)**2
    assert 2*a-1==m2/tot and a>=F(1,2)
    print("bit",i,"agreement",a,"squared bridge bias",m2/tot)
    p=e
assert 4*p*D==1
print("purity by two-period trace and agreement",D,1/(4*p))
for k in range(1,5):
    N=2**(2*k+1)
    def f(x):
        return ((x>>(2*k))+sum(((x>>(2*j))&3)==3 for j in range(k)))%2
    a=[f(x) for x in range(N)]
    counts=[sum(a[x]!=a[x^b] for x in range(N)) for b in range(1,N)]
    assert counts.count(N)==1 and counts.count(N//2)==N-2
    print(2*k+1,"bits, distinct nonzero-mask mismatch counts",sorted(set(counts)))
