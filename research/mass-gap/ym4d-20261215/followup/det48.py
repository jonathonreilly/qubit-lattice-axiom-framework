"""DP48: exhaustive finite arithmetic, no sampled Wilson fields."""
from fractions import Fraction as F
from itertools import product, permutations, combinations
from math import prod

P=list(permutations(range(3)))
parity=[(-1)**sum(i>j for a,i in enumerate(p) for j in p[a+1:]) for p in P]
def controls(masses,r,a):
    labels=range(len(masses))
    S={(i,j):1-r+int(i==j)*r/masses[i] for i,j in product(labels,repeat=2)}
    z=[F(1)]+[r*r]*(len(masses)-1)
    H=sum(z)
    p=sum(x**2 for x in z)/H**2
    c3=sum(x**3 for x in z)/H**3
    def J(i,j): return S[i,j]**2*masses[i]*masses[j]/H
    def hinge(w): return max(F(0),1-w/a)
    def B(w): 
        if not w: return F(0)
        return ((1-w)**2-hinge(w)-w*w*hinge(1/w))/(1+w*w)
    X=Z=Q=M=total=F(0)
    for L in product(S,repeat=3):
        cost=prod(J(*q) for q in L)
        if not cost: continue
        z=[prod(S[L[k][0],L[g[k]][1]] for k in range(3)) for g in P]
        A=sum(sign*v for sign,v in zip(parity,z))**2/sum(v*v for v in z)
        w=S[L[0][0],L[1][1]]*S[L[1][0],L[0][1]]/(S[L[0]]*S[L[1]])
        b=B(w)
        assert 0<=A<=3 and 0<=b<=1
        if w: assert b==B(1/w)
        total+=cost; X+=A*cost; Z+=b*cost; Q+=hinge(w)*cost
        M+=(A-b)**2*cost
    assert total==1 and X==1-3*p+2*c3 and Z==1-p-Q
    assert M-(X-Z)**2<=3*(X+Z)
    if r==1 and len(masses)==3: assert X==F(2,9) and Z==0
    if r==1 and len(masses)==2: assert X==Z==0
    print("classes",len(masses),"ratio",r,"cut",a,"prices",X,Z)
for pi in ((F(1,97),F(96,97)),(F(1,2),F(1,3),F(1,6))):
    for r in (F(1),F(5,6),F(99,100)):
        controls(pi,r,F(1,2) if r==F(5,6) else F(1,8))
cnt=0
for ls in product(range(8),repeat=4):
    z=tuple(F(k,8) for k in ls)
    s=sum(z)
    if s>1: continue
    u=sum(x*x for x in z)
    v=sum(x**3 for x in z)
    e=sum(prod(g) for g in combinations(z,3))
    A=s+s*s-u+e
    C=s*s+s-(s+2)*u+v
    assert C-(1-s)*A==s*s-u+sum(x*(s-x)**2 for x in z)-(1-s)*e>=0
    if sum(x>0 for x in z)<=1: assert C==(1-s)*A
    cnt+=1
print("restored tail tests",cnt)
