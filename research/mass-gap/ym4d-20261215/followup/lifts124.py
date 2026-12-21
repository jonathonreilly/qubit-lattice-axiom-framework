"""TL124. Finite controls for the KL comparison and the price. No Wilson quadrature."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import exp, log, log1p, sqrt

bits = range(2)
def rel(a, b):
    return sum(float(x) * log(float(x/b[k])) for k, x in a.items() if x)

def chi(a, b):
    return sum(float(x)**2 / float(b[k]) for k, x in a.items())

def path_law(n, flip):
    # Each parity subsequence is a stationary independent binary Markov chain.
    law = {x: F(1,4) for x in product(bits, repeat=2)}
    for _ in range(n-2):
        law = {x+(z,): p*(flip if z != x[-2] else 1-flip)
               for x,p in law.items() for z in bits}
    assert sum(law.values()) == 1
    return law

def compare(depth, gap, width):
    # Stationary, explicitly non-Markov extension. Biased rank-two reference.
    a, stay = F(1,9), F(1,3)
    pi = (1-a, a)
    l = [sqrt(0.5/float(u)) for u in pi]
    phi = [-sqrt(float(a/(1-a))), sqrt(float((1-a)/a))]
    def k(x,y,j):
        return stay**j * (x==y) + (1-stay**j) * pi[y]
    flip = F(2,5)
    ds = sum(float((flip if z!=x else 1-flip)/4) *
             log(float((flip if z!=x else 1-flip)/k(y,z,1)))
             for x,y,z in product(bits,repeat=3))
    # The conditional KL is ds once both previous bits have been revealed.
    start = depth-1+gap
    path = path_law(start+width+1,flip)
    joint, past, slab, pair = (defaultdict(F) for _ in range(4))
    for u,v in path.items():
        # A noninvertible channel from a long past.
        t = sum(u[:depth]) % 3
        y = u[start:]
        joint[t,y] += v
        past[t] += v
        slab[y] += v
        pair[t,y[0]] += v
    info = rel(joint, {(t,y):p*q for t,p in past.items() for y,q in slab.items()})
    root = path_law(depth,flip)
    b = defaultdict(F)
    for u,v in root.items():
        b[sum(u)%3,u[-1]] += 2*v
    q = {(t,y):sum(float(pi[x]*b[t,x]*k(x,y,gap))*l[x]*l[y] for x in bits)
         for t in past for y in bits}
    prod = {(t,y):p/2 for t,p in past.items() for y in bits}
    jcost, kl, collision = rel(pair,prod), rel(pair,q), chi(q,prod)
    # Independent eigenfunction expansion of the columns.
    def weight(f):
        return sum(sum(float(b[t,x]/2)*f[x]/l[x] for x in bits)**2 /
                   float(past[t]) for t in past)
    check = weight([1.,1.])+float(stay**(2*gap))*weight(phi)
    eps = 2e-12
    assert abs(collision-check)<eps and sum(q.values())<=1+eps
    assert weight(phi)<=1+eps and kl<=gap*ds+eps
    assert jcost<=2*kl+log(collision)+eps
    assert info-jcost<=width*ds+eps
    assert info<=(2*gap+width)*ds+log1p(float(stay**(2*gap)))+eps
    return info, jcost, ds

def rare():
    for p in (F(1,2), F(1,10**18)):
        # Exact visible vs independent predictions of the same unit eigenfunction.
        v = {0:1-p, 1:p}
        norm2 = p*(1-p)
        for seen in (False,True):
            by = defaultdict(F)
            for x,y in product(bits,repeat=2):
                by[x if seen else y] += v[x]*v[y]*(x-p)
            h = sum(by[z]**2/v[z] for z in bits)/norm2
            assert h == int(seen)
        assert sum(v[x]*(x-p)*x for x in bits)**2/norm2 == norm2

def prices(S):
    # C=1. Use physical time units for these finite price controls.
    d = log(S)/2
    # N independent mass-one binary levels and ceil(log S) slow spectators.
    def g(t):
        return S**3*log1p(exp(-2*t)) + (1+int(log(S)))*log1p(exp(-2*t/S**2))
    q, u = 0., d
    while u<S/64:
        v = min(2*u,S/64)
        q += g(u)/int(S/(64*v))**2
        u = v
    # Each positive momentum index in [1,S/(12 log S)]^3 has energy <=1/log S.
    massless = int(S/(12*log(S)))**3 * log1p(exp(-1.))
    return g(d)/S**2, q/S, g(S/4), massless/S**2

if __name__ == "__main__":
    rare()
    outputs = [compare(n,j,w) for n in (2,5,8) for j in (1,2,3) for w in (0,2)]
    assert any(i-r>1e-5 for i,r,_ in outputs)
    print("Maximum conditional slab information", max(i-r for i,r,_ in outputs))
    print("log2 S, early/S^2, ladder/S, late log heat, massless lower/S^2")
    for power in (20,32,44,56):
        print(power, *(f"{u:.8g}" for u in prices(2**power)))
