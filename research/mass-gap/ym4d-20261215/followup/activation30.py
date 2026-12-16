"""GA30 finite controls. No physical or analytic verification."""
import numpy as np
from math import factorial, comb, exp, log
from itertools import product
from fractions import Fraction as Q
rng=np.random.default_rng(3001)
# Positive reversible model with a spatial shift. Check activation on
# ordered products with repetition, not a Fock-space or iid test.
N=6
states=np.array(list(product([-1.,1.],repeat=N)))
R=np.prod((1+.8*states[:,None,:]*states[None,:,:])/2,axis=-1)
G=(states-2*np.roll(states,1,axis=1)+np.roll(states,2,axis=1))/4
W=G@G.T/N
t,u=2,5
P=np.linalg.matrix_power(R,t)
c=np.sum(W*P)/len(states)
for r in [2,4,6]:
    B=W**r/len(states)
    assert np.trace(B)<=1
    m=np.trace(B@P)
    assert m>=c**r-1e-13
    v=np.trace(B@np.linalg.matrix_power(R,u))
    assert v>=m**(u/t)-1e-13
    assert v*v<=np.trace(B@B)*np.trace(np.linalg.matrix_power(R,2*u))+1e-13
    if r==2:
        vs=np.array([G[:,i]*G[:,j] for i,j in product(range(N),repeat=2)])
        assert np.max(abs(vs.T@vs/(len(states)*N*N)-B))<1e-14
# Removing the diagonal is not Jensen on a power.
assert np.mean([1.,-1.])**2>np.mean([1.*(-1.),(-1.)*1.])
print("shared shift-invariant chain, Gram, Jensen and collision control passed")
# Enumerate distances including wraps and repeated labels. Use exponent
# 4/3 in the sum and exact rational checks of the factorial envelope.
for M in range(2,9):
    for r in range(1,min(M,3)+1):
        z=0
        for xs in product(range(M),repeat=2*r-1):
            s=sorted((0,)+xs)
            g=[v-u for u,v in zip(s,s[1:]+[M])]
            z+=np.prod([(1+min(g[i-1],g[i]))**(-4/3) for i in range(2*r)])
        e=2**(2*r)*factorial(2*r-1)*comb(M+r-1,r-1)*4**r
        assert z<=e and Q(e,M**(2*r-1))<=Q(64*r,M)**r
print("cyclic count and factorial bounds M=2..8 passed")
# Dyadic fractional padding and holomorphic mixed displacement.
for n in (81,96,127):
    base=rng.random((6,6))
    D=base@base.T+np.eye(6)
    eig,Q0=np.linalg.eigh(D)
    eig/=max(eig)
    def T(t): return (Q0*eig**t)@Q0.T
    w=3
    p=2**((n//w).bit_length()-1)
    s=n/p-w
    A=[T(w)*rng.uniform(-1,1,size=D.shape) for i in range(3)]
    Z=sum(eig**n)
    for a in A:
        assert sum(np.linalg.svd(a@T(s),compute_uv=False)**p)<=Z+1e-10
    def read(x):
        out=np.eye(6)
        for i,d in enumerate((25,25,n-50)):
            out=out@A[i]@T(d-w+x[(i+1)%3]-x[i])
        return np.trace(out)/Z
    for _ in range(20):
        assert abs(read(6*np.exp(2j*np.pi*rng.random(3))))<=1+1e-10
    f=sum(np.prod([[1,-2,1][j] for j in x])*read(x) for x in product(range(3),repeat=3))/64
    assert abs(f)<=(32/25**2)**3
print("dyadic traces, odd/even sides and three simultaneous displacements passed")
for x in np.geomspace(.1,1e6,201):
    r=2*int(x/(2*exp(1)))
    assert (3*r*log(x/r) if r else 0)>=3*(x/exp(1)-2)-1e-8
print("even replication optimization passed")
