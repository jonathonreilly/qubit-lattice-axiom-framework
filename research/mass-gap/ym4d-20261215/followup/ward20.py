"""Finite diagnostics for W20; not a proof of the Wilson analytic inputs."""
from fractions import Fraction as F
from itertools import product, combinations, permutations
import math

# Deterministic dense packing tail accounting.
shell = lambda a: (2*a+1)**3 - (2*a-1)**3
for a in range(1, 30):
    assert shell(a) == 24*a*a+2
for k in (3, 5, 11):
    for q in (k+3, k+4):
        finite = sum((F(shell(a), a**q) for a in range(1,101)), F(0))
        # Independently: 24a^2+2 <= 26a^2, integral tail of a^(2-q).
        majorant = 26*(1+F(1,q-3))
        assert finite + F(26,q-3)*F(100)**(3-q) <= majorant
print("Dense 3D shell majorants and summable differentiated-packet tails passed.")

# In a radial test the prefix generator acts by a single commutator on the
# whole weighted color vector (SU(2) imaginary quaternions => cross product).
def dot(x,y): return sum(a*b for a,b in zip(x,y))
def cross(x,y):
    a,b,c=x; d,e,f=y
    return (b*f-c*e,c*d-a*f,a*e-b*d)
vectors = [(1,2,3),(-3,4,2),(2,5,-2)]
weighted = [sum(a*v[i] for a,v in zip((2,-1,4),vectors)) for i in range(3)]
generator=(F(3,7),F(-2,3),F(8,5))
whole = cross(generator, weighted)
per_face=tuple(sum(a*cross(generator,v)[i] for a,v in zip((2,-1,4),vectors)) for i in range(3))
assert whole==per_face and dot(whole, weighted)==0
print("Exact common-prefix radial commutator cancellation passed.")

# Correlated finite stationary field on three coordinates, stochastic
# readout conditional on field, actual reversible positive transfer.
bits = list(product((0,1),repeat=3))
weights = [10+(1 if x[0]==x[1] else -1)+(1 if x[1]==x[2] else -1)
           for x in bits]
pi = [F(w,sum(weights)) for w in weights]
n=len(bits)
def noise(x,a):
    return math.prod(F(3,4) if xi==ai else F(1,4) for xi,ai in zip(x,a))
Q=[[noise(x,a) for a in bits] for x in bits]
assert all(sum(row)==1 for row in Q)
p=[sum(pi[x]*Q[x][a] for x in range(n)) for a in range(n)]
assert sum(p)==1
rho=F(7,8)
R=[[rho*(x==y)+(1-rho)*pi[y] for y in range(n)] for x in range(n)]
assert all(sum(row)==1 for row in R)
assert all(pi[x]*R[x][y]==pi[y]*R[y][x] for x in range(n) for y in range(n))
J=[[sum(pi[x]*Q[x][a]*R[x][y]*Q[y][b]
        for x in range(n) for y in range(n)) for b in range(n)] for a in range(n)]
assert [sum(row) for row in J]==p
assert [sum(J[a][b] for a in range(n)) for b in range(n)]==p
chi=sum(J[a][b]**2/(p[a]*p[b]) for a in range(n) for b in range(n))
heat=1+(n-1)*rho**2  # exact nonvacuum spectrum of the stationary R.
assert chi<=heat
H=lambda probs:-sum(float(q)*math.log(float(q)) for q in probs if q)
I=2*H(p)-H([J[a][b] for a in range(n) for b in range(n)])
assert 0<I<=math.log(float(chi))+1e-13
# Conditional bit-law discrepancy and actual one-array martingales.
def cond(i, a):
    eligible=[b for b in range(n) if bits[b][:i]==bits[a][:i]]
    return sum(p[b]*bits[b][i] for b in eligible)/sum(p[b] for b in eligible)
V=[[F(bits[a][i])-cond(i,a) for a in range(n)] for i in range(3)]
S=[sum(p[a]*V[i][a]**2 for a in range(n)) for i in range(3)]
assert all(F(3,16)<=s<=F(1,4) for s in S)
assert all(sum(p[a]*V[i][a]*V[j][a] for a in range(n)) ==
           (S[i] if i==j else 0) for i in range(3) for j in range(3))
C=[[sum(Q[x][a]*V[i][a] for a in range(n)) for x in range(n)] for i in range(3)]
for i in range(3):
    mean=sum(p[a]*bits[a][i] for a in range(n))
    residual=[cond(i,a)-mean for a in range(n)]
    e=[sum(Q[x][a]*residual[a] for a in range(n)) for x in range(n)]
    expected=[F(1,4)+F(1,2)*bits[x][i]-mean-e[x] for x in range(n)]
    assert C[i]==expected
    assert sum(pi[x]*C[i][x] for x in range(n))==0
    norm=sum(pi[x]*C[i][x]**2 for x in range(n))
    df=norm-sum(pi[x]*C[i][x]*R[x][y]*C[i][y] for x in range(n) for y in range(n))
    assert df==(1-rho)*norm
    assert norm>0
# Unnormalized Gram comparison diag(sigma^2)-<Cv_i,Cv_j> >=0.
G=[[(S[i] if i==j else 0)-sum(pi[x]*C[i][x]*C[j][x] for x in range(n))
    for j in range(3)] for i in range(3)]
def det(a):
    n=len(a)
    return sum((-1)**sum(p[i]>p[j] for i in range(n) for j in range(i+1,n))
               *math.prod(a[i][p[i]] for i in range(n)) for p in permutations(range(n)))
for size in (1,2,3):
    for idx in combinations(range(3),size):
        assert det([[G[i][j] for j in idx] for i in idx]) >=0
# Bessel on all neutral slow directions.
assert sum(sum(pi[x]*C[i][x]**2 for x in range(n))/S[i] for i in range(3))<=n-1
J_ind=[[p[a]*p[b] for b in range(n)] for a in range(n)]
assert sum(J_ind[a][b]**2/(p[a]*p[b]) for a in range(n) for b in range(n))==1
assert all(sum(J_ind[a][b]*bits[a][i]*bits[b][i] for a in range(n) for b in range(n))
    ==sum(p[a]*bits[a][i] for a in range(n))**2 for i in range(3))
print("Actual correlated finite stationary transfer, noisy bits, HS and martingale contraction passed.")
print("Independent-field control: collision heat proxy exactly one, mutual information zero.")

# Explicit massless oscillator control. On the positive momentum box
# 1..L/(16m) all energies <= 2*pi*sqrt(3)/(16m). At u=m the
# even-occupation product yields a fixed log contribution per mode.
for L,m in ((128,4),(512,8),(1024,8)):
    nmax=L//(16*m)
    u=m
    omegas=[2*math.pi*math.sqrt(sum(j*j for j in k))/L
            for k in product(range(1,nmax+1),repeat=3)]
    log_heat=sum(-math.log1p(-math.exp(-2*u*w)) for w in omegas)
    price=-math.log1p(-math.exp(-4*math.pi*math.sqrt(3)/16))
    assert len(omegas)==nmax**3 and log_heat>=price*len(omegas)-1e-11
    assert 2*math.pi*math.sqrt(3)/L <= 2*math.pi*math.sqrt(3)/(16*m)
print("Massless independent oscillator control has extensive short-time log heat.")
