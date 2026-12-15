"""Exact exponent checks, finite weighted-chain inequalities, seam count."""
from fractions import Fraction as Q
from itertools import product


def exponents(e, rho=Q(9, 7)):
    # Exponents, with the uniform upper bound lambda^{-1} <= m^{-L}.
    L, R, D = Q(12, 7)+e, rho, -e/2
    T = 3 + e/2 - L
    N = 2 + int(4/e)
    return {
        "global loss": 3-L-T, "row loss": 4*R/3-L-D,
        "outer row derivative": R-L-D,
        "packet": 2+12*(1-R), "real": 3-2*L, "local": 1-L,
        "frame": 2-L+max(-1,1-L),
        "singleton residual": T+max(-R,-L),
        "cube chain": T+R-2*L, "terminal": T+(N-1)*D,
        "row derivative": 2*R-1-L, "global derivative": 2+2*R-2*L-T,
        "Y local": T-2, "Y frame 1": 2+R-2*L,
        "Y frame 2+": 2+2*R-3*L, "color": T-L,
        "cross first": 3-2*L, "cross interior": 3+4*R/3-3*L
    }


def kernels():
    pts = list(product(range(2), repeat=4)) + [(4, 2, 1, 1), (8, 0, 0, 0)]
    def K(x,y):
        return Q(1,(1+max(abs(i-j) for i,j in zip(x,y)))**3)
    a = {x:Q((i*7)%17+1,10000) for i,x in enumerate(pts)}
    M = max(sum(K(x,y)*a[y] for y in pts) for x in pts)
    B = {(x,y):K(x,y) for x,y in product(pts, repeat=2)}
    for n in range(1,5):
        B = {(x,y):sum(K(x,z)*a[z]*B[z,y] for z in pts)
             for x,y in product(pts, repeat=2)}
        assert all(B[x,y] <= (16*M)**n*K(x,y) for x,y in B)
    # Mean instead of maximum fails even in one row at an atom.
    assert Q(1,len(pts)) * 16 < 1


def geometry():
    side = 16
    for s in (2,4,8,16):
        normal = [x for x in range(side-1) if (x+1)%s == s//2]
        assert len(normal) == side//s
        for t in (1,2,4,8):
            if 2*t > s:
                continue
            reps = {tuple(t*(x//t) for x in u)
                    for u in product(range(side),repeat=3)}
            assert len(normal)*len(reps) == side**4//(s*t**3)
            for u in reps:
                parent = tuple(2*t*(x//(2*t)) for x in u)
                assert all(x-y in (0,t) for x,y in zip(u,parent))
                assert sum(x-y for x,y in zip(u,parent)) <= 3*t


if __name__ == "__main__":
    # Normalize each exponent by the target -e/2.
    # All except terminal are affine or maxima of affine functions.
    # For terminal (N-1)*D <= -2 suffices.
    for e in (Q(1,10**6), Q(1,35), Q(1,14)):
        v = exponents(e)
        assert max(v.values()) == -e/2
        print("e",e,"worst exponent",max(v.values()))
    e = Q(1,35)
    assert exponents(e,Q(6,5))["singleton residual"] > 0
    assert exponents(e,Q(7,5))["row loss"] > 0
    assert 3+e/2-Q(12,7)-e+2*(-e/2) > 0  # stopping at three
    kernels()
    geometry()
    print("kernel powers, negative controls and nested seam counts passed")
