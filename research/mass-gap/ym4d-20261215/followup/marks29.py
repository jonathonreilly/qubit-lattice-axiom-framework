"""MA29 finite diagnostics, no proof by sampling."""
from itertools import product
from fractions import Fraction as F
import numpy as np
from numpy.linalg import eigh, eigvalsh, norm, matrix_power
rng=np.random.default_rng(2901)
def root(a):
    d,u=eigh(a)
    return (u*np.sqrt(np.maximum(0,d)))@u.T
for p in range(4,10):
    for case in range(12):
        a=rng.normal(size=(7,7))
        C=root(a@a.T)
        Y=np.eye(7)
        rhs=1.
        for j in range(p):
            z=rng.normal(size=(7,7))
            V=z@z.T
            V/=norm(V,2)
            M=np.diag(rng.random(7))
            X=root(C)@M@root(C)
            Y=Y@V@X
            rhs*=np.trace(matrix_power(X,p))**(1/p)
        assert abs(np.trace(Y))<=rhs*(1+1e-9)
        Y=rng.random((7,7))
        T=Y@Y.T
        G=np.diag([1.,1.,0.,1.,0.,1.,0.])
        B=G@T@G
        H=G@rng.random((7,7))@G
        Z=root(B)@H@root(B)
        a=np.trace(matrix_power(Z@Z.T,p))
        b=np.trace(matrix_power(H@B@H.T@B,p))
        assert abs(a-b)<=1e-9*b
        assert b<=np.trace(matrix_power(H@T@H.T@T,p))*(1+1e-9)
print("72 noncommuting contractions and alternating compressed traces")
# Binary chain with neighboring parity interactions. Target edge (1,2).
# The ends are the boundary. Mismatched untouched parity labels are allowed.
words=list(product(range(2),repeat=5))
ratio=[F(1,2),F(1,3),F(1,4),F(1,5),F(1,6)]
other=ratio[::-1]
def defect(e,w,i):
    return e[i]^e[i+1]^w[i]
def wt(e,w,r,z):
    ans=F(1)
    for j in range(5):
        ans*=r[j]**e[j]
    return ans*z**sum(defect(e,w,i) for i in range(4))
count=0
for z in (F(0),F(1,5),F(1)):
    w=(0,1,0,0)
    for v in product(range(2),repeat=4):
        for e,f in product(words,repeat=2):
            u={j for j in (1,2) if e[j]!=f[j]}
            for _ in range(5):
                u|={j for j in range(5) if e[j]!=f[j] and ({j-1,j+1}&u)}
            if 0 in u or 4 in u or v[1]!=w[1]: continue
            if any(w[i]!=v[i] and ({i,i+1}&u) for i in range(4)): continue
            g=tuple(f[i] if i in u else e[i] for i in range(5))
            h=tuple(e[i] if i in u else f[i] for i in range(5))
            assert defect(g,w,1)==defect(f,v,1)
            a=wt(e,w,ratio,z)*wt(f,v,other,z)
            b=wt(g,w,ratio,z)*wt(h,v,other,z)
            t=F(1)
            for i in u: t*=max(ratio[i]/other[i],other[i]/ratio[i])
            assert abs(a-b)*(t+1)<=(a+b)*(t-1)
            count+=1
print("exact local orbit comparisons including hard zeros", count)
T=np.diag([1.,.001])
D=np.diag([1.,100.])
assert norm(root(T)@D@root(T),2)==1 and D[1,1]>1
print("arbitrary small-top compression needs a denominator")
# Hard mixed constraints: enumerate a finite binary coboundary analogue,
# including a spatial restriction, and test normalized heat comparisons.
def cob(c):
    return (c[0]^c[1],c[1]^c[2],c[2]^c[0])
bits=list(product(range(2), repeat=3))
for mask in bits:
    H=[i for i,x in enumerate(mask) if x]
    for spatial in (False, True):
        allowed=[b for b in bits if not spatial or sum(b)%2==0]
        def accepts(a,b,c):
            return all(a[i]^b[i]==cob(c)[i] for i in H)
        adj=np.array([[any(accepts(a,b,c) for c in bits) for b in allowed] for a in allowed])
        assert np.all(adj.diagonal()) and np.array_equal(adj,adj.T)
        assert np.array_equal(adj@adj,adj)
for p in (4,7,13):
    R=np.array([[1.,.01],[.01,1.]])
    r=eigvalsh(R)[-1]
    full=np.trace(matrix_power(R,p))
    assert abs(full-(1.01**p+.99**p))<1e-12
    raw_share=1/full
    M_T=full/r**p
    M_B=1.
    eps=1-1/r
    assert 1/8-p*eps<=raw_share<=1
    assert (1/8-p*eps)*M_T<=M_B<=(1-eps)**(-p)*M_T
print("16 hard crossing relations and normalization identities passed")
