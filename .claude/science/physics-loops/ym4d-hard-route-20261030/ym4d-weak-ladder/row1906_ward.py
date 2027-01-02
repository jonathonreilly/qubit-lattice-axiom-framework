"""Independent constant-Cartan check of the charged projected odd vertex.

The scalar straight lift lives in Q(sqrt(3)) at middle momentum -pi/2
on all four axes. The resulting sixteen predicted entries are rational
multiples of i. This check does not use charged path moments to predict them.
"""
import argparse
from fractions import Fraction as F
from itertools import product
from pathlib import Path

from row1906_balls import P, library
from row1906_charged_rows import limits
from row1906_shell import Symbols, inner, roots


def mul(a, b):
    x, y = a
    u, v = b
    return x*u+3*y*v, x*v+y*u


def add(a, b):
    return a[0]+b[0], a[1]+b[1]


def scale(a, n):
    return a[0]*n, a[1]*n


def inv(a):
    x, y = a
    n = x*x-3*y*y
    return x/n, -y/n


def prediction():
    zero, one = (F(0), F(0)), (F(1), F(0))
    # The three fine angles are -pi/6, pi/2 and 7pi/6 modulo 2pi.
    angles = [((F(2), F(-1)), (F(1, 3), F(1, 3)), -F(1, 2)),
              ((F(2), F(0)), (F(1, 3), F(0)), F(1)),
              ((F(2), F(1)), (F(1, 3), -F(1, 3)), -F(1, 2))]
    d = [zero]*4
    deriv = [zero]*4
    for q in product(angles, repeat=4):
        a, omega = zero, one
        for x, w, _ in q:
            a = add(a, x)
            omega = mul(omega, mul(w, w))
        ainv = inv(a)
        xprime = 2*q[1][2]/3
        wprime = -xprime/3
        for i in range(4):
            base = scale(mul(mul(omega, mul(q[i][1], q[i][1])), ainv), F(1, 9))
            logprime = add(scale(inv(q[1][1]), (2+2*(i == 1))*wprime),
                           scale(ainv, -xprime))
            d[i] = add(d[i], base)
            deriv[i] = add(deriv[i], mul(base, logprime))
    if len(set(d)) != 1 or any(y for _, y in d+deriv):
        raise ArithmeticError('the rational conjugate sums did not cancel')
    h = 1/d[0][0]
    dh = [-v[0]*h*h for v in deriv]
    rel = -F(1, 2)
    s = sum(dh)/(4*h)+rel/2
    im = []
    for i in range(4):
        row = []
        for j in range(4):
            dw = dh[i]*(i == j)-h*(dh[i]/h+dh[j]/h+rel*((i == 1)+(j == 1))-s)/4
            row.append(-2*dw)
        im.append(row)
    return d[0][0], im


def check(symbols, lib):
    limits()
    d, predicted = prediction()
    for size, index, entries in ((1, 3, [[F(0)]*4 for _ in range(4)]),
                                 (2, 9, predicted)):
        b = inner(symbols, (index,)*4, roots(size), lib)[3]
        distance = sum(F(b.r[i, j])**2+(F(b.i[i, j])-P*entries[i][j])**2
                       for i in range(4) for j in range(4))
        if distance > b.err**2:
            raise ArithmeticError(f'charged Ward vertex prediction missed its ball at size {size}')
    print('charged Ward tests all 16 entries at pi and -pi/2; both match', flush=True)
    print('D at -pi/2', d, 'B0[0,0]/i', predicted[0][0], flush=True)
    limits()


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--library', type=Path, required=True)
    args = parser.parse_args()
    check(Symbols(), library(args.library))
