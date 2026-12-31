"""RA313. Exact scalar enclosures, including a wrong independent-pin control."""
from fractions import Fraction as F


def certify(j, lo, hi, slope, n=50000):
    # On [a/n, (a+1)/n], use the decreasing numerator term at the
    # right, the linear term at the left and the larger denominator.
    # Bound (1-phi)/x by its endpoint numerator and the smaller x.
    scale = (n*n)**j
    found = False
    for a in range(n):
        b = a + 1
        tail = (n*n-b*b)**j
        assert lo.denominator * (2*a*n*scale+n*n*tail) > lo.numerator * (n+b)**2*scale
        if hi.denominator*(2*b*n*scale+n*n*tail) < hi.numerator*(n+b)**2*scale:
            found = True
        if j*b*slope.denominator <= n*slope.numerator:
            continue  # (1-phi)/x <= j x by Bernoulli.
        assert a > 0
        assert n*(scale-tail)*slope.denominator <= a*scale*slope.numerator
    assert found
    print("enclosed", j, lo, hi, "slope upper", slope)


certify(16,F(4387,10000),F(4389,10000),F(261,100))
certify(64,F(3235,10000),F(3239,10000),F(514,100))
for a, minimum in ((F(261,100),F(2,5)), (F(514,100),F(272,1000))):
    assert 2*a/(1+a)**2 > minimum
assert F(8,25) < F(15,16)**16 < F(2,5)
assert F(1,2)**16 < F(8,25) < F(4387,10000) < F(1,2)
for x in (F(1,5), F(5,12), F(1)):
    p = x/(1+x)
    for j in (1,4,16,64):
        target = (2*x+(1-x*x)**j)/(1+x)**2
        assert target == 2*p*(1-p)+(1-p)**2*(1-x*x)**j
        for n in (64,512):
            k = (n*x-1)/(n-1)
            exact = 2*p*(1-p)+(1-p)**2*(1-F(1,n))*(1-k*k)**j
            assert abs(exact-target) <= F(1,n)+F(2*j,n-1)
print('RA313 sharp blocks and adverse redraw controls passed')

tau = F(100,261)
delta = F(1,20)
dstar = F(1,800)
assert dstar < min(delta*tau, delta**2 * tau * (1+tau))
for z in [F(799,3200),F(1,2)]:
    margin = 2*z*(1-z)-F(7,20)
    assert margin > 0
    assert margin**2 * tau**2 * (1-dstar)**2 > 4*dstar*z**3
term = F(1)
lower = term
for i in range(1, 13):
    term *= 2559*dstar/i
    lower += term
assert (F(261,100)/F(13,20)-1)/lower < F(1,8)
assert 79*F(9,8)**2 < 100
print('RA313 sign weights and reduced aspect passed')
