"""Finite rational controls for DP135. No Wilson sampling or continuum test."""
from fractions import Fraction as Q
from itertools import product
from math import comb


def diagonal():
    cases = 0
    omitted_delay_fails = False
    for width in (Q(1, 3), Q(2), Q(9)):
        for step in (Q(1, 27), Q(2, 3), Q(1), Q(3)):
            r = (2 + step) * width
            h = min(width, r - 2 * width)
            anchor = r - h / 2
            for side in (-1, 1):
                s = r + side * h / 8
                for wait in (2 * width, Q(0)):
                    # Self-reflected and translated support vertices, t+x coordinates.
                    def vertices(sign, shift):
                        return [sign * (wait + t) + shift + x
                                for t, x in product((0, width), repeat=2)]
                    upper = max(vertices(1, 0) + vertices(-1, 0) + vertices(-1, s))
                    gap = min(vertices(1, anchor)) - upper
                    if wait:
                        assert gap >= h / 2
                        # Worst projection of the Laurent circle onto Re z - |Im z|.
                        real_axis = (Q(2) + Q(1, 2)) / 2 * (h / 8)
                        imag_axis = (Q(2) - Q(1, 2)) / 2 * (h / 8)
                        assert real_axis**2 + imag_axis**2 < (r - anchor)**2
                        cases += 1
                    elif gap <= 0:
                        omitted_delay_fails = True
    assert omitted_delay_fails
    for mass, half_p, k, energy in ((3, 4, 12, 13), (0, 3, 4, 5), (1, 2, 2, 3)):
        # Single momentum (k, half_p, 0), its partner has -k.
        assert mass**2 + half_p**2 + k**2 == energy**2
        pair_mass_sq = (2 * energy)**2 - (2 * half_p)**2
        assert pair_mass_sq == 4 * (mass**2 + k**2)
        assert pair_mass_sq != (2 * mass)**2
        assert Q(-k, energy) - Q(k, energy) < 0
    print("diagonal placements", cases, "missing buffer rejected, three shell pairs")


def coefficients(n):
    poly = [0] * (n + 1)
    for j in range(n + 1):
        if 8 * j >= 5 * n:
            for i in range(j, n + 1):
                poly[i] += comb(n, j) * comb(n - j, i - j) * (-1)**(i - j)
    assert sum(map(abs, poly)) <= 3**n
    return tuple(poly)


def evaluate(poly, x):
    y = Q(0)
    for a in reversed(poly):
        y = y * x + a
    return y


def filters():
    wrong = 0
    for n in range(1, 11):
        poly = coefficients(n)
        for x in (Q(0), Q(1, 4), Q(1, 2), Q(3, 4), Q(1)):
            # Enumerate Bernoulli strings rather than evaluating a binomial sum.
            ans = sum(x**sum(b) * (1-x)**(n-sum(b))
                      for b in product((0, 1), repeat=n) if 8 * sum(b) >= 5 * n)
            assert evaluate(poly, x) == ans
            assert 0 <= ans <= 1
            d = abs(x - Q(5, 8))
            # (1 - 2d^2/16)^(16n) <= exp(-2nd^2).
            assert abs(ans - int(8*x >= 5)) <= 2 * (1-d*d/8)**(16*n)
            if evaluate(tuple(map(abs, poly)), x) != ans:
                wrong += 1
    assert wrong
    print("filter evaluations", 50, "unsigned expansion rejected in", wrong)


def transition_moments(last):
    # Independent fair spins preserved with correlation 3/4 and 1/4.
    rows = list(product((-1, 1), repeat=2))
    kernel = [[Q((4+3*a*c)*(4+b*d), 64) for c,d in rows] for a,b in rows]
    assert all(sum(row) == 1 for row in kernel)
    def mark(state):
        return state[0] + 2 * state[1]
    f = list(map(mark, rows))
    vals = []
    for _ in range(last + 1):
        vals.append(sum(mark(x)*v for x, v in zip(rows, f)) * Q(1, 4))
        f = [sum(w*v for w,v in zip(row, f)) for row in kernel]
    return vals


def packets():
    # Two independent copies make the disconnected term exact at all times.
    vals = transition_moments(60)
    weights = ((Q(3, 4), Q(1)), (Q(1, 4), Q(4)))
    b = Q(3, 4)**2
    count = 0
    defects = 0
    for n in (2, 5, 8, 15, 25):
        p, q = coefficients(n), coefficients(n+1)
        def gram(a, c, u, v):
            one = sum(x*y*vals[i+j+u+v] for i,x in enumerate(a)
                      for j,y in enumerate(c) if x*y)
            return one * one
        def packet(a, x, y):
            return evaluate(a,x)*evaluate(a,y)
        def spectral(fn):
            return sum(wa*wb*fn(x,y) for x,wa in weights for y,wb in weights)
        for a,c,u,v in product((p,q), (p,q), (0,1), (0,1)):
            obs = gram(a,c,u,v)
            pred = spectral(lambda x,y: packet(a,x,y)*packet(c,x,y)*(x*y)**(u+v))
            assert obs == pred
            if (u or v) and obs != gram(a,c,0,0):
                defects += 1
            count += 1
        derivative = gram(p,p,1,1) - 2*b*gram(p,p,1,0) + b*b*gram(p,p,0,0)
        assert derivative == spectral(lambda x,y: ((x*y-b)*packet(p,x,y))**2)
        assert derivative < spectral(lambda x,y: ((x*y-b)*evaluate(p,x))**2)
        jump = gram(p,p,0,0)+gram(q,q,0,0)-2*gram(p,q,0,0)
        assert jump == spectral(lambda x,y: (packet(p,x,y)-packet(q,x,y))**2)
        assert derivative > 0 and jump > 0
    assert defects
    print("packet pairings", count, "omitted delay rejected in", defects,
          "derivative, second filter and degree jumps tested")


if __name__ == "__main__":
    diagonal()
    filters()
    packets()
