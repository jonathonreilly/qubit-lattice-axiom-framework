"""Finite checks for PR127. No estimate of Wilson escape probabilities."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, exp, isqrt, sqrt


def filter_check():
    for n in [1, 2, 3, 9, 10, 16, 32, 64, 100, 121]:
        k = isqrt(9*n - 1) + 1
        prob = [F(comb(2*n, n+j)*(1 if j == 0 else 2), 4**n)
                for j in range(n+1)]
        assert sum(prob) == 1
        assert sum(j*j*q for j, q in enumerate(prob)) == F(n, 2)
        assert sum(j**4*q for j, q in enumerate(prob)) == F(3*n*n-n, 4)
        assert sum(j*j*q for j, q in enumerate(prob) if j > k) <= F(n, 12)
        for x in [F(0), F(1, 5), F(1, 2), F(9, 10), F(999, 1000), F(1)]:
            z = 2*x - 1
            cosines = [F(1), z]
            for _ in range(2, n+1):
                cosines.append(2*z*cosines[-1]-cosines[-2])
            assert sum(q*cosines[j] for j, q in enumerate(prob)) == x**n
            kept = sum(q*(cosines[j] if j <= k else 1)
                       for j, q in enumerate(prob))
            assert x**n <= kept <= 1
            assert 3*(1-kept*kept) >= 2*(1-x**n)


def colors():
    def color(x, i):
        return i, sum(x) % 2

    def shift(x, i):
        return tuple(a + int(q == i) for q, a in enumerate(x))

    for x in product(range(2), repeat=4):
        for i, j in combinations(range(4), 2):
            assert len({color(x, i), color(x, j),
                        color(shift(x, i), j), color(shift(x, j), i)}) == 4


def sweep_check():
    # Four binary sites on a path. Even and odd sites update in parallel.
    states = list(product(range(2), repeat=4))
    wt = {x: 3**sum(x[i] == x[i+1] for i in range(3)) for x in states}
    pi = {x: F(wt[x], sum(wt.values())) for x in states}

    def inner(f, g):
        return sum(pi[x]*f[x]*g[x] for x in states)

    def redraw(f, parity):
        den, num = {}, {}
        for x in states:
            a = x[1-parity::2]
            den[a] = den.get(a, 0) + wt[x]
            num[a] = num.get(a, 0) + wt[x]*f[x]
        return {x: F(num[a], den[a]) for x in states for a in [x[1-parity::2]]}

    def run(f, n):
        for _ in range(n):
            for parity in [0, 1, 1, 0]:
                f = redraw(f, parity)
        return f

    test = {x: x[0] - 2*x[3] for x in states}
    assert inner(test, run(test, 1)) >= 0
    f = {x: x[1]*x[3]*(2*x[0]-1)*(1+x[2]) for x in states}
    assert inner(test, run(f, 1)) == inner(run(test, 1), f)
    absolute = {x: abs(y) for x, y in f.items()}
    unit = {x: 1 for x in states}
    for n in [1, 3, 10]:
        escape = []
        level_sum = 0
        for t in range(4):
            level = {x: int(f[x]**2 > t) for x in states}
            p = inner(unit, level)
            lost = p-inner(level, run(level, n))
            escape.append(lost/p)
            level_sum += lost
        c = min(escape)
        mass = inner(f, f)
        xy = inner(absolute, run(absolute, n))
        assert 0 < c < 1 and c*mass <= level_sum
        assert level_sum**2 <= mass**2-xy**2
        assert 0 <= inner(f, run(f, n)) <= xy


def controls():
    for m in [16, 64, 256, 1024]:
        p = 1/m**3
        n = m*m
        slow = (1-p)*(1-exp(-n/(m*m*m)))
        fast = (1-p)*(1-exp(-n/(m*m)))
        assert 0 < slow < 1/m < 0.6 < fast
        # A hidden rare letter has a nonzero normalized vector but zero
        # centered conditional mean on a constant shell record.
        rare_mass = F(1, m**3)
        assert rare_mass*(1-rare_mass) + (1-rare_mass)*(-rare_mass) == 0
        assert rare_mass*(1-rare_mass)**2 + (1-rare_mass)*rare_mass**2 > 0
        s = m**12
        w = m**8
        j = (s/w)**0.25
        assert j*j*w/s == 1/m**2
    for c in [0.01, 0.25, 0.5, 0.9]:
        contraction = 1-(2/3)*(1-sqrt(1-c*c))
        assert 0 < contraction < 1


if __name__ == "__main__":
    filter_check()
    colors()
    sweep_check()
    controls()
    print("PR127 polynomial, colors, reversible sweep, coarea and controls pass")
