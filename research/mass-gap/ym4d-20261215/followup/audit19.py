#!/usr/bin/env python3
"""Finite checks of A19.1--9, not a continuum proof. Python standard library only."""
from fractions import Fraction as F
from itertools import product, combinations
from math import exp, log, sqrt
from random import Random


def mul(a,b):
    return [[sum(x*y for x,y in zip(ar,bc)) for bc in zip(*b)] for ar in a]


def tr(a): return sum(a[i][i] for i in range(len(a)))


def eye(n): return [[int(i==j) for j in range(n)] for i in range(n)]


def matpower(a,p):
    out=eye(len(a))
    for _ in range(p): out=mul(out,a)
    return out


def diag(d): return [[x if i==j else 0 for j in range(len(d))] for i,x in enumerate(d)]


def gram(rows): return mul(rows,list(map(list,zip(*rows))))


def fold_control(K,M,U):
    P=len(K); n=len(U); raw=U
    for j in range(P): raw=mul(mul(raw,K[j]),M[(j+1)%P])
    z=tr(raw)  # U commutes M, so cyclic half weights collapse correctly
    assert z>0
    # A19.2 raised to 2P; cyclic powers of KM avoid square roots.
    right=1
    for j in range(P):
        for k in (j,(j+1)%P): right*=tr(matpower(mul(K[j],M[k]),P))
    assert z**(2*P)<=right
    return z

rng=Random(1900)
# Mixed, noncommuting, possibly rank deficient matrices; closing flat flip.
U=[[int(j==(i^1)) for j in range(4)] for i in range(4)]
checks=0
for P in (4,5,6):
    for case in range(8):
        K=[]; M=[]
        for j in range(P):
            if j==0: a=[[1]*4 for _ in range(4)]  # constant crossing (erased)
            else:
                raw=[[rng.randrange(1,6) for _ in range(3)] for _ in range(4)]
                a=gram(raw)
                a=[[a[i][k]+a[i^1][k^1] for k in range(4)] for i in range(4)]
            K.append(a)
            M.append(diag([rng.randrange(1,7)]*2+[rng.randrange(1,7)]*2))
            assert mul(a,U)==mul(U,a)
            assert mul(M[-1],U)==mul(U,M[-1])
        fold_control(K,M,U); fold_control(K,M,eye(4)); checks+=2
print("mixed positive-crossing matrix folds incl closing twist:",checks)
# Explicit invalid one-sided pairing: positive operators K_j and M_j don't commute.
K=[gram([[4],[1]]),gram([[1],[4]])]*2
M=[diag([1,16]),diag([16,1])]*2
z=fold_control(K,M,eye(2))
naive=1
for j in range(4): naive*=tr(matpower(mul(K[j],M[j]),4))
assert z**4>naive
print("one-sided layer-replacement inequality fails on rank-one alternating steps:",z)

# Exact expected marked-face counts. Each terminal branch uses a j_epsilon
# choice in every direction; crossing orientations use j, others j+epsilon.
periods=(4,5,4,5); V=1
for n in periods: V*=n
sites=list(product(*(range(n) for n in periods)))
ori=list(combinations(range(4),2))
patterns=[]
for i,_ in enumerate(ori):
    patterns.append({s for s in sites if (sum((a+1)*x for a,x in enumerate(s))+3*i)%11 in (0,1,3)})
nums=[0]*6; active=0; branches=0
for choices in product(*(tuple(product(range(n),(0,1))) for n in periods)):
    indicators=[]
    for i,o in enumerate(ori):
        source=tuple((j+(0 if axis in o else e))%periods[axis] for axis,(j,e) in enumerate(choices))
        b=int(source in patterns[i]); nums[i]+=b; indicators.append(b)
    active+=int(any(indicators)); branches+=1
assert branches==16*V
assert all(F(v,branches)==F(len(p),V) for v,p in zip(nums,patterns))
assert F(active,branches)<=F(sum(len(p) for p in patterns),V)
print("exact four-fold orientation expectations checked on",branches,"branches")
# Minimal connected closed supports of 3D dual graph have length >=4.
n=4; points=list(product(range(n),repeat=3))
neighbors={p:set() for p in points}
for p in points:
    for i in range(3):
        for e in (-1,1):
            q=list(p); q[i]=(q[i]+e)%n; neighbors[p].add(tuple(q))
assert all(len(a)==6 and p not in a for p,a in neighbors.items())
assert all(not (neighbors[p]&neighbors[q]) for p in points for q in neighbors[p])
print("spatial closed-dual-edge minimum cycle four (4^3 torus)")

for w in [0.0]+[exp(x/4) for x in range(-120,121)]:
    assert log(1+w)<=sqrt(w)+1e-12
for rho in (F(1,4),F(1,3),F(1,2)):
    for k in (4,6,13):
        assert sum(rho**s for s in range(k,k+100))<=rho**k/(1-rho)
print("fractional-moment log and geometric bounds checked")
# Cross entropy test on a four-face closed loop with code {0000,1111}.
# The actual Gibbs marginal is not assumed to agree with the reference law.
actual=((0.31,0.69),(0.08,0.92)); weights=(0.4,0.6)
Jsum=(0.9,-0.42)
H=0.; cross=0.; relative=0.; delta=0.
for p,a,j in zip(actual,weights,Jsum):
    r=(exp(j)/(exp(j)+exp(-j)), exp(-j)/(exp(j)+exp(-j)))
    H+=a*sum(-v*log(v) for v in p)
    cross+=a*sum(-v*log(t) for v,t in zip(p,r))
    relative+=a*sum(v*log(1+r[1-i]/r[i]) for i,v in enumerate(p))
    delta+=a*sum(abs(v-t) for v,t in zip(p,r))
assert H<cross and abs(cross-relative)<1e-12 and delta>0.1
print("actual != test law; conditional cross entropy dominates:",round(H,6),round(cross,6))
# Trivial sign record does not remove even massless oscillator heat.
eta=0.001; assert exp(-4*3.141592653589793*eta)>.9
print("massless neutral-even sign-trivial heat counterexample retained")
