"""Exact scale arithmetic and geometry checks for third12.md. Python 3."""
from fractions import Fraction as Q
from itertools import product


def costs(lam, outer, small, price, k):
    # Exponents of m. Products add exponents and J^C is suppressed.
    L, R, r, A = lam, outer, small, price
    N = 4 * (R-r)
    return {
        "cutoff loss": N + 2*A + 2*R - 2*L,
        "strip relative to cap": R+r-L+A,
        "packet residual": 2+k*(1-R),
        "first cube remainder": 3-2*L,
        "first Y local": 1-L,
        "first Y frame": 2-L+max(-1,1-L),
        "first cutoff derivative": N+A+R-1-L,
        "second residual": 3-L+max(-R,(-A-L)/2),
        "second cube remainder": 3+R-3*L,
        "second Y local": 3-L-2+max(0,R-L),
        "second Y frame": 2+R-2*L,
        "second cutoff derivative": N+A+R-2*L,
        "second color derivative": 3-2*L,
        "third residual": 3+R-2*L+max(-A,(L-A)/2-R),
        "third face products": 3+2*R-3*L,
        "third transport": 3+2*R-2*L+(-A-L)/2,
        "third Y local": 3+2*R-2*L-2,
        "third Y frame": 2+2*R-3*L,
        "third cutoff derivative": N+A+3*R-3*L,
        "third color derivative": 3+R-3*L,
        "third cross near": 4*R-Q(1,2)-2*L,
        "third cross far": R+Q(5,2)-2*L,
    }


def corner(v, side):
    return tuple(x // side * side for x in v)


def path(point, size):
    x = [0]*4
    p = []
    while size > 1:
        size //= 2
        for j in range(4):
            if point[j] & size:
                for _ in range(size):
                    p.append((tuple(x), j))
                    x[j] += 1
    assert tuple(x) == point
    return p


def geometry():
    size, r = 16, 4
    n = 0
    for u in product(range(size), repeat=4):
        a = corner(u, r)
        p = path(u, size)
        c = path(a, size)
        assert p[:len(c)] == c and len(p)-len(c) <= 4*(r-1)
        for j in range(4):
            v = list(u)
            v[j] += 1
            if v[j] == size or corner(v, r) == a:
                continue
            # At a crossing, round only the transverse coordinates.
            b = tuple(u[i] if i == j else a[i] for i in range(4))
            d = list(b)
            d[j] += 1
            assert corner(b,r) == a and corner(d,r) == corner(v,r)
            assert tuple(x-y for x,y in zip(u,b)) == tuple(x-y for x,y in zip(v,d))
            n += 1
    assert n == 4*(size//r-1)*size**3
    # A transverse rounding finer than the child side preserves both corners.
    for s in (8,16):
        for i,j in ((0,1),(0,3),(1,3)):
            for u in product(range(size),repeat=4):
                if u[i] % s or u[j] % s:
                    continue
                for h,k in product((0,s//2),repeat=2):
                    v = list(u)
                    v[i] += h
                    v[j] += k
                    assert corner(v,r) == corner(u,r)[:i] + (u[i]+h,) + corner(u,r)[i+1:j] + (u[j]+k,) + corner(u,r)[j+1:]
    print("crossing comparisons", n)


if __name__ == "__main__":
    params = Q(198,100), Q(1025,1000), Q(72,100), Q(23,100), 100
    c = costs(*params)
    for name,value in c.items():
        print(name, value)
    assert max(c.values()) == -Q(1,200)
    assert costs(*params[:3],0,100)["third transport"] > 0
    assert costs(params[0],1,*params[2:])["second residual"] > 0
    assert costs(*params[:2],Q(9,10),*params[3:])["strip relative to cap"] > 0
    assert costs(*params[:2],Q(1,2),*params[3:])["cutoff loss"] > 0
    geometry()
