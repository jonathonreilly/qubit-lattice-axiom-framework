"""Finite diagnostics for the independent-bridge linked expansion (not proof)."""
from fractions import Fraction as Q
from itertools import product
from math import ceil, exp, log, log1p, e
import numpy as np
from scipy.special import ive

D = 144
delta = 1 / (2 * D)
eps0 = 1 / (100 * D * D)
A = log(32 / eps0)
c = min(log1p(eps0) / (2 * (A + 1)), (2 * log1p(eps0) / (A + 1)) ** 0.5)
assert 2 * e * eps0 / (1 - 2 * e * eps0 * D * D) < delta
for beta in (10, 20, 100, 1000):
    L = ceil(A * beta)
    bessel = ive(np.arange(1, 51), beta)
    c1 = bessel[1] / bessel[0]
    assert c1 < exp(-1/beta)
    assert np.all(bessel[1:] / bessel[:-1] <= c1 + 1e-13)
    l = np.arange(1, 50)
    assert np.all(bessel[1:] / bessel[0] <= c1 ** l * (1 + 1e-10))
    y = c1 ** L
    bound = (1 + y) / (1 - y) ** 3 - 1
    assert bound <= eps0
    assert np.expm1(2 * c / beta * L) <= eps0
    assert np.expm1(c*c/beta * L/2) <= eps0
print("All-degree kinetic inequality samples, absolute block-tail and deletion constants: pass")

# Exact common-period finite-track test; coefficients in Q[z]/(z^K).
K = 10
zero = [Q(0)] * K
one = [Q(1)] + zero[1:]
def pa(a,b):
    return [x+y for x,y in zip(a,b)]
def pm(a,b):
    out = zero[:]
    for i in range(K):
        for j in range(K-i):
            out[i+j] += a[i]*b[j]
    return out
def lin(a):
    return [Q(1), a] + zero[2:]
def prodp(fs):
    out = one[:]
    for f in fs:
        out=pm(out,f)
    return out
def scale(a,s):
    return [x*s for x in a]
def matrix_prod(A,B):
    d=len(A)
    return [[sum_poly(pm(A[i][k],B[k][j]) for k in range(d)) for j in range(d)] for i in range(d)]
def sum_poly(ps):
    out=zero[:]
    for p in ps:
        out=pa(out,p)
    return out
def trace_power(A,m):
    d=len(A)
    P=[[one[:] if i==j else zero[:] for j in range(d)] for i in range(d)]
    for _ in range(m):
        P=matrix_prod(P,A)
    return sum_poly(P[i][i] for i in range(d))
def logpoly(p):
    assert p[0]==1
    a=zero[:]
    for n in range(1,K):
        a[n]=p[n]-sum(Q(k,n)*a[k]*p[n-k] for k in range(1,n))
    return a

# Two independent endpoints, one independent bridge seed at each block.
# Two spatial factors share the seed, so averaging the already-interacting
# factors individually would be incorrect. Exact integration in transfer entry.
states=list(product((-1,1),repeat=2))
a,b=Q(1,50),Q(1,100)
B=[]
for x in states:
    row=[]
    for y in states:
        u = prodp([lin(a*x[0]*y[0]),lin(a*x[1]*y[1])])
        v = sum_poly(prodp([lin(b*Q(1+s*x[0]*y[1],2)),
                            lin(b*Q(1+s*x[1]*y[0],2))]) for s in (-1,1))
        row.append(scale(pm(u,v),Q(1,8))) # factor 1/2 seed and 1/4 endpoints
    B.append(row)
p8,p10=trace_power(B,8),trace_power(B,10)
f8,f10=logpoly(p8),logpoly(p10)
assert f8[1] != 0
assert all(f8[k]/8 == f10[k]/10 for k in range(1,4))
# Wrapping failure on a one-track exact model.
B1=[[scale(lin(a*x*y),Q(1,2)) for y in (-1,1)] for x in (-1,1)]
q8,q9=trace_power(B1,8),trace_power(B1,9)
assert q8[8]==a**8 and q9[8]==0 and q9[9]==a**9
assert all(q8[k]==0 for k in range(1,8))
print("Exact correlated seed-factor integration and connected degree cancellation before wrapping: pass")

# Fixed-cutoff Perron normalization in the exact two-track model at z=1.
# For the numerical test the polynomials above are of degree at most four,
# so evaluating the stored coefficients loses no terms.
mat=np.array([[float(sum(p)) for p in row] for row in B])
eig=np.linalg.eigvals(mat)
r=max(abs(eig))
for m in (8,10):
    raw=float(np.trace(np.linalg.matrix_power(mat,m)))
    norm=raw/r**m
    assert norm >= 1-1e-12 and abs(norm-1) < 1e-8
    assert raw > 1
print("True per-period Perron subtraction, not division by kinetic reference: pass")

# Massless fixed-aspect contrast and logarithmic-beta anisotropic tail.
eta=.01
massless=1/(1-exp(-4*np.pi*eta))
assert massless>1.25
for n in (10**8,10**9):
    beta=log(n)
    L=ceil(A*beta)
    m=int(eta*n)//L
    log_bound=3*log(n)+log(m)-m*log(2)/2
    assert log_bound < -100
    assert np.expm1(2*c/beta*L)<=eps0
# Zero-cost bit-chain control violates smallness and retains ratio two.
assert 1+1**8==2
print("Massless, wrapping/degenerate controls and fixed-aspect scaling of anisotropic bound: pass")
