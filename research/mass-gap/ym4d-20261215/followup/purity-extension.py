"""Exact finite checks for PC135. Python 3.12, -B -W error."""
from fractions import Fraction as F
from itertools import product
from math import isqrt


def h(p, x):
    return p if x else 1-p


def f(p, d, x, y):
    return (1-d)*h(p, y)+d*(x == y)


def q(p, d, x, z, y):
    return (f(p, d, x, y)+f(p, d, z, y))/2


def purity():
    # At p=1/2 choose d for a rational square root of 1-d^2.
    p = F(1, 2)
    for t in (F(1, 8), F(1, 16), F(1, 32)):
        d = 2*t/(1+t*t)
        # The normalized antipode kernel has eigenvalue squares
        # (1 +/- sqrt(1-d^2))/2. Compare to direct path averaging.
        v = (1-t*t)/(1+t*t)
        trace = ((1+v)/2)**2 + ((1-v)/2)**2
        assert 1-trace == d*d/2
        mean = wrong = F(0)
        for x, z, y, w in product((0, 1), repeat=4):
            def factor(u):
                a = (f(p,d,x,u)-f(p,d,z,u))/(2*q(p,d,x,z,u))
                square = 1-a*a
                root = F(isqrt(square.numerator), isqrt(square.denominator))
                assert root*root == square
                return root

            mark = h(p,x)*h(p,z)*factor(y)*factor(w)
            mean += mark*q(p,d,x,z,y)*q(p,d,x,z,w)
            # In this symmetric test use a wrong posterior denominator,
            # replacing 2q by the single source forecast twice.
            def bad_loss(u):
                return ((f(p,d,x,u)-f(p,d,z,u))/(2*f(p,d,x,u)))**2

            wrong += h(p,x)*h(p,z)*q(p,d,x,z,y)*q(p,d,x,z,w)*bad_loss(y)
        assert mean == trace
        # For equal marginals and distinct bits, the two correct squared
        # biases coincide, so the deficit equals their one-site mean.
        assert wrong != 1-trace
    assert F(9,137) > F(88,2025)
    print('Two-row paths agree with normalized trace. Single-source denominator fails.')


def initial_law():
    for r in (1,4,16,64):
        d = F(1,4*isqrt(r))
        active_mass = F(0)
        for x,z in product((0,1), repeat=2):
            left,right = (q(p,d,x,z,1) for p in (F(1,3),F(2,3)))
            assert F(1,4) <= left < right <= F(3,4)
            for u, weight in ((left,1),((left+right)/2,4),(right,1)):
                p = (u-d*(x+z)/2)/(1-d)
                alt = 3*h(p,x)*h(p,z)/(1-d)
                assert alt <= 4*h(u,x)*h(u,z)
                active_mass += weight*(right-left)*alt/6
                a = (f(p,d,x,1)-f(p,d,z,1))/(2*u)
                assert abs(a) <= 2*d
        assert active_mass == 1 and (1-d)*active_mass != 1
        assert 4*r*F(9,32)*d*d == F(9,128)
    print('Initial joint mass and sparse powers exact. Missing Jacobian detected.')


if __name__ == '__main__':
    purity()
    initial_law()
