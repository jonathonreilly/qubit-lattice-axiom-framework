"""TW139a. Standalone rational checks for the 24M time."""
from fractions import Fraction as Q
from math import factorial

if not __debug__:
    raise RuntimeError("assertions required")


def lo(u):
    assert 0 <= u <= 2
    return sum(u**i / factorial(i) for i in range(9))


def hi(u):
    return lo(u) + u**9 / (factorial(9)*(1-u/10))


def row(t, h0, h, E, S, a, p, q, d0, d1, lower, upper, targets, goal):
    w = Q(t,768)
    assert Q(".2501")**t < h0 <= h
    assert 4*(1+h0) < lo(Q(3,2)*(1-w))
    assert hi(Q(3,2)*w) <= E and E*w/(1-w) <= S
    assert p <= lo(a)/4 and q <= lo(a*d0)-1
    assert E*(1+h) > hi(a*(1+2*d1))/4 and p*q*(1+q) > E*h
    forced = (p*q*(1+q)-E*h)**2 / (E*(1+h)-p*(1+q)**2)
    assert p*q*q + forced > lower > upper > E*(h0+h) + d1*S*a
    for L, k, fixed_L, bound in targets:
        assert L > 2*d1 and k+1 > L/d0
        d = d0 if fixed_L else d1
        numerator = hi(a*L)-1-(L/d)*(lo(a*d)-1)
        assert numerator / (lo(a*d0)-1)**2 < bound < k
        price = (1+k-L/d1)*E*h0 + k*E*h + ((k+1)*d1-L)*S*a
        assert price < goal
        if fixed_L:
            # Replacing the small end price h0 by h loses this certificate.
            assert (1+2*k-L/d1)*E*h + ((k+1)*d1-L)*S*a > Q(1,4)
    return goal


b0, b1 = Q(".04967"), Q(1,20)
assert b0 <= b1-Q(1,3072)
assert lo(Q("1.61")) > Q("5.0004")
assert Q("1.2501")*hi(Q(".161")/(1-Q(1,768)))-1 < Q(".469")
assert Q(".469")**12 < Q(".000114")
h1 = row(12, Q(6,10**8), Q(".000114"), Q("1.025"), Q(".0163"),
         Q(".55"), Q(".4333"), Q(".0276"), b0, b1,
         Q(".000591"), Q(".000566"),
         [(6*b1, 17, False, Q("15.8")), (12*b1, 74, False, Q("73.6"))],
         Q(".037"))
assert h1**2 < Q(".00137")
h2 = row(24, Q(1,10**12), Q(".00137"), Q("1.049"), Q(".03385"),
         Q(".30"), Q(".3374"), Q(".0935"), 6*b0, 6*b1,
         Q(".00463"), Q(".00449"),
         [(Q(3), 60, True, Q("59.3"))], Q(".242"))
assert h2 < Q(1,4)
assert 24*32 == 768 and 24%8 == 0 and Q(16,5)*24 == Q(384,5)
assert hi(Q("1.417"))*Q(".242") < 1
assert lo(Q("1.182"))**2 > Q("10.605")
assert (Q("1.417")-3*Q("2.364")/20)/24 > Q(53,1200)
P = Q(10000,12501)
assert P == 1/(1+Q(".2501")) and P < Q(4,5)
assert (1-5*P/4)*(1-5*(1-P)/4) > Q(1,20000)
assert P**2+(1-P)**2 < Q(".67993")
print("TW139a: 2 tested shapes, 4 corners at 24M, rational bounds passed")
