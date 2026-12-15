"""Exact finite controls for the equal-time argument, without Wilson inputs."""
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement
from math import factorial, prod


def defect(weights):
    m1, m2, m3 = [sum(x**k for x in weights) for k in (1, 2, 3)]
    a = m2 / m3
    d = m1**2 / m2 - m1 * m2 / m3
    assert d == m1 / m2 * sum(x * (1 - a*x)**2 for x in weights)
    assert d >= (1 - a)**2
    if d < F(1, 16):
        assert sum(x for x in weights if x <= F(1, 2)) <= 16*d
    return d, d * m2 / m1**2


def run():
    for nums in combinations_with_replacement((1, 2, 3, 4, 5), 3):
        tail = [F(n, 8)**2 for n in nums]
        defect([F(1), *tail])
        # Jensen for exp(y/2), checked as weighted AM-GM without logarithms.
        counts = [n*n for n in nums]
        total = sum(counts)
        arithmetic = sum(F(8, n)*k for n, k in zip(nums, counts)) / total
        assert arithmetic**total >= prod(F(8, n)**k for n, k in zip(nums, counts))
        assert sum(x*x for x in tail) <= max(tail)*sum(tail) <= sum(tail)**2
    # Relative smallness alone fails to exclude a weight exactly 1/2.
    absolute, relative = defect([F(1)]*4096 + [F(1, 2)])
    assert absolute > F(1, 10) and relative < F(1, 10000)

    # Symmetric finite trace with weights a^(2xyzv), spectators z=v=1.
    bases = (F(1), F(3, 4), F(1, 8))

    def trace(x, y):
        return sum(b**int(2*x*y) for b in bases)

    for z in range(1, 9):
        values = [trace(x, z) for x in (1, F(3, 2), 2)]
        assert values == [trace(z, x) for x in (1, F(3, 2), 2)]
        target = sum(b**(2*z)*(1-b**z)**2 for b in bases)
        assert values[0] - 2*values[1] + values[2] == target
        assert values[0] + 2*values[1] + values[2] != target
        assert abs(2-z) + abs(z-1) <= 13
        line = lambda u: 5 - 7*u
        assert (2-z)*line(1) + (z-1)*line(2) == line(z)

    # Symbolic coefficient test of the oriented triangle on each basis.
    for key in (1, 2, 4):
        q = {y: int(y == key) for y in (1, 2, 4)}
        k = lambda x, y: 3*y*y + x*q[y]
        cycle = sum(k(x, y)-k(y, x) for x, y in ((1, 2), (2, 4), (4, 1)))
        assert cycle == 2*q[1] - 3*q[2] + q[4]
    # Single-size proof. A decreasing convex k gives the secant inequality.
    # Vary all three lengths on a symmetric density sum_i 1/L_i^2.
    v, a = F(1, 2), 64
    b = 2*a - 1
    upper = v**(-2) + 2
    for shape in combinations_with_replacement((1, 2, 7, 64), 3):
        density = F(3)
        for z in shape:
            new_density = density - 1 + F(1, z*z)
            assert upper - new_density <= b*(upper - density)
            density = new_density
        assert upper - density <= b**3*(upper - 3)
    for r in range(1, 4):
        weights = [F(1), F(3, 4), F(1, 4), F(1, 8)]
        exterior = sum(prod(x*x for x in subset)
                       for subset in combinations(weights, r+1))
        assert exterior <= weights[r] * sum(weights)**(r+1) / factorial(r)
    # Restricted integer boxes: exponents in base 2, exact arithmetic.
    for n in (4, 8, 16, 32):
        c = F(1, 8) - F(1, n**5)
        for L in ((n,)*3, (2*n,)*3, (n+1, 2*n, 3*n)):
            m = prod(l-n for l in L)
            rate = c*prod(L) - m
            for t in (n, 2*n, 3*n):
                assert n*m + rate*t == c*prod((t, *L)) - prod(l-n for l in (t, *L))
            if L == (n,)*3:
                assert n*m == 0 and n*rate == c*n**4
            if L == (2*n,)*3:
                assert n*m == n**4 and n*rate == -F(8, n)
    print("Equal-time controls passed. Relative-only test and sign mutation rejected.")


if __name__ == "__main__":
    run()
