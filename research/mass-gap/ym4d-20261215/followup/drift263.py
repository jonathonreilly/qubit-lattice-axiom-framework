"""Rational certificate for the scalar inequality in drift263.md."""
from fractions import Fraction as F
from functools import lru_cache


def partial(x):
    z = (x-1)/(x+1)
    return 2*sum(z**j/j for j in range(1,12,2))


@lru_cache(None)
def cost(x, d):
    if not x:
        return F(0)
    y, k = d/x, 0
    while y >= 2:
        k += 1
        y /= 2
    assert 1 <= y <= 2
    return x*(partial(y)+k*partial(F(2)))


def certificate(mult=6):
    step = F(1, 4000)
    lo, hi = 80, 328
    worst = F(-1)
    for i in range(hi+1):
        for j in range(max(0,lo-2-i),hi-i+1):
            e, o = i*step, j*step
            E, O = e+step, o+step
            u = min(E+O, hi*step)
            l, h = e-O, E-o
            b = max(abs(l),abs(h))
            correction = b*b/(2*(1-b))+(E*E+O*O/mult)/2
            # Lower and upper bounds for (.3+6 L) / D.
            low = (F(3,10)+6*l-6*correction)/(1+l)
            high = (F(3,10)+6*h)/(1+h)
            a = 1-u+low-(F(43,10)+6*h)*E
            c = 1-u-high-(F(43,10)+6*h)*O/mult
            assert min(a,c)>0
            upper = 3*(u-u*u/2+u**3/3)-a*cost(e,1)-c*cost(o,mult)
            worst = max(worst, upper)
    return worst


if __name__ == "__main__":
    bound = certificate()
    print("upper bound rounded upward to millionths", -((-bound*10**6)//1))
    assert bound < -F(1,1000)
    from math import factorial
    # A pure scalar reverses the unsigned drift.
    z = F(1,15)
    assert sum(F(3)**j/factorial(j) for j in range(12)) > 1/z
    assert 3*partial(1+z)+4*z*cost(z,1)/(1+z*z)-3*z/(1+z)>0

    # Allow just a doublet for the odd mass at e=o=1/25.
    x = F(1,25)
    Z, V = 1+2*x, 1+3*x*x/2
    lam = F(3,10)-3*(V-1)
    assert lam > 0
    # log 25 < 3.22 and log 50 < 3.92.
    for p, t in [(25,F(322,100)), (50,F(392,100))]:
        assert sum(t**j/factorial(j) for j in range(22)) > p
    lower = (3*partial(Z)+(4+lam)*(x*cost(x,1)+x*cost(x,2)/2)/V
             -x*F(714,100)/Z+lam*x*partial(F(2)))
    assert lower > F(9,1000)
    print("unsigned scalar and isolated odd doublet reverse the drift")
