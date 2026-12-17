"""HT42: finite path geometry and endpoint tests. No Wilson sampling."""
from fractions import Fraction as F
from itertools import product


def dyadic(offset, axes, side):
    runs = []
    while side > 1:
        side //= 2
        runs.extend((i, side) for i in axes if offset[i] & side)
    return runs


def geometry():
    # Coordinates measure inward distances from the corner. Changing the
    # corner changes signs, preserving lengths and the list of run labels.
    M, v = 8, 2
    cases = 0
    worst = 0
    axes = tuple(range(4))
    for time in axes:
        space = tuple(i for i in axes if i != time)
        for x in product(range(M), repeat=4):
            c = tuple(k - k % v for k in x)
            tail = tuple(k % v for k in x)
            S = dyadic(tail, axes, v)
            assert dyadic(x, axes, M) == dyadic(c, axes, M) + S
            prefix = dyadic(c, space, M)
            short = dyadic(tail, space, v)
            assert dyadic(x, space, M) == prefix + short
            # The replacement of S uses only a time segment and short
            # spatial suffix, with both monotone words inside the cell.
            dt = x[time] - c[time]
            replacement = [(time, dt)] + short
            for path in [S, replacement]:
                pos = list(c)
                for axis, n in path:
                    pos[axis] += n
                    assert c[axis] <= pos[axis] < c[axis]+v
                assert tuple(pos) == x
            path = [(time, c[time])] + prefix + replacement
            for i in range(len(prefix), 0, -1):
                a, b = path[i], path[i+1]
                assert a[0] in space and b == (time, dt)
                assert min(a[1], b[1]) <= v
                worst = max(worst, a[1]*b[1])
                path[i], path[i+1] = b, a
            assert path[:2] == [(time, c[time]), (time, dt)]
            assert path[2:] == dyadic(x, space, M)
            cases += 1
    # At the far corner, direct sorting for time axis 3 encounters the
    # top two runs of distinct axes, both of length M/2 > v.
    old = dyadic((M-1,)*4, axes, M)
    assert old[0] == (0, M//2) and old[3] == (3, M//2)
    assert old[0][1] * old[3][1] > worst > 0
    print("prefix and slide cases", cases, "largest slid area", worst,
          "direct top interchange", old[0][1]*old[3][1])


def powers(a):
    # In M units, lambda=M**a. Entries are affine or maxima of affine
    # costs on the closed strip. Endpoint interpolation bounds the interior.
    half = F(1, 2)
    v = 4*a/5
    b, B = half-a, 2-2*a
    R, j, h = 3*a/4, a/2, half
    G = max(R/2, 2*R-a)
    out = {
        "coarse": [2-2*v+1-7*a/5, v-1, F(6, 5)*v-a, a-10*v],
        "box": [1-2*a, b+1+R-2*a, 2*b+1+2*R-2*a, b+half+2*R-2*a,
                2*b+2*R-a, 2*b, 2*b+2*R+2*G-2*a, 2-2*a, R-1-a,
                2+b-a-j, 2+b+j-2*a, b+5*j/4-a/2],
        "row": [2-2*a, 1+half+B-2*a, 1+2*B-a, 2*B, 1+2*B+2*G-2*a,
                1+half-2*a, -half-a, 1+half+B-a-h, 1+half+h-2*a, h-a/2]
    }
    d, r, s, u = F(2, 3), F(3, 4), half, a/2
    R, j = 2*a/3, a/3
    bd = max(d/2, d-2*a/5)-a
    Bd = max(d/2, d+1-a)-a
    out.update({
        "ball": [half-a, 2-2*a, 2*r-7*a/4, 2*r+1-5*a/2, r-v,
                 max(u/2, u+1-a)-a+u, half+u-a],
        "Hodge": [1-2*v+s, 1-7*a/4+s, 2-5*a/2+s],
        "frame": [2-2*v+max(half, 1-2*a/5)-a, 2-a-3*d/2, 2-7*a/5-d,
                  d-v, d-R, R-1, u-v, j-u, Bd, Bd+3*R/2-a, Bd+R-a/2,
                  R+d/2-a, 2-2*a, 2+bd-4*a/3, 5*j/4-a/2, Bd+j, 2+Bd+j-2*a],
        "curl": [2*s-a, s+u-a, s+1-3*a/2, 1-a, 2-2*s-a],
    })
    return out


def check():
    lo, hi = powers(F(1)), powers(F(11, 10))
    for name in lo:
        assert all(isinstance(x, F) for x in lo[name]+hi[name])
        assert max(lo[name]) <= 0 and max(hi[name]) < 0
        print(name, "worst endpoint powers", max(lo[name]), max(hi[name]))
    a = F(101, 100)
    assert max(max(costs) for costs in powers(a).values()) < 0
    assert 3 - 29*a/10 > 0  # original full-box price
    assert F(3, 4) - a/2 > 0  # crude row convolution
    assert max(powers(F(1))["curl"]) == 0
    print("at 101/100 unsplit box", 3 - 29*a/10, "coarse prefix", 3-3*a)


if __name__ == "__main__":
    geometry()
    check()
