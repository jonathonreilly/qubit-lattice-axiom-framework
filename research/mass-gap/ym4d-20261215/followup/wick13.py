"""Finite arithmetic, prefix and sign checks. No continuum inference."""
from fractions import Fraction as Q
from itertools import product


def suffix(site, origin, side):
    point = list(origin)
    path = []
    while side > 1:
        side //= 2
        for i in range(4):
            if (site[i]-origin[i]) & side:
                for _ in range(side):
                    path.append((tuple(point),i))
                    point[i] += 1
    assert tuple(point) == site
    return path


def geometry():
    n = 0
    for c in product((-4,0,4), repeat=4):
        origin = tuple(x-16 for x in c)
        for off in product(range(4),repeat=4):
            x = tuple(i+j for i,j in zip(c,off))
            for o in [origin,(-16,)*4]:
                assert suffix(x,o,32) == suffix(c,o,32)+suffix(x,c,4)
            n += 1
    print(n, "common cell suffixes")


if __name__ == "__main__":
    r,L = Q(1475,1000), Q(1499,1000)
    D = r-L
    costs = {
        "local variation": max(-Q(1,2),1-L),
        "outer cutoff": 2+12*(1-r),
        "outer frame": r-L,
        "smooth": 3-L-Q(3,100)-r,
        "terminal": 3-L+79*D,
        "local": 1-L,
        "frame": 1+r-2*L,
        "interior": 3+r-3*L
    }
    for k,v in costs.items():
        print(k,v)
    assert costs['local variation'] <= -Q(45,100)
    assert max(costs.values()) == -Q(4,1000)
    assert 3-L-r>0 and 3-2*L>0
    assert 3-L+60*D>0
    # Centered independent colors kill a cross term, absolute values do not.
    signs = [a*d-b*c for a,b,c,d in product((-1,1),repeat=4)]
    assert sum(signs) == 0 < sum(map(abs, signs))
    geometry()
