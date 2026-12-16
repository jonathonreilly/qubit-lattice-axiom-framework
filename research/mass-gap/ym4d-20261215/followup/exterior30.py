"""Finite checks only. Run with python3 -E exterior30.py."""
from fractions import Fraction as F
from itertools import product, combinations
from math import sqrt, exp, comb
import numpy as np

# Scalar convolution cutoff algebra on a finite four-torus with a zero-sum
# 12-source. Symbols d, d* restricted to the magnetic source and its image.
n = 12
x = np.arange(n)
z = np.asarray(np.meshgrid(*(4*[np.exp(2j*np.pi*x/n)-1]), indexing='ij'))
lap = (abs(z)**2).sum(axis=0)
ghat = np.divide(1., lap, where=lap>0, out=np.zeros_like(lap))
radius = np.maximum.reduce(np.meshgrid(*(4*[np.minimum(x,n-x)]), indexing='ij'))
gr = np.fft.fftn(np.fft.ifftn(ghat).real * (radius <= 3))
f = z[2]**3
q = (1-lap*gr)*f
w = np.asarray([-np.conj(z[1]),np.conj(z[0]),0*z[0],0*z[0]])
sym = np.asarray([z[a]*w[b]-z[b]*w[a] for a,b in combinations(range(4),2)])
err = sym*(gr-ghat)*f
assert np.max(abs(err+sym*ghat*q)) < 1e-11
assert np.linalg.norm(err) <= np.linalg.norm(q)*(1+1e-12)
assert np.linalg.norm(err) > .01
print("cutoff convolution and projection contraction passed")

# Adaptive Bernoulli conditional normalization on a dependent string.
s = 6
strings = list(product((0,1),repeat=s))
subsets = [a for h in range(s+1) for a in combinations(range(s),h)]
V, weights, raw = [], [], []
for bits in strings:
    row, other, wt = [], [], F(1)
    for j,b in enumerate(bits):
        p = F(1+2*(sum(bits[:j])%2),4) if j else F(1,2)
        wt *= p if b else 1-p
        row.append(float(b-p)/sqrt(float(p*(1-p))))
        other.append(2*b-1)
    V.append([np.prod([row[i] for i in A]) for A in subsets])
    raw.append([np.prod([other[i] for i in A]) for A in subsets])
    weights.append(wt)
assert sum(weights)==1
for v,good in [(V,True),(raw,False)]:
    v = np.array(v)
    gram = (v.T*np.array(weights,dtype=float))@v
    assert np.allclose(gram,np.eye(2**s)) == good
for h in range(1,s+1):
    for i in range(s):
        assert sum(i in a and len(a)==h for a in subsets)*s == h*comb(s,h)
print("64 conditional products orthonormal, naive centering rejected")

# Finite positive spectral convolution for several powers.
for h in range(1,6):
    for j in (1,2,5):
        a = (.1,.4,.9)
        weights = (.15,.25,.1)
        c = sum(w*exp(-j*x) for x,w in zip(a,weights))
        mass = 0.
        for A in product(range(3),repeat=h):
            mass += np.prod([weights[i] for i in A])*exp(-j*sum(a[i] for i in A))
        assert abs(mass-c**h)<1e-12
print("positive spectral convolution checks 15")

# Check a polynomial filter by exact convolution of coefficients. Its
# coefficient amplification must be counted even for a unit bounded filter.
for p,q in [(1,1),(2,3),(4,1)]:
    x0 = F(p,p+q)
    norm = x0**p*(1-x0)**q
    for N in (1,3,7):
        coeff = [(-1)**j*comb(N*q,j)/norm**N for j in range(N*q+1)]
        assert sum(abs(v) for v in coeff) == 2**(N*q)/norm**N
        for x in (x0,F(1,9),F(1,2),F(9,10)):
            ans = sum(c*x**(j+p*N) for j,c in enumerate(coeff))
            assert ans == (x**p*(1-x)**q/norm)**N
            assert 0<=ans<=1 and (ans==1)==(x==x0)
print("9 exact filters with coefficient costs")
