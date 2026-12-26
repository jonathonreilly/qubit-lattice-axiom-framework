"""Checks for LP206b. Pure Python 3. Identities on finite positive models."""
from itertools import product
from math import exp, fsum, log, prod, sqrt
from random import Random

def close(a, b):
    assert abs(a-b) <= 2e-10*max(1, abs(a), abs(b)), (a,b)

def weighted_check():
    states = list(product(range(2), repeat=5))
    rng = Random(123)
    v = [[rng.random()**4+.0003 for j in range(9)] for x in states]
    K = [[sum(a*b for a,b in zip(x,y)) for y in v] for x in v]
    # The short path uses the diagonal. Long paths use the Schur square.
    Z = sum(K[i][i] for i in range(len(states)))
    W = sum(a*a for row in K for a in row)
    d = 2*log(Z)-log(W)
    def joint(pin):
        ids = [i for i,x in enumerate(states) if x[:len(pin)]==pin]
        cells = [[i for i in ids if states[i][len(pin)]==u] for u in (0,1)]
        P = [sum(K[i][j]**2 for i in a for j in b) for a in cells for b in cells]
        return [x/sum(P) for x in P]
    def pair_mean(P):
        opts = [(u,v,p) for (u,v),p in zip(product((0,1),repeat=2),P)]
        z = sum(p*q*(1-(u-x)*(v-y)/2)
                for u,v,p in opts for x,y,q in opts)
        cov = P[0]-(P[0]+P[1])**2
        close(z,1-cov)
        return z
    samples = []
    for i,x in enumerate(states):
        joints = [joint(x[:j]) for j in range(len(x))]
        g = [sqrt(P[0])+sqrt(P[3]) for P in joints]
        z = [pair_mean(P) for P in joints]
        c = [1-u for u in z]
        assert all(-1e-12<=u<=.25 for u in c)
        w = K[i][i]/Z
        r = prod(sqrt(P[3*a])/b for P,b,a in zip(joints,g,x))
        close(r, w*exp(d/2)/prod(g))
        samples.append((w,r,sum(c),prod(z)))
    close(sum(y for _,y,_,_ in samples),1)
    F = -log(sum(w*exp(-s) for w,_,s,_ in samples))
    F1 = -log(sum(w*m for w,_,_,m in samples))
    assert 0 < F < F1 < F*4/3
    assert sum(w for w,_,s,_ in samples if s<=2*F+log(2)) >= exp(-F)/2
    t = .73
    fr = -log(sum(w*exp(-t*s) for w,_,s,_ in samples))
    xi = [(w*exp(-t*s+fr),w,s) for w,_,s,_ in samples]
    close(fr,sum(p*(log(p/w)+t*s) for p,w,s in xi))

def forest_check():
    # One random vertex gauge per position on a 4-cycle, in Z/2.
    # The four differences are dependent, any three independent.
    rows = list(product((0,1),repeat=4))
    labels = [tuple(x[i]^x[(i+1)%4] for i in range(4)) for x in rows]
    assert len(set(labels))==8
    for k in range(4):
        assert len(set(x[:k]+x[k+1:] for x in labels))==8
    r = .75
    c = [(.22,.01), (.17,.03), (.2,.02), (.25,.01)]
    costs = [sum(a[j] for a,j in zip(c,z)) for z in labels]
    rhs = prod(((exp(-u/r)+exp(-v/r))/2)**r for u,v in c)
    alpha = sum((u+v)/2 for u,v in c)
    avg = fsum(exp(-s) for s in costs)/16
    assert avg <= rhs <= exp(-4*r*(1-exp(-1/(4*r)))*alpha)
    assert abs(avg-prod((exp(-u)+exp(-v))/2 for u,v in c))>1e-6
    # A common short row can make exponentially more low-cost histories.
    n = 256
    shared = (1+.75**n)/2
    private = .875**n
    assert shared>.49 and private<1e-14

weighted_check()
forest_check()
print("LP206b passed: path law, entropy tilt, products, spanning trees and independent-frame failures")
