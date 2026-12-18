"""Finite diagnostics for CR61. Python 3 standard library, assertions enabled."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from math import exp, log, prod

# Construct each square from the links and form the signed curl Hessian.
sites = list(product(range(4), repeat=4))
V = len(sites)
edges = [(v, a) for v in sites for a in range(4)]
def add(v, a):
    return tuple((x + (i == a)) % 4 for i, x in enumerate(v))
def link(v, a):
    return (-1)**v[0] if a == 1 else 1
f = {e: link(*e) if e[1] == 1 else 0 for e in edges}
H = defaultdict(lambda: defaultdict(int))
neg = 0
for v in sites:
    for a, b in combinations(range(4), 2):
        row = {(v,a):1, (add(v,a),b):1, (add(v,b),a):-1, (v,b):-1}
        sign = prod(link(*e) for e in row)
        neg += sign < 0
        assert sign == (-1 if (a,b) == (0,1) else 1)
        for e, i in row.items():
            for h, j in row.items():
                H[e][h] += sign*i*j
def hessian(z):
    return {e:sum(t*z[h] for h,t in row.items()) for e,row in H.items()}
assert neg == V
assert hessian(f) == {e:-4*f[e] for e in edges}
assert all(H[e][e] == (2 if e[1] < 2 else 6) for e in edges)
assert all(len(row) == 19 for row in H.values())
print("4^4 vertices, negative faces, signed eigenvalue:", V, neg, -4)
# Single-link schedules, one balanced, the other unbalanced.
for unequal in (False, True):
    wt = {e: 1 + unequal*(e[0][0] % 2) for e in edges}
    p = {e: Q(i, sum(wt.values())) for e,i in wt.items()}
    z = dict(f)
    for j in range(1, 6):
        h = hessian(z)
        z = {e:z[e]-p[e]*h[e]/H[e][e] for e in edges}
        gain = sum(f[e]*z[e] for e in edges)/V
        if j % 2:
            lower = (1+2*min(p.values()))**j
            assert gain >= lower and (gain == lower) != unequal
    print("unbalanced", unequal, "fifth power gain / lower:", "%.9f"%float(gain), "%.9f"%float(lower))

# Exact stationary bit chains. Compare sums and alternating sums after hiding
# every other row. Hiding adjacent rows instead can destroy the identity.
p, r = Q(1,19), Q(3,4)
mu = (1-p,p)
def trans(x,y):
    return r*(x==y)+(1-r)*mu[y]
n = 6
words = list(product(range(2), repeat=n))
law = {x:mu[x[0]]*prod(trans(u,v) for u,v in zip(x,x[1:])) for x in words}
assert sum(law.values()) == 1
def average(val):
    return sum(law[x]*val[x] for x in words)
def project(val, keep):
    totals, weights = defaultdict(int), defaultdict(int)
    keys = {x:tuple(x[j] for j in keep) for x in words}
    for x in words:
        totals[keys[x]] += law[x]*val[x]
        weights[keys[x]] += law[x]
    return {x:totals[keys[x]]/weights[keys[x]] for x in words}
def residual(val, keep):
    center = project(val,keep)
    return average({x:(val[x]-center[x])**2 for x in words})
marks = [{x:sum((t**j)*(u-p) for j,u in enumerate(x)) for x in words} for t in (1,-1)]
for t, val in zip((1,-1),marks):
    exact = average({x:val[x]**2 for x in words})
    geometric = p*(1-p)*(n+2*sum((n-d)*(t*r)**d for d in range(1,n)))
    assert exact == geometric
keeps = [range(0,n,2),range(1,n,2)]
for keep in keeps:
    assert residual(marks[0],keep) == residual(marks[1],keep)
bad_keep = (0,1,4,5)
assert residual(marks[0],bad_keep) != residual(marks[1],bad_keep)
print("bit bridge equality, adjacent-row failure, asymptotic ceiling:", ((1-r)/(1+r))**2)
# For a pair law the posterior variance paid by resampling the center
# depends on the two neighbors. Recoverability need not match one-step decay.
def chain_ceiling(y):
    return ((1-y)/(1+y))**2
for j in (2,8,32):
    print("j, fixed/vanishing rate ceilings:",j,"%.8f"%chain_ceiling(exp(-1)),"%.8f"%chain_ceiling(exp(-1/j)))

# Finite-difference check of the ascent formula, independent of its use as a bound.
rho = .91
def normalize(g):
    d = average(g)
    return {x:t/d for x,t in g.items()}
def ent(g):
    return average({x:t*log(t) for x,t in g.items()})
def objective(g):
    return sum(ent(project(g,k)) for k in keeps)/2 - rho*ent(g)
g = normalize({x:exp(.4*float(marks[0][x])+.3*x[0]*x[1]) for x in words})
inc = []
for _ in range(5):
    q1,q2 = [project(g,k) for k in keeps]
    b = normalize({x:exp((log(q1[x])+log(q2[x]))/(2*rho)) for x in words})
    kl = average({x:g[x]*log(g[x]/b[x]) for x in words})
    inc.append(objective(b)-objective(g)-rho*kl)
    g = b
assert min(inc)>-1e-12
print("minimum entropy ascent slack: %.9f"%min(inc))

# Conditioned decoding on a simple cycle for four elementary moves.
# At eight vertices two non-reversing paths have a common endpoint pair.
def paths(size):
    mid = defaultdict(set)
    for x in range(size):
        for sign in (1,-1):
            path = tuple((x+sign*j)%size for j in range(5))
            mid[x,path[-1]].add(path[2])
    return sum(len(z)>1 for z in mid.values())
assert paths(10)==0 and paths(8)==8
print("ambiguous ordered endpoints on cycles of 10 / 8 vertices:",paths(10), paths(8))

# Exact two-arm error for the unperturbed birth-death walk in section 6.
t = Q(1,100)
K = 13
q = [Q(0)]+[t**i for i in range(1,K+1)]
mass = [Q(1)]
for i in range(1,K+1):
    mass.append(mass[-1]*(1-q[i-1])/q[i])
for h in (2,4,6):
    hit = [Q(i==h) for i in range(K+1)]
    for _ in range(h):
        hit = [q[i]*hit[i-1]+(1-q[i])*hit[min(K,i+1)] for i in range(K+1)]
    fp = sum(mass[i]*hit[i]**2 for i in range(1,K+1))
    assert fp <= 4**h*sum(t**(s*s) for s in range(1,h+1))
    assert 1-hit[0]**2 <= 2*h*t
    print("half-step arm length and relative error:", h, "%.8f"%float(fp+1-hit[0]**2))
