"""HC279. Exact checks of endpoint bounds, k=2, on a cube of dimension 8."""
from fractions import Fraction as F
from math import comb

j, k = 8, 2
V = 2**j


def radial(N):
    # Probability of one specific vertex at distance r for ((I+P)/2)^s.
    eps = F(1, N)
    f = [F(1)] + [F(0)]*j
    rows = {}
    for s in range(1, 2*j+1):
        old = f + [F(0)]
        f = [(old[r] + (1-eps)*(r*old[r-1] + (j-r)*old[r+1])/j + eps/V)/2
             for r in range(j+1)]
        assert sum(comb(j, r)*p for r, p in enumerate(f)) == 1
        if s % 4 == 0:
            atom = F(1, 2**s)
            rows[s] = ((f[0]-atom)/N + atom, [(f[0]-atom)/N]+[v/N for v in f[1:]])
    A, H, L, G = [rows[t] for t in (4, 8, 12, 16)]
    g2 = G[0]
    diag = A[0]*L[0]/g2
    off = [a*l/g2 for a, l in zip(A[1], L[1])]
    assert diag - off[0] + N*sum(comb(j,r)*off[r] for r in range(j+1)) == 1
    e = N*sum(comb(j,r)*off[r]*off[j-r] for r in range(j+1))
    e += 2*(diag-off[0])*off[j]
    return H[1][j], e, g2*N*V, off


def full():
    # Direct action of K on all labels at N=2. No radial grouping.
    v = [F(1)] + [F(0)]*(2*V-1)
    rows = {}
    for s in range(1, 2*j+1):
        av = [(a+b)/2 for a, b in zip(v[::2], v[1::2])]
        mean = sum(av)/V
        new = []
        for x in range(V):
            step = sum(av[x ^ (1 << bit)] for bit in range(j))/j
            for i in (2*x, 2*x+1):
                new.append(v[i]/2 + (step+mean)/4)
        v = new
        if s % 4 == 0:
            rows[s] = v
    g2 = rows[16][0]
    c = [a*l/g2 for a,l in zip(rows[4], rows[12])]
    e = sum(c[i]*c[i ^ (2*V-2)] for i in range(2*V))
    return rows[8][-2], e, 2*V*g2


def main():
    assert full() == radial(2)[:3]
    N = 2**2048
    H, E, Z, off = radial(N)
    D = k*j*2**(2*j) + 2**((3*k-1)*j)
    assert H >= F(1, (4*j)**j*N) and E <= F(D, N**(k+1))
    assert all(c <= F(j*2**(2*j), N**3) for c in off[5:])
    # The same long-jump bound fails within the short arc.
    assert off[1] > F(j*2**(2*j), N**3)
    # One antipodal vertex pair already violates the proposed upper at b=3/4.
    assert N**8 * H**11 > Z**4 * E**3
    # The selected part of the direct sum at b=1. Scaling on H is t^(j/2).
    scale = F(1, 2**1280)
    heat = 1 + scale**2 * Z
    assert heat < 1 + F(1, 2**500)
    assert N**2 * (scale*H)**3 > 2**64 * E * heat
    print("HC279 exact direct and radial checks passed, including the short-jump control.")


if __name__ == "__main__":
    main()
