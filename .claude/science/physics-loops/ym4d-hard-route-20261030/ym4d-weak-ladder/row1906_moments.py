"""Signed Fourier moments of the *unit* nine-block row for the SU(2) bulk trace.

A matrix entry has six integer numerators: the flat row, three moments of
the charged first vertex, and the p^2 terms of the paired charged and
neutral second vertices. Divide the six columns by scale times
(1, N, N^2, 2*N^3, N^4, N^4); multiply the first-moment entry by i
and negate the second-moment entry inside B=A+pD+p^2E. The first
vertex is iB. A one-stage row has scale DEN; a two-stage row DEN^2.
"""
from collections import defaultdict
from functools import lru_cache
from itertools import permutations
from math import factorial

from row1906_charged_rows import CELL, DEN, ZERO, limits, shift


def add(row, link, values):
    acc = row[link]
    for j, v in enumerate(values):
        acc[j] += v


@lru_cache(maxsize=8)
def stage(axis, mesh):
    """Incoming links have length mesh in fine units. Output root is zero."""
    if mesh not in (1, 3):
        raise ValueError('supported incoming spacings are 1 and 3')
    slots = defaultdict(lambda: [0]*6)
    unit = 6*mesh**4 if axis in (0, 1) else 0
    for offset in CELL:
        limits()
        steps = tuple((j+1)*v for j, v in enumerate(offset) if v)
        multiplicity = factorial(4)//factorial(len(steps))
        for legs in permutations(steps):
            x = ZERO
            f0 = f1 = f2 = 0
            chain = []
            for step in legs+(axis+1,)*3+tuple(-s for s in reversed(legs)):
                mu = abs(step)-1
                sign = 1 if step > 0 else -1
                base = x if sign > 0 else shift(x, mu, -mesh)
                h0 = sign*mesh if mu == 1 else 0
                h1 = h0*base[0]
                h2 = h0*base[0]**2 + (sign*mesh*(mesh**2-1)//12 if mu == 1 else 0)
                chain.append(((base, mu), sign, 2*f0+h0, 2*f1+h1, 2*f2+h2))
                f0 += h0
                f1 += h1
                f2 += h2
                x = shift(x, mu, sign*mesh)
            if f0 != 3*mesh*(axis == 1):
                raise ArithmeticError('path endpoints do not match')
            for link, sign, d0, d1, d2 in chain:
                m0, m1, m2 = d0-f0, d1-f1, d2-f2
                w = sign*multiplicity
                add(slots, link, (w, w*m0, w*m1, w*m2,
                                  w*(unit-m1*m1+m0*m2), w*(unit-f1*f1)))
    return {k: tuple(v) for k, v in slots.items() if any(v)}


def combined_row(axis):
    """Sum the two independent path laws conditional on their shared middle link."""
    out = defaultdict(lambda: [0]*6)
    for (origin, mu), (w, a, b, c, ch, ne) in stage(axis, 3).items():
        limits()
        x = origin[0]
        for (offset, nu), (v, d, e, f, ci, ni) in stage(mu, 1).items():
            f += 2*x*e+x*x*d
            e += x*d
            pos = tuple(t+u for t, u in zip(origin, offset))
            add(out, (pos, nu), (w*v, a*v+w*d, b*v+w*e, c*v+w*f,
                                 ch*v+w*ci-2*b*e+a*f+c*d, ne*v+w*ni))
    return {k: tuple(v) for k, v in out.items() if any(v)}


def main():
    """Compare both charged jets with the affine-field implementation, link by link."""
    from fractions import Fraction
    from row1906_charged_rows import composite_row, origin_row
    for N in (3, 9):
        for axis in range(4):
            limits()
            moments = stage(axis, 1) if N == 3 else combined_row(axis)
            affine = origin_row(axis, 1) if N == 3 else composite_row(axis)
            for link in moments.keys() | affine.keys():
                w, a, b, c, ch, _ = moments.get(link, (0,)*6)
                flat, first, second = affine.get(link, (0, 0, 0))
                if w != flat or b != first:
                    raise ArithmeticError(f'wrong charged flat or first jet at {N}, {axis}, {link}')
            if axis == 2:
                h = (N-1)//2
                entry = moments[((h, h, h, 0), axis)]
                predicted = (1, 2, 1, 1, 0, 0) if N == 3 else (1, 8, 16, 56, 110, 0)
                scale = DEN if N == 3 else DEN**2
                face = 27 if N == 3 else 729
                if tuple(Fraction(v, scale) for v in entry) != tuple(Fraction(v, face) for v in predicted):
                    raise ArithmeticError('charged Fourier moments of the face bond differ')
            print('N', N, 'axis', axis, 'six-column entries', len(moments),
                  'charged affine checks passed')
    limits()


if __name__ == '__main__':
    main()
