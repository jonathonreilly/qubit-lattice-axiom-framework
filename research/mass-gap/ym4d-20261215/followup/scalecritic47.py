"""SC47. Integer tests of diagonal closure and exact rational tests of heat prices."""

from fractions import Fraction as F
from itertools import product
from math import prod


def geometry():
    # In Z^2 invert the two period bases and compare to ordinary residues.
    count = 0
    for n, b, sign in product((4, 6, 10), (1, 2, 3, 7), (-1, 1)):
        T = 2*b*n
        points = set()
        for h, a in product(range(2*n), range(T)):
            t = (h+1)//2 + a
            x = sign*(h//2 - a)
            points.add((t % T, x % (2*n)))
            assert (t+sign*x) % (2*n) == h
            # Moving n diagonal steps agrees with moving n tangent steps.
            assert ((t+n) % T, (x+sign*n) % (2*n)) == (
                (t+n) % T, (x-sign*n) % (2*n))
            if b > 1:
                assert (t+n) % T != (t+b*n) % T
            # Plain-period membership from the two generator coefficients.
            for i, k in ((0, 0), (1, -1), (3, 2), (-2, -3)):
                dt, dx = i*T + k*n, sign*(-i*T + k*n)
                assert dt % n == 0 and (dx - sign*dt) % (2*T) == 0
                assert (dt-sign*dx)//(2*T) == i
                assert (dt+sign*dx)//(2*n) == k
            count += 1
        assert len(points) == T*2*n
    print("Both signs, level chart and closure on", count, "rectangle vertices")


def raw_rectangle(height, width):
    # Direct row transfer for two-valued spins, weight 2 for equality, else 1.
    # Length two in this toy counts both parallel edges of the periodic graph.
    rows = list(product((0, 1), repeat=width))
    matrix = [
        [2**(sum(a == b for a, b in zip(u, u[1:]+u[:1])) +
              sum(a == b for a, b in zip(u, v))) for v in rows] for u in rows]
    trace = 0
    for i, row in enumerate(matrix):
        for _ in range(height-1):
            row = [sum(a*b for a, b in zip(row, col)) for col in zip(*matrix)]
        trace += row[i]
    return trace


def skew():
    # n=2 lets us sum the two even levels directly. Each intervening spin
    # has four adjacent boundary spins, and can be integrated out privately.
    n = 2
    for b in (1, 2):
        T = 2*b*n
        levels = list(product((0, 1), repeat=T))

        def kernel(u, v):
            return prod(2**k+2**(4-k) for k in (
                u[i-1]+u[i]+v[i-1]+v[i] for i in range(T)))

        def diagonal(shift):
            return sum(kernel(u, v)*kernel(v, u[shift:]+u[:shift])
                       for u in levels for v in levels)

        actual = raw_rectangle(T, 2*n)
        shifted, plain = diagonal(n), diagonal(0)
        assert actual == shifted < plain
        assert plain <= raw_rectangle(2*T, n) <= raw_rectangle(2*n, n)**(2*b)
        if b == 2:
            assert diagonal(b*n) != actual
        print("t,x", (T, 2*n), "ordinary = shifted", actual, "plain", plain)
    print("Dropping the closing shift or using half the tangent period rejected")


def prices():
    # Two fixed spectator directions suppressed. A symmetric raw partition
    # with a genuine residual top factor and a second, nonseparable term.
    u, rho, eta = F(2, 3), F(1, 2), F(3, 4)

    def raw(t, s):
        return u**(t*s)*(1+rho**t)**s*(1+rho**s)**t*(1+eta**(s*t))

    def top(s):
        return u**s*(1+rho**s)

    def heat(t, s):
        return raw(t, s)/top(s)**t

    n, j = 32, 4
    p = 6*j
    for b in (1, 2, 5, 9):
        T = 2*b*n
        D = heat(n, p)**(2*b)/heat(T, p)
        assert D >= heat(b*n, p)/heat(T, p) >= 1
        corr = (top(n)**(2*b)/top(T))**p
        assert heat(p, T)*D == heat(p, n)**(2*b)*corr
        assert corr > 1
        assert (heat(p, T)*D)**(n-j) <= heat(j, n)**(2*b*(n-j+p))
        assert heat(j, T)**(n-j) <= heat(j, n)**T
        if b > 1:
            assert raw(n, p)**2 / raw(T, p) != D
    print("Crossed prices and time tilt passed for b = 1, 2, 5, 9")
    print("Dropping the residual top factor or leaving the raw power at two rejected")


if __name__ == "__main__":
    geometry()
    skew()
    prices()
