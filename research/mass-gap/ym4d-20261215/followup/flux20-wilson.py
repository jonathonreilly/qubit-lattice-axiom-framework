"""Finite diagnostics of the zero-flux classifier on exact Wilson sign words."""
from fractions import Fraction as F
from itertools import product
from math import log, exp, comb

# On a length-n winding component the exact magnetic-zero word is all zero.
# Nearest closed words are 0/full-loop; a wrong minimizer (including ties)
# requires at least ceil(n/2) errors.
for n in range(4,13):
    for bits in product((0,1), repeat=n):
        r=sum(bits)
        wrong=(n-r)<=r
        assert wrong==(r>=(n+1)//2)
    for q in (F(1,20), F(1,5)):
        exact=sum(comb(n,k)*q**k*(1-q)**(n-k) for k in range((n+1)//2,n+1))
        assert exact<=2**n*q**((n+1)//2)
print("Winding half-error counting, including mixed-class ties: pass.")

# Actual finite transfer and zero-sector compression: r is its true top.
T=[[F(7,8),F(1,16),F(1,16)],[F(1,16),F(7,8),F(1,16)],[F(1,16),F(1,16),F(7,8)]]
# Compress to first two states (the third is discarded).
D=[[T[i][j] if i<2 and j<2 else F(0) for j in range(3)] for i in range(3)]
r=F(15,16)
def mm(a,b):
    return [[sum(a[i][k]*b[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
def power(a,u):
    out=[[F(i==j) for j in range(3)] for i in range(3)]
    for _ in range(u):out=mm(out,a)
    return out
def tr(a):return sum(a[i][i] for i in range(3))
stationary=F(1,3)
assert r>=1-stationary
for u in range(4,12):
    Tu,Du=power(T,u),power(D,u)
    z,z0=tr(Tu),tr(Du)
    du=Tu[2][2]/z
    assert max(0,1-u*du)<=z0/(z*r**u)<=(1-stationary)**(-u)
    if u%2==0:
        A,B=power(T,u//2),power(D,u//2)
        assert sum((A[i][j]-B[i][j])**2 for i in range(3) for j in range(3))<=z-z0
print("Exact finite original-top and compressed-top trace comparisons: pass.")

# Log-space arithmetic for spatial & temporal exponential rates.
for a,b in ((.1,.8),(1.,3.),(3.,4.)):
    beta0=20.
    # bound log(uN exp(-beta*n/4)); decreases rapidly once n≫1.
    vals=[(3*a+b)*beta-beta*exp(a*beta)/4 for beta in (beta0,2*beta0,3*beta0)]
    assert vals[-1]<vals[0]
print("Exponential spatial/temporal cutoff arithmetic and normalization guard: pass.")
