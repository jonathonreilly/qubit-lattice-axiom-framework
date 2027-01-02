"""Exact charged differential of the hard one- and two-stage path means.

The Cartan background is A_2(x)=F*x_1 in fine units. The sparse row at
depth two maps actual fine link variations to one final bond. A jet stores
v(0), v'(0)/i, v''(0). Only integer weights are needed. Run under the
shared numeric lease and the adjacent ym4d-weak-charged/guard.py.
"""
from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from itertools import permutations
from math import factorial
import os
from pathlib import Path
import resource
import sys
import time

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'ym4d-weak-charged'))
from stencil import CELL, DEN, ZERO, shift


STOP_EPOCH = int(os.environ.get('ROW1906_STOP_EPOCH', 0))


def limits():
    if STOP_EPOCH and time.time() >= STOP_EPOCH:
        raise SystemExit('Stopped at the requested wall-clock deadline.')
    if sys.platform != 'darwin' or os.getpriority(os.PRIO_PROCESS, 0) < 10:
        raise SystemExit('Use the macOS guard at low priority.')
    if os.getloadavg()[0] > 8 or resource.getrusage(resource.RUSAGE_SELF).ru_maxrss >= 1_900_000_000:
        raise SystemExit('Stopped at the load or memory limit.')


def multiply(a, b):
    x, y, z = a
    u, v, w = b
    return x*u, y*u+x*v, z*u-2*y*v+x*w


def add_to(row, key, values, weight=1):
    v = row[key]
    for i in range(3):
        v[i] += weight*values[i]


def phase(a):
    return 1, a, -a*a


def angle(x, axis, mesh):
    return mesh*x[0] if axis == 1 else 0


@lru_cache(maxsize=12)
def origin_row(axis, mesh, normalized=True):
    """One ternary row with incoming spacing mesh, based at zero, in units 1/DEN."""
    row = defaultdict(lambda: [0, 0, 0])
    mean_square = 0
    for offset in CELL:
        steps = tuple((i+1)*v for i, v in enumerate(offset) if v)
        weight = factorial(4)//factorial(len(steps))
        for legs in permutations(steps):
            x, total = ZERO, 0
            entries = []
            word = legs+(axis+1,)*3+tuple(-s for s in reversed(legs))
            for step in word:
                mu = abs(step)-1
                sign = 1 if step > 0 else -1
                base = x if sign > 0 else shift(x, mu, -mesh)
                a = angle(base, mu, mesh)
                entries.append((base, mu, sign, 2*total+sign*a))
                total += sign*a
                x = shift(x, mu, sign*mesh)
            mean_square += weight*total**2
            for base, mu, sign, d in entries:
                add_to(row, (base, mu), phase(d-total), sign*weight)
    # At this root the blocked angle is zero. The formula tests the actual
    # path law before using it in the second derivative of the unit row.
    if mean_square != DEN*(6*mesh**4 if axis in (0, 1) else 0):
        raise ArithmeticError('wrong path variance')
    if normalized:
        for v in row.values():
            v[2] += (mean_square//DEN)*v[0]
    return {k: tuple(v) for k, v in row.items() if any(v)}


def translated_row(origin, axis, mesh, normalized):
    """Translate a row in Landau gauge, in symmetric link frames."""
    for (offset, mu), v in origin_row(axis, mesh, normalized).items():
        x = tuple(a+b for a, b in zip(origin, offset))
        # A flat added connection origin[0] in direction 2 changes
        # d_i-f by the displacement of twice the insertion midpoint.
        power = origin[0]*(2*offset[1]+mesh*(mu == 1)-3*mesh*(axis == 1))
        yield (x, mu), multiply(v, phase(power))


def composite_row(axis, inner_unit=True, outer_unit=True):
    """Two ternary derivatives by sparse multiplication, in units 1/DEN^2."""
    out = defaultdict(lambda: [0, 0, 0])
    for (x, mu), a in origin_row(axis, 3, outer_unit).items():
        limits()
        for link, b in translated_row(x, mu, 1, inner_unit):
            add_to(out, link, multiply(a, b))
    return {k: tuple(v) for k, v in out.items() if any(v)}


def gauge_columns(row, mesh=1):
    """Compose with the charged site gradient in symmetric fine-link frames."""
    out = defaultdict(lambda: [0, 0, 0])
    for (x, mu), v in row.items():
        a = angle(x, mu, mesh)
        add_to(out, x, multiply(v, phase(-a)))
        add_to(out, shift(x, mu, mesh), multiply(v, phase(a)), -1)
    return {k: tuple(v) for k, v in out.items() if any(v)}


def main():
    limits()
    for axis in range(4):
        for n, row, scale in ((3, origin_row(axis, 1), DEN),
                              (9, composite_row(axis), DEN**2)):
            expected = {ZERO: (scale, 0, 0), shift(ZERO, axis, n): (-scale, 0, 0)}
            if gauge_columns(row) != expected:
                raise ArithmeticError(f'charged gauge identity failed at N={n}, axis={axis}')
            if axis == 2:
                coordinate = (n-1)//2
                link = ((coordinate, coordinate, coordinate, 0), axis)
                predicted = (1, 1, -2) if n == 3 else (1, 16, -338)
                denominator = 27 if n == 3 else 729
                if tuple(F(a, scale) for a in row[link]) != tuple(F(a, denominator) for a in predicted):
                    raise ArithmeticError('charged face-bond moment test failed')
            print('N', n, 'axis', axis, 'fine-link columns', len(row),
                  'all gauge columns agree through order two')
    # A direct check of the omission at the inner unit mean. A pure gauge
    # supported at the root should have unit coefficient on this outer edge.
    wrong = gauge_columns(composite_row(0, inner_unit=False))[ZERO]
    if wrong[:2] != (DEN**2, 0) or F(wrong[2], DEN**2) != -F(82, 27):
        raise ArithmeticError('missing inner normalization was not distinguished')
    print('raw inner gauge column, second derivative at root:', F(wrong[2], DEN**2))
    print('row normalization in SU(2) depth-one decrement', -F(4, 729))
    print('with Wilson quartic', F(100, 19683)-F(4, 729))
    limits()


if __name__ == '__main__':
    main()
