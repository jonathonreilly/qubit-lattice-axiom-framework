"""TW139. Exact finite checks for the two-spatial-shape implication."""
from fractions import Fraction as Q
from math import factorial

if not __debug__:
    raise RuntimeError("assertions required")


def lo(u):
    assert 0 <= u <= 2
    return sum(u**j / factorial(j) for j in range(9))


def hi(u):
    return lo(u) + u**9 / (factorial(9) * (1 - u / 10))


def ratio_upper(a, d0, d1, L, fixed_L):
    # With fixed L the numerator falls as d grows. With fixed L/d it rises.
    d = d0 if fixed_L else d1
    return (hi(a*L) - 1 - (L/d)*(lo(a*d)-1)) / (lo(a*d0)-1)**2


def check_row(w, h, E, S, a, p, q, d0, d1, lower, upper, tests, goal):
    assert w <= Q(1,32) and h <= Q(1,1600)
    assert 4*(1+h) < lo(Q(3,2)*(1-w))
    assert hi(Q(3,2)*w) <= E and E*w/(1-w) <= S
    assert p <= lo(a)/4 and q <= lo(a*d0)-1
    assert E*(1+h) > hi(a)/4 and p*q*(1+q) > E*h
    forced = (p*q*(1+q)-E*h)**2 / (E*(1+h)-p)
    assert p*q*q + forced > lower > upper > 2*E*h + d1*S*a
    # The leader by itself does not prove the selected bound.
    assert hi(a)/4*(hi(a*d1)-1)**2 < 2*E*h + d0*S*a
    for L, k, ceiling, fixed_L in tests:
        assert L > 2*d1 and ratio_upper(a, d0, d1, L, fixed_L) < ceiling < k
        # At fixed L the coefficients rise in d. With L=j d, use d1 too.
        assert k+1 >= L/d0 and 1+2*k >= L/d0
        price = (1+2*k-L/d1)*E*h + ((k+1)*d1-L)*S*a
        assert price < goal
    return goal


b0, b1 = Q(".06225"), Q(1,16)
assert b0 <= b1-Q(1,4096)
assert lo(Q("1.61")) > 5
assert Q(5,4)*hi(Q("1.61")/(8*(1-Q(1,1024))))-1 < Q(".53")
assert Q(".53")**16 < Q(".000039")
h1 = check_row(Q(1,64), Q(".000039"), Q("1.025"), Q(".0163"),
               Q(".47"), Q(".3999"), Q(".0296"), b0, b1,
               Q(".000586"), Q(".000559"),
               [(5*b1, 11, Q("10.39"), False), (10*b1, 50, Q("49.17"), False)],
               Q(".024"))
assert h1**2 < Q(".000625")
h2 = check_row(Q(1,32), Q(".000625"), Q("1.049"), Q(".03385"),
               Q(".30"), Q(".3374"), Q(".0978"), 5*b0, 5*b1,
               Q(".00500"), Q(".00449"),
               [(Q(3), 55, Q(54), True)], Q(".214"))
assert h2 < Q(1,4)

# The incorrect endpoint in the fixed-L numerator fails its old margin.
a, d = Q(".30"), 5*b0
assert (lo(3*a) - 1 - (3/d)*(hi(a*d)-1)) > Q("53.88")*(hi(a*d)-1)**2

# A geometric mode kills the multiplier 45 instead of 50.
u = Q(".47")*b1
assert lo(10*u)-1-10*(hi(u)-1) > 45*(hi(u)-1)**2

# A two-slope positive sum with zero last increment gives a nonzero
# compensating contribution. Replacing X(1-X) by X-1 would reverse it.
X, Y = Q(6,5), Q(1,2)
p = Q(1,4)
r = p*X*(X-1)/(Y*(1-Y))
U = [p*X**j+r*Y**j for j in range(3)]
assert U[1] == U[2]
assert U[0]-2*U[1]+U[2] >= p*(X-1)**2 + (p*X*(X-1))**2/r
assert r*(Y-1) < 0 < p*X*(X-1)

# Two spectator choices cover precisely the G4 corners.
seeds = {(1,1,1), (1,4,4)}
assert seeds | {(b,c,4) for a,b,c in seeds} == {
    (1,1,1), (1,1,4), (1,4,4), (4,4,4)}
assert 1-4*Q(22,7)/1024 > Q(".98")
assert Q(16,5)*32 == Q(512,5)
print("TW139: 2 tested shapes, 4 G4 corners at 32M, all rational controls passed")
