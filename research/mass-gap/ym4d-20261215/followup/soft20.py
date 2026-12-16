"""Finite binary diagnostics; not a Wilson-field simulation."""
from fractions import Fraction as F
from itertools import product
from math import log
bits=range(8); fbits=range(64)
def dot(a,b):return (a&b).bit_count()%2
def d(z):
    b=dot(z,3)|(dot(z,6)<<1)|(dot(z,5)<<2)
    return b|(b<<3)
def dt(s):return sum((dot(s,d(1<<i))<<i) for i in range(3))
Q=sorted(set(dt(s) for s in fbits)); B=sorted(set(d(z) for z in bits))
reps={d(z):z for z in bits}
def mm(A,B):
    n=len(A)
    return [[sum(A[i][k]*B[k][j] for k in range(n)) for j in range(n)] for i in range(n)]
def tr(A):return sum(A[i][i] for i in range(len(A)))
def pw(A,p):
    R=[[F(i==j) for j in range(len(A))] for i in range(len(A))]
    for _ in range(p):R=mm(R,A)
    return R
def trp(A,p):return tr(pw(A,p))
# Gauge quotient of 3 sign bits; all matrices here on full counting space with
# the flat signs projected by the kernel. Exact trace of M^{1/2} C U M^{1/2}
# uses M C U under cyclicity.
def cw(x):
    p=F(1)
    for i,c in enumerate((3,5,7)):p*=F(c) if not (x>>i)&1 else F(1,c)
    return p
def M(x):return F(1)+F(d(x).bit_count(),7)
L=[z for z in bits if not d(z)]
X={}
for w in B:
    X[w]=[[M(x)*sum(cw(x^y^reps[w]^l) for l in L)/(8*len(L)) for y in bits] for x in bits]
def sumlayer(eta):
    return [[sum(eta**w.bit_count()*X[w][i][j] for w in B) for j in bits] for i in bits]
P=4
for eta in (F(1,10),F(1,2),F(9,10),F(1)):
    H=sumlayer(eta); den=trp(H,P); prev=pw(H,P-1)
    post={w:eta**w.bit_count()*tr(mm(X[w],prev))/den for w in B}
    assert sum(post.values())==1 and all(p>=0 for p in post.values())
    tilted=sum(p*eta**(-w.bit_count()) for w,p in post.items())
    assert tilted==tr(mm(sumlayer(F(1)),prev))/den
    assert tilted**P<=trp(sumlayer(F(1)),P)/den
    m={z:sum(p*eta**((w^d(z)).bit_count()-w.bit_count()) for w,p in post.items()) for z in bits}
    p=(1-eta)/2; rho={q:F(0) for q in Q}
    for s in fbits:rho[dt(s)]+=p**s.bit_count()*(1-p)**(6-s.bit_count())
    nu={q:sum(m[z]*(-1)**dot(z,q) for z in bits)/8 for q in Q}
    assert sum(nu.values())==1 and all(v>=0 for v in nu.values())
    for q in Q:
        multiplier=sum(pp*eta**(-w.bit_count())*(-1)**dot(q,reps[w]) for w,pp in post.items())
        assert nu[q]==rho[q]*multiplier and nu[q]<=rho[q]*tilted
        if eta<1: assert rho[q]>0
    if eta==1:assert rho[0]==nu[0]==1
    kl=sum(float(v)*log(float(v/rho[q])) for q,v in nu.items() if v>0)
    assert kl<=log(float(tilted))+1e-10
    # derivative of analytic trace polynomial w.r.t. log eta, same normalization.
    D=[[sum(w.bit_count()*eta**w.bit_count()*X[w][i][j] for w in B) for j in bits] for i in bits]
    assert tr(mm(D,prev))/den==sum(w.bit_count()*v for w,v in post.items())
print("SE20.2-4 exact single-layer Hölder, shifted-character inversion, KL density and derivative: pass")
