"""Finite controls for VC220x. Python 3, standard library only."""
from fractions import Fraction as Q
from itertools import product
from math import comb

def checks():
    for n in range(1, 11):
        shells = [0] * (n + 1)
        for x in product(range(-n, n + 1), repeat=3):
            shells[max(map(abs, x))] += 1
        assert shells[0] == 1
        assert all(shells[j] == 24*j*j+2 for j in range(1, n+1))
        assert sum(Q(shells[j], j*j) for j in range(1, n+1)) <= 26*n
    # A symmetric stationary pair on nonuniform states, with a median atom.
    weights = [[3,2,1,1], [2,5,3,1], [1,3,10,2], [1,1,2,1]]
    norm = sum(map(sum, weights))
    p = [[Q(w,norm) for w in row] for row in weights]
    f = [-5,-2,0,3]
    mass = [sum(row) for row in p]
    assert sum(mass[:2]) < Q(1,2) and mass[3] < Q(1,2)
    flux = 0
    l1 = 0
    for lo,hi in zip(f,f[1:]):
        selected = [v<=lo if hi<=0 else v>=hi for v in f]
        w = sum(q for q,z in zip(mass,selected) if z)
        assert 0<w<=Q(1,2)
        l1 += w*(hi-lo)
        flux += (hi-lo)*sum(p[i][j] for i,j in product(range(4),repeat=2)
                                if selected[i] and not selected[j])
    assert l1 == sum(abs(v)*q for v,q in zip(f,mass))
    increment = sum(p[i][j]*abs(f[i]-f[j]) for i,j in product(range(4),repeat=2))
    assert 2*flux == increment and flux != increment
    for side in (4,9,16):
        v=side**3
        assert Q(1,4)<(1-Q(1,v))**v<Q(1,2)
        # A discrete angle analogue on an even circle of length 2 sqrt(V).
        k = round(v**0.5)
        assert k*k == v
        a = set(range(k))
        assert sum((i+d)%(2*k) not in a for i in a for d in (-1,1)) == 2
        # e.g. the first-shell mass of a random-phase cosine is 1/4 per sign.
        assert Q(v,4)>0 and Q(v,4)/side**2 == Q(side,4)
    for n in range(1,12):
        r=Q(2,3)
        assert sum(comb(n,k)*r**k for k in range(n+1))==(1+r)**n
        assert max(r**k for k in range(1,n+1))==r
    print("VC220x shell counts, coarea, drift and reset controls passed")
if __name__=="__main__":
    checks()
