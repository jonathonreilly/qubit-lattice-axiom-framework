"""Finite self-check of MC114. Python standard library. No field samples."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import exp, fsum, log

def kl(p, q):
    return fsum(float(v) * log(float(v / q[x])) for x, v in p.items() if v)

def project(p, indices):
    r = defaultdict(F)
    for path, weight in p.items():
        r[tuple(path[i] for i in indices)] += weight
    return dict(r)

def normalize(p):
    z = sum(p.values())
    return {x: v / z for x, v in p.items()}

def transition(x, y, rates):
    u, v = rates
    return ((1-u, u), (v, 1-v))[x][y]

def open_path(path, rates):
    u, v = rates
    ans = (v, u)[path[0]] / (u+v)
    for x, y in zip(path, path[1:]):
        ans *= transition(x, y, rates)
    return ans

def closed_path(path, rates):
    ans = F(1)
    for x, y in zip(path, path[1:]+path[:1]):
        ans *= transition(x, y, rates)
    return ans

def gluing():
    n = 5
    ref = (F(1,5), F(1,3))
    target = ((F(1,7), F(1,4)), (F(1,3), F(1,8)))
    half = list(product(range(2), repeat=n+1))
    m = {x: open_path(x, ref) for x in half}
    q = {x: (2*open_path(x,target[0])+open_path(x,target[1]))/3 for x in half}
    ends = project(q, [0, n])
    nu, pi = project(q, [0]), project(m, [0])
    independent = {(a,b): nu[a,]*nu[b,] for a,b in ends}
    info = kl(ends, independent)
    assert info > 1e-4 and nu == project(q, [n])
    # Enumerate the ordinary and the glued circuits independently.
    w = {}
    unnormalized = {}
    for x in product(range(2), repeat=2*n):
        forward = x[:n+1]
        backward = (x[0],)+x[:n-1:-1]
        w[x] = q[forward]*q[backward]/ends[x[0],x[n]]
        unnormalized[x] = closed_path(x, ref)
    circle = normalize(unnormalized)
    assert sum(w.values()) == 1 and project(w, range(n+1)) == q
    z = sum(unnormalized.values())
    assert z == 1+(1-sum(ref))**(2*n)
    # Endpoint factors are included by subtracting D(nu||pi).
    cost = 2*(kl(q,m)-kl(nu,pi))+log(float(z))
    full = kl(w, circle)
    assert abs(full - (cost-info)) < 2e-14
    assert abs(full - cost) > 1e-4  # double charging the shared ends
    incurred = 0.0
    for i in range(1, n):
        before, after = (0,i), (0,i,i+1)
        qz, pz = project(q,before), project(circle,before)
        qb, pb = project(q,after), project(circle,after)
        prior = {x: pb[x]*qz[x[:2]]/pz[x[:2]] for x in pb}
        reduced = kl(qb,prior)
        assert abs(reduced - (kl(qb,pb)-kl(qz,pz))) < 2e-14
        tv = sum(abs(qb[x]-prior[x]) for x in qb)/2
        assert 2*float(tv)**2 <= reduced + 2e-14
        incurred += reduced
    assert incurred <= full + 2e-14
    print(f"glued KL {full:.10g}, shared endpoint information {info:.10g}")
    print(f"sum of reduced block costs {incurred:.10g}")

def selectors():
    # Uniform color phase. A second independent fresh coordinate can split
    # an atom. Its acceptance threshold must apply within each color cell.
    for k in (2,5,13):
        phase = (F(1),)+(F(0),)*(k-1)
        p = (F(1,k),)*k
        target = {i: phase[i] for i in range(k)}
        assert abs(kl(target,dict(enumerate(p)))-log(k)) < 1e-14
        # Enumerate deterministic selectors on the colors alone.
        best = max(sum(bits)*F(1,k) for bits in product((0,1), repeat=k)
                   if bits[0] and sum(bits)==bits[0])
        assert best == F(1,k)
    # Density r with cap 1/p*, piecewise constant. Split by an independent
    # continuous coordinate u in each cell. Conditional Bernoulli response
    # varies by at most 1/N inside the cell, regardless of weight.
    for n in (4,12,36):
        accept = [F(i+1,n+1) for i in range(n)]
        mass = sum(accept)/n
        weighted = sum(h*F(2*i+1,2*n) for i,h in enumerate(accept))/n/mass
        purified = sum(h*(i+h/2)/n for i,h in enumerate(accept))/n/mass
        assert mass == F(1,2) and 0 < weighted-purified <= F(1,n)
    # For the same chain, fresh visible coordinates are independent of the
    # rows, whereas selecting a sign at time zero biases an interior sign.
    for s in (8,16,32,64):
        r = 1-F(1,s**2)
        a = s//4
        z = 1+r**a
        assert z > F(19,10)
        opposite_bias = r**(s//2)/(1+r**s)
        assert opposite_bias > F(49,100)
    print("color cost, cell subdivision, visible and hidden controls passed")

def clipping_and_boundary():
    # Rational two-state marginals, checked using binary KL in nats.
    cases = set()
    for i in range(1,32):
        for j in range(33):
            p = (F(i,32), F(32-i,32))
            q = (F(j,32), F(32-j,32))
            a = kl(dict(enumerate(q)), dict(enumerate(p)))
            for e in (0.05,0.15,0.25,0.375):
                entropy = -e*log(e)-(1-e)*log(1-e)
                cap = exp((a+entropy)/(1-e))
                f = [float(y/x) for x,y in zip(p,q)]
                g = [min(v/e,cap) for v in f]
                high = sum(float(x) for v,x in zip(f,q) if v>=e*cap)
                cases.add(high>=1-e)
                norm = fsum(float(x)*y for x,y in zip(p,g))
                assert norm>=1-1e-12
                assert all(v/norm<=min(u/e,cap)+1e-12 for v,u in zip(g,f))
    assert cases == {True,False}
    # One-dimensional conditional independence control. A product density
    # of two outer records is projected onto a smaller common boundary.
    # An interior tilt tests failure if exterior measurability is dropped.
    rates = (F(1,4), F(1,6))
    total = {x:open_path(x,rates) for x in product((0,1),repeat=7)}
    boundary = (1,5)
    inside = (2,3,4)
    base = project(total,boundary)
    def compare(r):
        target = normalize({x:v*r(x) for x,v in total.items()})
        tilted = project(target,boundary)
        projected = {x:v*tilted[x[1],x[5]]/base[x[1],x[5]] for x,v in total.items()}
        return project(target,inside)==project(projected,inside)
    assert compare(lambda x: 1+3*x[0]*x[6])
    assert not compare(lambda x: 1+3*x[3])
    # S=m^11 and A=m^12 illustrate the stronger additive regime even at
    # a budget larger than the sufficient heat allowance.
    for m in (4,8,16,32):
        a = m**12
        count = m**10
        rho = 1/(count*(1+a)**0.5)
        entropy = -rho*log(rho)-(1-rho)*log(1-rho)
        assert (rho*a + entropy)/(1-rho) < 2/m**4
        assert 1/(count*rho**0.5) < 2/m**2
    print("both clipping branches, boundary projection, interior failure and additive cost passed")

if __name__ == "__main__":
    gluing()
    selectors()
    clipping_and_boundary()
