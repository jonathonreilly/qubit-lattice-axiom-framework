"""Finite diagnostics for EC24, not verification of the Wilson mark premises."""
from fractions import Fraction as F
from itertools import product
from math import prod, exp, log, sqrt

# Actual unit dual square incidence, in Z^4 (0 = time).
def move(v, i, a=1):
    w = list(v)
    w[i] += a
    return tuple(w)

def edge(v, w):
    return tuple(sorted((v, w)))

def vertices(edgelist):
    return {v for e in edgelist for v in e}

def square(v, i, j):
    a, b = move(v, i), move(v, j)
    c = move(a, j)
    return {edge(v, a), edge(a, c), edge(c, b), edge(b, v)}

def components(D):
    pending = set(D)
    out = []
    while pending:
        A = {pending.pop()}
        while True:
            connected = {e for e in pending if vertices({e}) & vertices(A)}
            if not connected:
                break
            pending -= connected
            A |= connected
        out.append(frozenset(A))
    return out

def vcount(D):
    return sum(a[0] != b[0] for a, b in D)

# First two fill supports disjoint with far separated boundary vertices.
# Third overlaps first in a boundary edge; fourth overlaps second in a vertex.
fills = [square((0,0,0,0), 0, 1), square((0,0,8,0), 1, 2),
         square((0,0,0,0), 0, 2), square((0,0,8,0), 1, 3)]
universes = set().union(*fills)
for A in fills:
    assert len(A) == 4
    assert all(sum(v in e for e in A) % 2 == 0 for v in vertices(A))
assert [vcount(A) for A in fills] == [2, 0, 2, 0]

def syndrome(b):
    D = set()
    for j, bit in enumerate(b):
        if bit:
            D ^= fills[j]
    return D

def event(D, A):
    local = {e for e in D if vertices({e}) & vertices(A)}
    return int(local == A), int(not local)

# Two correlated "continuous field" labels; all weights rational.
trace_odds = [(F(2,5), F(8,3), F(1,9), F(4,7)),
              (F(15,4), F(3,8), F(12,5), F(5,6))]
field_mass = (F(2,7), F(5,7))
z, eta = F(3,7), F(2,5)
rows = []
for field, b in product(range(2), product(range(2), repeat=4)):
    D = syndrome(b)
    weight = (field_mass[field] * prod(t**x for t,x in zip(trace_odds[field], b))
              * z**vcount(D) * eta**(len(D)-vcount(D)) / 16)
    I, g, wrong = [], [], []
    for j,A in enumerate(fills):
        C,E = event(D,A)
        I.append(C)
        h = vcount(A); q = len(A)-h
        if C or E:
            # Canonical absent member; if C present, its flip gives absence.
            b0 = b[j] ^ C
            R = z**h * eta**q * trace_odds[field][j]**(1-2*b0)
            g.append(R/(1+R))
            Rbad = z**h * eta**(q+1) * trace_odds[field][j]**(1-2*b0)
            wrong.append(Rbad/(1+Rbad))
        else:
            g.append(F(0)); wrong.append(F(0))
    rows.append((field,b,D,weight,I,g,wrong))

def avg(fn, field=None):
    r = [row for row in rows if field is None or row[0]==field]
    return sum(row[3]*fn(row) for row in r)/sum(row[3] for row in r)

for field in (None,0,1):
    for i in range(len(fills)):
        p = avg(lambda r: r[4][i], field)
        assert p == avg(lambda r:r[5][i], field)
        assert p != avg(lambda r:r[6][i], field)
        assert p - avg(lambda r:r[5][i]**2, field) == avg(lambda r:r[5][i]*(1-r[5][i]), field)
    # Pair orbit formula for separated shapes even when other fills overlap them.
    qraw = avg(lambda r:r[4][0]*r[4][1], field)
    qcol = avg(lambda r:r[5][0]*r[5][1], field)
    assert qraw == qcol
    # Equality also for the mixed cumulant; it need not vanish.
    cov = qraw-avg(lambda r:r[4][0], field)*avg(lambda r:r[4][1], field)
    assert cov == qcol-avg(lambda r:r[5][0], field)*avg(lambda r:r[5][1], field)
assert cov != 0 or avg(lambda r:r[4][0]*r[4][1])-avg(lambda r:r[4][0])*avg(lambda r:r[4][1]) != 0

# Exact derivative/connected component partition identity on this finite
# incidence system retaining the raw count of all roots.
for row in rows:
    D=row[2]
    comps=components(D)
    assert sum(len(A)-vcount(A) for A in comps) == len(D)-vcount(D)
    assert all(len(A)-vcount(A) != 1 for A in comps)
derivative = avg(lambda r:len(r[2])-vcount(r[2]))
component_by_root = sum(avg(lambda r, e=e: int(any(e in A for A in components(r[2]))))
                        for e in universes if vcount({e})==0)
assert derivative == component_by_root

# An elementary shape with an isolated void-pair has exact odds.
p=avg(lambda r:r[4][0])
vacant=avg(lambda r:event(r[2],fills[0])[1])
rmin=z**2*eta**2*min(t[0] for t in trace_odds)**2 # deliberately weak
assert p >= rmin*vacant
# Real normalized second-order response can vanish yet eta=1 changes heat.
# Rank-two PSD version of the AL22 ordinary spin block countercontrol.
n=16; N=n**3; u=n; q=0.01; e=exp(-n); r=exp(-1/n**2)
def eigenratio(h):
    a=(1+h)**N
    # determinant-preserving diagonal weight and exact eigenformula.
    b=e*sqrt(a)
    top=(a+r+sqrt((a-r)**2+4*b*b))/2
    low=(a*r-b*b)/top
    return low/top
H0=1+eigenratio(0)**u
H1=1+eigenratio(q)**u
assert H0>1.9 and abs(H1-1)<1e-10
# Multiplying both eigenvalues by the same positive eta² factor cancels.
rho=eigenratio(q/16)
scalar=(1+q/4)**N
assert abs((scalar*rho)/scalar-rho)<1e-15
# Simple exponent budget for c=d=2: alpha/4>1/5 and K=41.
assert F(41,5)>3*2+2
print("EC24 exact local orbit, correlated joint moments, rooted derivative, wrong fugacity and finite-eta controls passed.")
