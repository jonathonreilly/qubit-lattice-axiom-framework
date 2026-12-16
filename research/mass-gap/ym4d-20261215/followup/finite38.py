"""FD38 finite diagnostics. No Monte Carlo or claim of a continuum theorem."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import exp, expm1, log1p, pi, sqrt

def slots():
    checks = 0
    killed = False
    for m in range(2, 8):
        for r in (2, 4, 6):
            counts = Counter(sum(b == 1 for b in Counter(x).values())
                             for x in product(range(m), repeat=r))
            for q in [Q(1, 5), Q(2, 3), Q(4, 5)]:
                actual = sum(v*q**b for b, v in counts.items()) / m**r
                assert actual <= (q + Q(r, m)/q)**r
                killed |= actual > q**r
                checks += 1
    assert killed
    print("slot inequalities", checks, "ignoring collisions rejected", killed)

def geometry():
    tested = 0
    broken = False
    for w, h, k, d0 in [(1, 1, 1, 0), (7, 3, 4, 0), (13, 17, 16, 51)]:
        d = d0 + k*h
        width = max(w, d)
        for s in [128*width, 128*width+1, 991*width]:
            for n in (1000*s, 3718*s+2):
                b = n//4 - ((n//4 - n//2) % 2)
                v = (n-2*b)//4
                assert 2*b + 4*v == n
                ts = range((n+5)//6, n//5+1, 4*s)
                slab_starts = []
                for t in ts:
                    l = t-v-d
                    assert 0 <= l <= b-2*d
                    x = t-s//2
                    for dt, dx in product([0,d], [0,w]):
                        assert 0 < t-dt-x-dx < n//2
                        assert -n//2 < t+dt-x-s-dx < 0
                        assert -n//2 < -t+dt-x-dx < 0
                        assert -n//2 < -t-dt-x-s-dx < 0
                    slab_starts.extend([x, t-width])
                    # If x stays fixed across the run, this later pair is misplaced.
                    broken |= t-(ts[0]-s//2)-s >= 0
                    tested += 1
                gaps = [j-i-width for i,j in zip(slab_starts,slab_starts[1:]+[slab_starts[0]+n//2])]
                assert min(gaps) >= s/3
                assert min(gaps)-s/4 > width
                assert k*h+s/16 < s/8
    assert broken
    print("placements", tested, "fixed spatial origin without drift rejected", broken)

def parseval():
    # Exact dyadic complex arithmetic, three-dimensional four-site torus.
    sites = list(product(range(4), repeat=3))
    block = list(product(range(2), repeat=3))
    def dot(x,y):
        return sum(u*v for u,v in zip(x,y))
    def mod2(z):
        return z.real**2+z.imag**2
    def field(x):
        u, v, w = (i % 4 for i in x)
        return (u*v+2*w+1j*(u-w*v))/32
    def avg(x):
        return sum(1j**dot(j,(1,0,2))*field(tuple(u+v for u,v in zip(x,j)))
                   for j in block)/8
    left = sum(mod2(avg(x)) for x in sites)/64
    right = 0
    for p in sites:
        fhat = sum((-1j)**dot(x,p)*field(x) for x in sites)/64
        mult = sum(1j**(dot(j,(1,0,2))+dot(j,p)) for j in block)/8
        right += mod2(mult*fhat)
    assert left == right and left != mod2(avg((0,0,0)))
    print("3D phased grid Parseval", left, "single origin rejected", True)

def controls():
    # A one-dimensional family of bounded, positive-energy spatial correlations.
    N = 1000
    stride = 1.0
    mass = 0.3
    vals = [1, 1]
    for i in range(1, N):
        t = stride*i
        vals[0] += 2*(1-i/N)*exp(-mass*t)
        vals[1] += 2*(1-i/N)/(1+t*t)
    assert max(vals) < 8
    # Sign singleton at E=log(2), h=1, k=16. Its offset never decays.
    signal = Q(1, 4)**32
    S = 2**24
    assert signal > Q(4,3)*Q(8*16,S)**4
    heat = sum(-log1p(-exp(-pi*sqrt(i*i+j*j+k*k)))
               for i,j,k in product(range(-8,9), repeat=3) if (i,j,k) != (0,0,0))
    assert 0 < heat < 1
    print("spatial mean variances massive %.7f diffuse %.7f" % tuple(v/N for v in vals))
    print("dynamic singleton rejected", signal > 0, "static response", (-expm1(0))**32)
    print("massless period L/2 log heat, cube radius 8 %.9f" % heat)

if __name__ == "__main__":
    slots()
    geometry()
    parseval()
    controls()
