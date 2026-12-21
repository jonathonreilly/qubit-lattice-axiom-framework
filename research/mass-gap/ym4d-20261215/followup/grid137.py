"""Finite rational checks for GR137. No measurements of Wilson observables."""
from fractions import Fraction as F
from itertools import product
from math import comb, factorial


def exp_interval(x):
    x = F(x)
    assert 0 <= x <= 4
    lo = sum(x**i/factorial(i) for i in range(25))
    return lo, lo + x**25 / factorial(25) / (1-x/26)


def potential():
    # Certify inequalities used on both sides of r=1/8 and the clipping threshold.
    assert exp_interval(F(5,4))[1] < F(7,2)
    assert exp_interval(F(7,2))[1] < F(9,2)*9
    assert 1+F(16,7) < F(7,2)
    e2, e2_hi = exp_interval(2)
    assert e2_hi < 8 < exp_interval(F(208,100))[0]
    assert F(9,8)*(F(208,100)-F(7,8))/F(7,8)**2 < F(178,100) < e2/4
    assert F(14,5)/(1-1/e2) < F(324,100)
    assert (1-F(324,100*31))**2 > F(4,5)
    # Verify the tangent estimate with direct exponential intervals, including r=0.
    for x in (F(1,4), F(1), F(5,4), F(7,2), F(4)):
        for r in (F(0), F(1,8), F(1,2), F(7,8), F(9,8), F(2), F(4)):
            if r*x > 4:
                continue
            c = 1+(1-r)*x
            a, b = exp_interval(x)
            upper = 1/exp_interval(r*x)[0] - min(c/a,c/b)
            assert upper < (r-1)**2/(1+r)
    # A constant below two cannot replace the factor 2B in this argument.
    assert 1-5/exp_interval(4)[0] > F(9,10)


def boxes():
    endpoints = (1, 32)
    triples = {tuple(sorted((k,b,c))) for k,b,c in product(endpoints, repeat=3)}
    assert len(triples) == 4
    needed = set()
    for corner in product(endpoints, repeat=3):
        current = list(corner)
        price = F(0)
        for j, side in enumerate(corner):
            if side != 1:
                continue
            price += F(corner[0]*corner[1]*corner[2],4*current[0]*current[1]*current[2])
            for k in endpoints:
                box = current.copy()
                box[j] = k
                needed.add(tuple(sorted(box)))
            current[j] = 32
        assert price <= F(8,31)
    assert needed == triples
    assert (1, 32, 32) in needed and (1, 12, 32) not in needed
    h = F(1,4**8)
    assert h*h < F(1,10**5)
    assert (1+h)*exp_interval(F(8,31)*h)[1] < 1+2*h
    # The 31-to-32 estimate uses exactly two endpoints.
    a, h = F(1,20), F(1,10**5)
    assert exp_interval(31*a)[0] > 4*(1+h)
    assert (5-4*(1+h))/2 > 8*a+4*h
    q = exp_interval(a)[1]
    assert q*16 < 17 and q/2 < F(53,100) and q*(1+h) < F(107,100)
    assert F(53,100)**29*F(17**2,2) < F(1,1000)
    assert 4-F(32,31000) > F(107,100)+F(32,31000)*h
    # Nonnegative polynomial certificate for 31 X^32 - 32 X^31 + 1.
    coefficients = [0]*33
    for i in range(31):
        for j, c in enumerate((1,-2,1)):
            coefficients[i+j] += c*(i+1)
    assert coefficients == [1]+[0]*30+[-32,31]
    assert comb(32,2)-F(32,31)*comb(31,2) == 16


def extension():
    h = F(1,2**22)
    assert (1+h)*exp_interval(h/2)[1] < 1+F(151,100)*h
    growth = F(1024,1000)
    assert exp_interval(F(93,4096))[1] < growth
    frac = (64-1)/F(31,2)-4
    assert frac == F(2,31)
    def extend(a,b,c,j):
        return a+j*(b-a)+sum((j-1-i)*growth*(a-2*b+c) for i in range(j-1))
    bounds = []
    for a,b,c in product((0,1), repeat=3):
        if a-2*b+c < 0:
            continue
        bounds.append((1-frac)*extend(a,b,c,4)+frac*extend(a,b,c,5))
    assert max(bounds) < 10
    assert max(bounds) > 9  # dropping the partial step and using a unit slope loses control
    assert 10*F(151,100) < 16
    eps = 2*F(1,4)**8
    assert 16**2*eps**2 == h
    for j in range(9):
        assert eps == F(1,16**3*8**(2**j))
        eps = 16**3*eps**2
    # Distinct slips in a shorter warm-up violate the smallness or recurrence budget.
    assert 16**3*2*F(1,4)**6 >= 1
    assert 16**2*(2*F(1,4)**7)**2 > h


if __name__ == "__main__":
    potential()
    boxes()
    extension()
    print("GR137 clipping, four-box coverage and growth controls passed")
