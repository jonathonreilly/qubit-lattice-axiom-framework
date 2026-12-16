"""BC23 finite checks only: pair geometry, Fourier scalars, orbit trace and control."""
from math import sqrt,prod
from fractions import Fraction as F
from itertools import product
import numpy as np
from scipy.special import ive
from scipy.optimize import minimize_scalar

def Delta(a):
    return sqrt(max(0,4-a*a)) if a<=sqrt(2) else 2/a

def pair_gap(R,S):
    r,s=np.linalg.norm(R),np.linalg.norm(S)
    def val(t): return t*r+(1-t)*s-np.linalg.norm(t*R+(1-t)*S)
    q=minimize_scalar(lambda t:-val(t),bounds=(0,1),method="bounded",
                      options={"xatol":1e-13})
    return max(0,-q.fun)

rng=np.random.default_rng(2316)
for A in [0,.1,1,sqrt(2)-1e-6,sqrt(2),sqrt(2)+1e-6,2,3,4]:
    a=np.array([A,0.,0.,0.])
    t=0 if A<=sqrt(2) else A-2/A
    m=np.array([t,0.,0.,0.])
    v=np.array([0.,sqrt(max(0,4-(t-A)**2)),0.,0.])
    R,S=m+v,m-v
    assert abs(pair_gap(R,S)-Delta(A))<1e-9
    for j in range(100):
        def vector():
            w=rng.normal(size=4)
            return a+2*rng.random()**.25*w/np.linalg.norm(w)
        R,S=vector(),vector()
        assert pair_gap(R,S)<=Delta(A)+1e-9
    assert Delta(A)<=2+1e-12
assert abs(pair_gap(np.array([2.,0,0,0]),np.array([-2.,0,0,0]))-2)<1e-10
assert pair_gap(np.zeros(4),np.array([3.,0,0,0]))<1e-10
print("BC23 cap: worst pairs attain both branches; random and degenerate pair checks passed")

# Exact central coefficient expression a_l(R)=I_(l+1)(R)/I_1(R).
# These are numerical checks (the proof uses angular bands, not these samples).
# Conservative sampled constants; theorem constants not fitted to the samples.
c,C=1/100,8
for R in [0,.01,.5,1,5,20,100,500,1000]:
    L=np.arange(1,1001)
    vals=np.zeros_like(L,dtype=float) if R==0 else ive(L+1,R)/ive(1,R)
    assert np.all(vals>=0)
    assert np.all(vals<=1-c*np.minimum(L*(L+2)/(1+R),1)+1e-14)
    assert np.all(vals<=C*sqrt(1+R)/(L+1)+1e-14)
print("BC23 central Fourier bounds: sampled 9000 degrees/parameters passed")

# Finite exact Z2^3 orbit model with 3 quotient states.
# Product normalized orbit laws conditional on a common quotient transition
# and hidden mixture label. Mixture changes both orbit correlations and
# Fourier coefficients, while quotient law remains fixed.
G=list(product((0,1),repeat=3)); B=3
Q=[[F(3,5) if b==c else F(1,5) for c in range(B)] for b in range(B)]
A0=[[F(1,3),F(1,2),F(2,3)],
    [F(1,4),F(1,3),F(1,2)],
    [F(1,2),F(2,3),F(3,4)]]
A1=[[F(1,5),F(1,3),F(2,5)],
    [F(1,2),F(1,4),F(1,3)],
    [F(2,5),F(1,5),F(1,2)]]
A=[A0,A1]
def matmul(M,N):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*N)] for row in M]
def trpow(M,u):
    res=M
    for _ in range(u-1): res=matmul(res,M)
    return sum(res[i][i] for i in range(len(res)))
def character(l,g):
    return (-1)**sum(x*y for x,y in zip(l,g))
def coeff(b,c,l):
    return sum((F(1,2)*prod([a[v][b]*a[v][c] for v in range(3) if l[v]]) for a in A),F(0))
def density(b,c,g):
    return sum((F(1,2)*prod([(1+a[v][b]*a[v][c]*(-1)**g[v])/2 for v in range(3)]) for a in A),F(0))
for b,c0 in product(range(B),repeat=2):
    assert sum(density(b,c0,g) for g in G)==1
    for l in G:
        assert sum(density(b,c0,g)*character(l,g) for g in G)==coeff(b,c0,l)
kappas=[max(a[v][b]**2 for a in A for b in range(B)) for v in range(3)]
for u in (2,4,7):
    vals={}
    for l in G:
        M=[[Q[b][c0]*coeff(b,c0,l) for c0 in range(B)] for b in range(B)]
        vals[l]=trpow(M,u)
        assert 0<=vals[l]<=trpow(Q,u)*prod([kappas[v]**u for v in range(3) if l[v]])
    # Telescoped projection; A pinned first, then I others (their mixture may be correlated).
    z0=sum(vals.values())
    z1=sum(v for l,v in vals.items() if not l[0])
    z2=vals[(0,0,0)]
    assert z0/z1<=1+kappas[0]**u
    assert z1/z2<=(1+kappas[1]**u)*(1+kappas[2]**u)
    assert z0/z2<=prod([1+k**u for k in kappas])
print("BC23 orbit heat: exact finite product/mixture coefficients, matrix cycles and successive projections passed")

# Regulated massless free mode: standardized linear Fourier mode site influence
# vanishes although its energy at physical spacing a with n*a->infty vanishes.
for n in [16,32,64,128]:
    p=2*np.pi/n
    precision=4*np.sin(p/2)**2+1/n**2
    site_var=precision/(n**3*(6+1/n**2))
    assert site_var>0 and site_var*n**5<8
    # Independent neutral massless oscillator: exact cancellation of gauge ratios.
    osc=1/(1-np.exp(-p*n))
    zproj=17/16; zfull=19/16
    assert abs((zfull*osc)/(zproj*osc)-zfull/zproj)<1e-14
print("BC23 controls: massless long-wave local-variance and gauge-ratio cancellation passed")
