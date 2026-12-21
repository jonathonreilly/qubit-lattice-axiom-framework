"""RR137. Finite channel and controls, no imported data."""
from fractions import Fraction as Q
from itertools import product
from math import sqrt, log, tanh, exp

bits = (-1, 1)
pairs = list(product(bits, repeat=2))

def affinity(p, q):
    return sum(sqrt(p[k]*q[k]) for k in pairs)

def channel():
    r, t, delta = Q(3, 4), Q(2, 3), Q(1, 500)
    G = {(a,b): (1+r*a*b)/4 for a,b in pairs}
    H = {k: Q(1,4) for k in pairs}
    F, approx = {}, {}
    for x,y in pairs:
        exact, sim = Q(), Q()
        for a,b in pairs:
            law = G[a,b]*(1+t*a*x)*(1+t*b*y)/4
            # Centered at each record. Integrating either coordinate
            # removes the perturbation, leaving the same local channels.
            cost = (x-t*a)*(y-t*b)/4
            assert abs(cost) <= 1
            exact += law*(1+delta*cost)
            sim += law
        F[x,y], approx[x,y] = exact, sim
        assert 1-delta <= exact/sim <= 1+delta
    assert F != approx and sum(F.values()) == sum(approx.values()) == 1
    for z in bits:
        assert sum(F[z,k] for k in bits) == sum(F[k,z] for k in bits) == Q(1,2)
    d = -log(1-float(delta))
    assert affinity(F,H) >= exp(-d)*affinity(approx,H)
    assert affinity(approx,H) >= affinity(G,H)
    assert sum(F[k]*log(F[k]/approx[k]) for k in pairs) <= 2*d*tanh(d)
    # Hidden bit and a symmetric positive two-state transfer.
    hidden = {(x,y): Q(x==y,2) for x,y in pairs}
    assert affinity(hidden,H) < .71 < .9 < affinity(H,H)
    for damp in (Q(1,100),Q(99,100)):
        row = {(x,y): (1+damp*x*y)**2/(4*(1+damp*damp)) for x,y in pairs}
        assert abs(affinity(row,H)-1/sqrt(1+damp*damp)) < 1.e-12
        assert (affinity(row,H) > .9) == (damp < Q(1,2))

if __name__ == "__main__":
    channel()
    assert Q(9,10) > 1-Q(324,3200)
    assert ((1-Q(1,500))*(1-Q(324,3200)))**2 > Q(4,5)
    print("RR137 channel, constants, relative entropy and sign controls passed")
