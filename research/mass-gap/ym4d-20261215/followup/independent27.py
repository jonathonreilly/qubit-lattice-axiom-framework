"""Finite diagnostics of BL27; no continuum proof verification."""
from fractions import Fraction as F
from math import exp, log
import numpy as np
from scipy.special import ive
from scipy.sparse import coo_matrix

# The Bessel ratio follows from Ward integration in each representation degree.
# Independently evaluate scipy's scaled Bessel ratios and the proposed bound.
nchecks = 0
for R in [0.01, 0.1, 1, 3, 12, 60, 600, 6000]:
    for j in range(1, 15):
        a = ive(j+1, R)/ive(j, R)
        bound = 2*R/(2*R+2*j+1)
        assert 0 <= a <= bound + 2e-14
        nchecks += 1
print(f"Bessel/Ward: {nchecks} finite ratio checks passed")
# Perturbation must fail: replacing the denominator's 2j+1 by 4j+2
# would require twice the leading high-R deficit.
R=6000
assert ive(2,R)/ive(1,R) > 2*R/(2*R+6)
print("Factor-two Ward perturbation is falsified at R=6000")

# Exact finite square-degree Fourier sum with exact tail comparison.
for x in [F(0), F(1,16), F(1,4), F(3,5)]:
    B=(1+x)/(1-x)**3-1
    sub=sum((l+1)**2*x**l for l in range(1,41))
    # Exact remaining series shift: (l+42)^2 starting at l=0.
    tail=x**41*(x*(1+x)/(1-x)**3 + 84*x/(1-x)**2 + F(42**2)/(1-x))
    assert B==sub+tail
    if x>0:
        assert B>4*x # retaining only the fundamental is not the uniform bound
print("Exact full all-degree Fourier cost checked with geometric-series tail")

# Explicit conflict graph of a 4^4 torus. Allocate M per path by a greedy
# deterministic algorithm, including near-parallel disjoint path runs.
n=4
sites=list(np.ndindex(n,n,n,n))
idx={v:i for i,v in enumerate(sites)}
def shift(v,i):
    w=list(v); w[i]=(w[i]+1)%n
    return tuple(w)
def edge(v,i): return 4*idx[v]+i
E=len(sites)*4
G=[set([e]) for e in range(E)]
for v in sites:
    for i in range(4):
        for j in range(i+1,4):
            face={edge(v,i),edge(v,j),edge(shift(v,i),j),edge(shift(v,j),i)}
            assert len(face)==4
            for e in face: G[e].update(face)
assert max(map(len,G))==19
# For the combinatorial allocation only, partition the complete link list into
# disjoint lists. The greedy proof holds for arbitrary disjoint sets; actual
# holonomy applications need the ordered paths separately.
rng=np.random.default_rng(3)
for r in [1,2,3,4,5]:
    paths=np.array_split(rng.permutation(E),r)
    L=min(map(len,paths)); M=L//(19*r)
    assert M>=1
    forbidden=set();selected=[]
    for path in paths:
        sel=[]
        for _ in range(M):
            e=next(e for e in path if e not in forbidden)
            sel.append(int(e)); forbidden.update(G[e])
        assert len(sel)==M;selected.extend(sel)
    assert len(set(selected))==r*M
    assert all(e2 not in G[e1] for i,e1 in enumerate(selected) for e2 in selected[i+1:])
print(f"4D conflict graph: {E} links; max degree {max(map(len,G))-1}; all disjoint-list allocations passed")

# Quantitative joint relative density and maximal-correlation check on
# exact rational probability tables with cutoff-dependent rare readout.
# Haar analogue is uniform; conditional densities close in sup norm.
N=31
delta=F(1,5)
p1=[F(1,N)]*N
p1[0]*=1+delta; p1[1]*=1-delta
p2=[F(1,N)]*N
p2[0]*=1-delta; p2[1]*=1+delta
mu=[(x+y)/2 for x,y in zip(p1,p2)]
assert mu==[F(1,N)]*N
f=[F(0)]*N;f[0]=F(1)
mf=sum(x*y for x,y in zip(mu,f));vf=sum(x*(y-mf)**2 for x,y in zip(mu,f))
m1=sum(x*y for x,y in zip(p1,f));m2=sum(x*y for x,y in zip(p2,f))
pred_var=((m1-mf)**2+(m2-mf)**2)/2
assert pred_var <= delta**2/(1-delta)*vf
reverse=sum((float(x)*log(float(x/y))+float(x)*log(float(x/z)))/2
            for x,y,z in zip(mu,p1,p2))
assert 0 <= reverse <= float(4*delta**2/(1-delta))
# Conditioning on the whole graph when the same path is reused would have
# conditional variance equal to original, not this small contracted value.
assert vf > delta**2/(1-delta)*vf
print("Rare-readout maximal-correlation and reverse-KL arithmetic checked; path reuse falsifies naive independence")

# Explicit Maxwell transverse Gaussian lower variance on a contractible
# 4D torus square, by Fourier inversion on transverse nonzero modes.
# Use J's actual finite lattice Fourier coefficients to compute its variance.
J=np.zeros((n,n,n,n,4))
for s in range(2):
    J[s,0,0,0,0] += 1
    J[s,2,0,0,0] -= 1
    J[2,s,0,0,1] += 1
    J[0,s,0,0,1] -= 1
assert np.array_equal(np.sum(J,axis=(0,1,2,3)),np.zeros(4))
div=sum(J[...,i]-np.roll(J[...,i],1,axis=i) for i in range(4))
assert np.max(abs(div))==0
beta=3
hat=np.fft.fftn(J,axes=(0,1,2,3),norm="ortho")
lam=sum(4*np.sin(np.pi*np.arange(n)/n).reshape(tuple(n if i==j else 1 for i in range(4)))**2 for j in range(4))
norm=np.sum(J*J)
var=np.sum(np.abs(hat[lam>0])**2/lam[lam>0,None])/beta
assert var>=norm/(16*beta)-1e-14
char=exp(-var/2)
assert char <= exp(-norm/(32*beta))+1e-14
print(f"Contractible Maxwell square: perimeter={norm:.0f}, variance={var:.9f}, lower bound={norm/(16*beta):.9f}")

# Scale cost control: bound x using its log directly; physical exponential
# paths beat all polynomial weights, fixed microscopic path does not.
for beta in [100, 300, 1000]:
    r=4;L=round(exp(beta/100))
    M=L//(19*r)
    # At very small beta and short M, no estimate promised. Use eventual regime.
    if M:
        x=exp(-M*log(1+1/(4*beta)))
        assert 0<x<1
beta=100
r=2
L=10**7;M=L//(19*r)
x=exp(-M*log(1+1/(4*beta)))
assert x<1e-200
q=4*beta/(4*beta+1)
assert (1+q)/(1-q)**3-1>1
print("Long-path erasure and fixed-short-path failure checked")
print("BL27 finite diagnostics: PASS (not a proof verification)")
