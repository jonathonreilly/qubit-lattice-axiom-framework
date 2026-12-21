"""Finite checks for DB130. Python 3, no Wilson asymptotics assumed."""
from fractions import Fraction as Q
from itertools import product
from math import comb, copysign, exp, log, log1p, sqrt


def spectrum(matrix):
    """Jacobi on tiny symmetric matrices, descending order."""
    a = [row[:] for row in matrix]
    n = len(a)
    for _ in range(1000):
        v, i, j = max((abs(a[i][j]), i, j) for i in range(n) for j in range(i))
        if v < 1e-15:
            return sorted((a[i][i] for i in range(n)), reverse=True)
        q = (a[j][j]-a[i][i])/(2*a[i][j])
        t = copysign(1, q)/(abs(q)+sqrt(1+q*q))
        c = 1/sqrt(1+t*t)
        s = t*c
        for k in range(n):
            if k != i and k != j:
                u, v = a[i][k], a[j][k]
                a[k][i] = a[i][k] = c*u-s*v
                a[k][j] = a[j][k] = s*u+c*v
        a[i][i] -= t*a[i][j]
        a[j][j] += t*a[i][j]
        a[i][j] = a[j][i] = 0.
    raise AssertionError("Jacobi did not converge")


def strip(d, count, joined):
    """Z2 strip, count open plaquettes. Convolution has constant top one."""
    # A vertical edge toggles its incident plaquettes; each horizontal edge
    # toggles one. This integrates the temporal gauge on gauge-invariant rows.
    flips = ([1 << i for i in range(count)] * 2 + [1, 1 << (count-1)]
             + [3 << i for i in range(count-1)])
    p = d*d/(1+d*d)
    n = 1 << count
    row = [1.] + [0.]*(n-1)
    for mask in flips:
        row = [(1-p)*row[i]+p*row[i ^ mask] for i in range(n)]
    assert abs(sum(row)-1) < 1e-13
    h = [d**((i if joined else (i & 5)).bit_count()) for i in range(n)]
    return [[h[i]*row[i ^ j]*h[j] for j in range(n)] for i in range(n)]


def cutting():
    for d in [.35, .5, .65, .75]:
        box = strip(d, 1, True)
        cut = strip(d, 3, False)
        full = strip(d, 3, True)
        for x, y in product(range(8), repeat=2):
            product_kernel = box[x & 1][y & 1]*box[x >> 2][y >> 2]
            assert abs(cut[x][y & 5]+cut[x][(y & 5) | 2]-product_kernel) < 1e-13
            assert abs(full[x][y]-cut[x][y]*d**(((x & 2)+(y & 2))//2)) < 1e-13
        top = spectrum(box)
        joined = spectrum(full)
        assert abs(spectrum(cut)[0]-top[0]**2) < 1e-12
        assert joined[0] < top[0]**2-1e-6  # Wrong Perron divisor detected.
        target = sorted((a*b for a in top for b in top), reverse=True)
        for k, value in enumerate(target):
            assert joined[k]/joined[0] >= d*d*value/target[0]-1e-11


def counting():
    for e in [.125, .25, .5]:
        for m in [16, 32, 64]:
            p = 1/m
            x = e*p
            t = log((1-p)/p)/e
            assert t > 4
            h = -p*log(p)-(1-p)*log(1-p)
            a = lambda u: log1p(exp(-u*e))
            rounded = min(a(n)+n*x for n in range(4, int(t)+5, 2))
            assert 1e-12 < rounded-h <= 2*x
            for n in [4*m, 8*m, 16*m]:
                cnt = sum(comb(n, k) for k in range(n//m+1))
                assert h-log(n+1)/n <= log(cnt)/n <= h < rounded
                assert log(n//m+1) < log(cnt)  # Dropping multiplicities.
    # Exact saturation and a lost 2^r in the proposed entry test.
    r, n, k, a = 2, 16, 3, Q(1, 4096)
    b = 2**r*k*n**r*a
    assert b == Q(3, 4)
    val = a
    for j in range(7):
        assert val == a*b**(2**j-1)/2**(r*j)
        if j:
            assert val > a*(b/2**r)**(2**j-1)/2**(r*j)
        val = k*(n*2**j)**r*val**2


if __name__ == "__main__":
    cutting()
    counting()
    print("4 open gauge strips, 27 count windows, 7 doubling levels")
