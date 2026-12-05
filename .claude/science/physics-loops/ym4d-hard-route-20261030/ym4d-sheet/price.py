"""Exact rational evaluation of the longer ordinary-walk and collision prices."""
from fractions import Fraction as Q
from functools import lru_cache
from math import factorial

RHO = Q(154, 225)
KAPPA = 2 + Q(7, 10)*(1 + RHO)
ALPHA = 1 - 3*(1 - RHO)/625
CUT = 29


def ceiling(value):
    return -(-value.numerator // value.denominator)


def reference(i):
    if i < 6:
        return (0, 0, 4, 170, 1428, 51971)[i]
    return 4 + Q(25**i+1, 1296) + 2*5**i + Q(2,125)*(19**i + 5**i)


def winding(m, pair=False):
    if m < 26:
        return 0
    return (1200 if pair else 240)*Q(4,25)**26*8**m


@lru_cache(maxsize=None)
def coefficients(cut=CUT, spectrum=()):
    bound = spectrum.__getitem__ if spectrum else reference
    s = {2*i: 2*(bound(i)+winding(2*i)) for i in range(2, cut)}
    s[6] = 2*168
    collision = 6*5**cut + 16*sum((cut-i)*5**(cut-i-1)*bound(i)
                                   for i in range(2, cut))
    collision += winding(2*cut, pair=True)
    z = {6: 48, 8: 8, 10: 720, 12: 10228, 14: 220000}
    h = {4: 4, 8: 712, 10: Q(2,5)*bound(5), 12: Q(1,3)*bound(6),
         14: min(3219896, Q(2,7)*bound(7))}
    return (s, 2*collision), (z, 2*6585990), (h, 4*6585990)


def prices(x, cut=CUT, spectrum=()):
    w = 25*x*x
    den = 1-ALPHA*w**3
    assert den > 0
    T = (1+w+w*w)/den
    ET = (2*w+4*w*w+6*ALPHA*w**3*T)/den
    forms = []
    for (terms, coeff), degree in zip(coefficients(cut, spectrum), (2*cut, 16, 16)):
        val = sum(n*x**j for j,n in terms.items()) + coeff*x**degree*T
        E = sum(j*n*x**j for j,n in terms.items()) + coeff*x**degree*(degree*T+ET)
        forms.append((val, E))
    (s, es), (z, ez), (h, eh) = forms
    u = s-48*x**6
    eu = es-288*x**6
    assert 2*u < 1
    p = z+u*h/(1-2*u)
    ep = ez+eu*h/(1-2*u)**2+u*eh/(1-2*u)
    return (s,z,h,u,p,KAPPA*ep)


def exponential(z, degree):
    return sum((-z)**j/factorial(j) for j in range(degree+1))


def bessel_ratio(beta):
    t = beta*beta/4
    def bounds(n):
        terms = [Q(1)]
        for j in range(1, 7):
            terms.append(terms[-1]*t/(j*(n+j)))
        low = sum(terms[:6])
        return low, low+terms[6]/(1-t/(7*(n+7)))
    a, b = bounds(1)
    c, d = bounds(2)
    return beta*c/(4*b), beta*d/(4*a)


def optimum(cut, spectrum=()):
    scale = 10**10
    left, right = 1950000000, 1980000000
    while right-left > 1:
        m = (right+left)//2
        if prices(Q(m,scale), cut, spectrum)[-1] < 1:
            left = m
        else:
            right = m
    xl, xr = Q(left,scale), Q(right,scale)
    pl, pr = prices(xl,cut,spectrum), prices(xr,cut,spectrum)
    low = xl*exponential(KAPPA*pr[4],5)
    high = xr*exponential(KAPPA*pl[4],6)
    bl, br = 780000, 800000
    while br-bl > 1:
        m = (bl+br)//2
        if bessel_ratio(Q(m,10**6))[1] < low:
            bl = m
        else:
            br = m
    return left,right,pl,pr,low,high,bl,br


if __name__ == "__main__":
    import sys
    for cut in (list(map(int,sys.argv[1:])) or [CUT]):
        lo,hi,pl,pr,f,g,blo,bhi = optimum(cut)
        print("cut, trial x in ten-billionths, beta in millionths", cut,lo,hi,blo,bhi)
        print("lower integers in billionths, S Z H U P kappa*E(P)")
        print([int(n*10**9) for n in pl])
        print([int(n*10**9) for n in pr])
        print("fugacity interval, billionths", int(f*10**9),ceiling(g*10**9))
        print("r bounds, billionths", ceiling(bessel_ratio(Q(blo,10**6))[1]*10**9),
              int(bessel_ratio(Q(bhi,10**6))[0]*10**9))
