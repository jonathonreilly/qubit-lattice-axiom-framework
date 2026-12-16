#!/usr/bin/env python3
"""R25 exact shell, finite projected crossing, entropy and conditional geometry diagnostics."""
from collections import Counter
from itertools import combinations, product
from fractions import Fraction as F
import math
import numpy as np

def shift(x,i,k=1): return tuple(v+(k if j==i else 0) for j,v in enumerate(x))
def boundary(c):
    x,*dirs=c
    return {(y,*[j for j in dirs if j!=i]) for i in dirs for y in (x,shift(x,i))}
def adjacent(p):
    x,*dirs=p
    return {(y,*sorted(dirs+[i])) for i in range(4) if i not in dirs for y in (x,shift(x,i,-1))}

for axes in combinations(range(4),2):
    f=((0,0,0,0),*axes)
    A=adjacent(f); orig=set().union(*map(boundary,A))
    assert len(A)==4 and len(orig)==21
    B={}
    for g in sorted(orig-{f}):
        old=next(c for c in A if g in boundary(c))
        candidates=[c for c in adjacent(g) if c!=old and c[1:]==old[1:]]
        assert len(candidates)==1 and boundary(candidates[0])&orig=={g}
        B[candidates[0]]=g
    assert len(B)==20
    C={}
    caps=[g for g in orig-{f} if g[1:]==axes]
    assert len(caps)==4
    for g in caps:
        old=next(c for c in A if g in boundary(c))
        for c in adjacent(g):
            if c[1:]!=old[1:]:
                assert boundary(c)&orig=={g}
                C[c]=g
    assert len(C)==8 and not set(C)&set(B)
    outside_B=Counter(g for c in B for g in boundary(c)-orig)
    outside_C=Counter(g for c in C for g in boundary(c)-orig)
    assert Counter(outside_B.values())=={1:84,4:4}
    assert Counter(outside_C.values())=={1:32,2:4}
    assert not set(outside_B)&set(outside_C)
    assert set(C.values())==set(caps) and Counter(C.values())=={g:2 for g in caps}
    for c,g in C.items():
        assert sum(outside_C[q] for q in boundary(c)-{g})==6
    for c,g in B.items():
        assert sum(outside_B[q] for q in boundary(c)-{g})==(5 if g in caps else 8)
    S=orig|set(outside_B)|set(outside_C)
    assert len(S)==145
    for n in (10,11):
        mod=lambda obj:(tuple(u%n for u in obj[0]),*obj[1:])
        assert len(set(map(mod,S)))==145
        assert len(set(map(mod,A|set(B)|set(C))))==32
W=[F(23,15)]+[F(9,8)]*4
K=sum(1/w for w in W); J=sum(1/w**3 for w in W)
assert K==F(871,207) and J==F(27378391,8869743)
assert F(22,7)/(K*min(W))<F(7,10)
assert F(1,2)-2/K==F(43,1742)<F(25,1000)
assert J/(3*K**4)==F(1889108979,575536166881)<F(33,10000)
assert F(1,24)-F(33,10000)-F(4,720)>F(32,1000)
assert F(1,24)-F(33,10000)-F(10,720)>F(24,1000)
assert F(2)-F(25,1000)**2/(4*F(32,1000))==F(2043,1024)>F(399,200)
print("DR25 145-face enlarged shell: 6 orientations, counts, alias margins and exact rational energy bound pass")

# Tiny surrogate illustrating the exact crossing algebra with common bit shift
# and arbitrary spatial weights. Not a simulated Wilson field.
nb=3; d=1<<nb
shifts=[]
for j in range(nb):
    S=np.zeros((d,d))
    for a in range(d): S[a,a^(1<<j)]=1
    shifts.append(S)
def prodmat(mats,D):
    ans=np.eye(D)
    for M in mats: ans=ans@M
    return ans
Cbit=prodmat([np.eye(d)+.2*S for S in shifts],d)
Cbase=np.kron(np.array([[1,.3,.2],[.3,1,.4],[.2,.4,1]]),Cbit)
U=[np.kron(np.eye(3),S) for S in shifts]
D=3*d
# G does not read the bit coordinate.
G=np.repeat([1.,0.,1.],d)
diag=np.sqrt(np.linspace(.17,1.4,D))*G
M=np.diag(diag)
for eta in (0.,.01,.4,.99,1.):
    B=M@Cbase@prodmat([np.eye(D)+eta*S for S in U],D)@M
    assert np.min(np.linalg.eigvalsh(B)) > -1e-10
    for P in (4,5,6):
        trace=np.trace(np.linalg.matrix_power(B,P))
        for S in range(1,d):
            I=[j for j in range(nb) if S>>j&1]
            Czero=Cbase@prodmat([np.eye(D)+eta*U[j] for j in range(nb) if j not in I],D)
            Bzero=M@Czero@M
            H=eta**len(I)*M@Czero@prodmat([U[j] for j in I],D)@M
            assert np.min(H)>=-1e-10
            assert np.min(np.linalg.eigvalsh(eta**len(I)*Bzero-H))>-1e-10
            p=np.trace(H@np.linalg.matrix_power(B,P-1))/trace
            assert p <= eta**len(I)/(1+eta**len(I))+1e-10
            # Repeat this mark at two crossings, leaving the other crossings genuine.
            q=np.trace(H@B@H@np.linalg.matrix_power(B,P-3))/trace
            assert q <= eta**(2*len(I))+1e-10
print("DR25 exact finite projected-convolution structure and common-period one/joint mark bounds pass")

# Relative entropy frequency bound in a correlated finite probability model:
# an unobserved mixed Bernoulli parameter, then a nonlocal conditioning.
V=8; q=.07
weights={}
for b in product((0,1),repeat=V):
    s=sum(b)
    weights[b]=.35*q**s*(1-q)**(V-s)+.65*(q/3)**s*(1-q/3)**(V-s)
assert abs(sum(weights.values())-1)<1e-12
mass=sum(w for b,w in weights.items() if sum(b)>=2)
cond={b:w/mass for b,w in weights.items() if sum(b)>=2}
Drel=-math.log(mass)
EX=sum(w*sum(b) for b,w in cond.items())
mgf=sum(w*math.exp(sum(b)) for b,w in weights.items())
assert EX<=Drel+math.log(mgf)+1e-12
assert math.log(mgf)<=V*math.log(1+q*(math.e-1))+1e-12
print("DR25 correlated actual common-record conditioning entropy/frequency algebra pass")

# Abstract entropy-floor tightness: iid p rare marks conditioned on fixed density r.
# KL rate <= O(e^{-rho beta}) yet retained mark density far above p.
# Use a real target r and limiting binomial rate (Stirling), not tiny finite rounding.
rho=1.995; beta=12; exponent=8.
p=math.exp(-exponent*beta)
r=math.exp(-rho*beta)/(exponent*beta)
KL=r*math.log(r/p)+(1-r)*(math.log1p(-r)-math.log1p(-p))
assert KL<math.exp(-rho*beta)
assert r>1e20*p
print("DR25 entropy floor cannot imply long-tail rate: limiting binomial entropy test pass")

# Conditional abelian patch: central mixed face in axes 0,1; angle along
# its oriented boundary pi/3, all other links identity. Integer oriented
# coefficient in units pi/3; no alias in box >=4.
p=((0,0,0,0),0,1)
x,i,j=p
link={(x,i):1,(shift(x,i),j):1,(shift(x,j),i):-1,(x,j):-1}
faces={}
for base in product(range(-1,2),repeat=4):
  for a,b in combinations(range(4),2):
    coeff=link.get((base,a),0)+link.get((shift(base,a),b),0)-link.get((shift(base,b),a),0)-link.get((base,b),0)
    if coeff: faces[(base,a,b)]=coeff
assert faces[p]==4
assert all(abs(v)==1 for g,v in faces.items() if g!=p)
assert all(g==p for g,v in faces.items() if math.cos(v*math.pi/3)<0)
print("DR25 compact conditional preferred-bit countercontrol: single central mixed negative, all spatial preferred signs zero")
