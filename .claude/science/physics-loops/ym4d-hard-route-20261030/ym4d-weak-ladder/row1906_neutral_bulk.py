"""Enclose the 4D bulk neutral depth-one decrement by scalar alias sums."""
import argparse
import ctypes as ct
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations_with_replacement
from math import factorial, prod
import os
from pathlib import Path

import numpy as np

from row1906_balls import P, up
from row1906_charged_rows import limits
from row1906_grid import stored
from row1906_neutral import I, UNIT as REF_UNIT, scalar_symbol
from row1906_shell import emit, roots

UNIT = 1 << 42


def trig(n, grid):
    angles = roots(n*grid//3)
    vals = [((2*P-2*r-2)*UNIT//P, up((2*P-2*r+2)*UNIT, P)) for r, _ in angles]
    ref = [I((2*P-2*r-2)*REF_UNIT//P, up((2*P-2*r+2)*REF_UNIT, P)) for r, _ in angles]
    return np.ascontiguousarray(vals, dtype=np.int64), ref


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('size', type=int)
    parser.add_argument('--library', type=Path, required=True)
    parser.add_argument('--table', type=Path, required=True)
    args = parser.parse_args()
    limits()
    if args.size < 2 or args.size > 64 or args.size % 2:
        parser.error('use an even size from 2 through 64')
    code = ct.CDLL(str(args.library.resolve()))
    p32, p64 = ct.POINTER(ct.c_int32), ct.POINTER(ct.c_int64)
    val = code.neutral_value
    val.argtypes = [ct.c_int, ct.c_int, p32, p64, p64]
    phases = {n: trig(n, args.size) for n in (3, 9)}
    def value(n, point):
        angles, _ = phases[n]
        coords = np.ascontiguousarray(point, dtype=np.int32)
        result = np.empty(2, dtype=np.int64)
        err = val(n, len(angles), coords.ctypes.data_as(p32), angles.ctypes.data_as(p64),
                  result.ctypes.data_as(p64))
        if err:
            raise ArithmeticError(f'scalar interval input or range failed ({err}) at {n}, {point}')
        return tuple(map(int, result))

    varied = tuple((2*i+1) % (2*args.size) for i in range(4))
    for test in ((1,)*4, varied, (args.size-1,)*4):
        for n in (3, 9):
            a, b = value(n, test)
            ref = scalar_symbol(n, test, phases[n][1])
            if a*REF_UNIT > ref.hi*UNIT or b*REF_UNIT < ref.lo*UNIT:
                raise ArithmeticError('regrouped scalar intervals missed the reference')
        print('both scalar interval implementations agree at', *test, flush=True)
    paths = [Path(__file__), Path(__file__).with_suffix('.c'), args.library,
             Path(__file__).with_name('row1906_shell.py')]
    sig = sha256(b''.join(path.read_bytes() for path in paths)).hexdigest()
    header = f'# row1906 scalar B9 B3 weighted intervals size={args.size} scale={UNIT} producer={sig}'
    points = list(combinations_with_replacement(range(1, args.size, 2), 4))
    first, totals, _ = stored(args.table, header, points, ())
    with args.table.open('a', encoding='ascii') as f:
        for j in range(first, len(points)):
            limits()
            pt = points[j]
            weight = 24//prod(factorial(v) for v in Counter(pt).values())
            row = [weight*x for n in (9, 3) for x in value(n, pt)]
            f.write(' '.join(map(str, (*pt, *row)))+'\n')
            f.flush()
            totals = [x+y for x, y in zip(totals, row)]
            if (j+1) % 100 == 0:
                os.fsync(f.fileno())
                print('saved scalar symmetry representatives', j+1, 'of', len(points), flush=True)
        os.fsync(f.fileno())
    count = (args.size//2)**4
    a, b, c, d = (F(x, count*UNIT) for x in totals)
    dy = F(7, 2)**args.size-1
    tail9, tail3 = F(8*2**40, 1)/dy, F(8*2**28, 1)/dy
    print('weighted endpoint sums', *totals, 'divisor', count*UNIT, flush=True)
    emit('Q B9', (a,b))
    emit('Q B3', (c,d))
    emit('bulk B9', (a-tail9,b+tail9))
    emit('bulk B3', (c-tail3,d+tail3))
    neutral = (a-d-tail9-tail3,b-c+tail9+tail3)
    emit('bulk neutral b1', neutral)
    from row1906_stencil import c_interval
    cl, ch = c_interval()
    lower = ch-F(1,16)-neutral[0]
    upper = cl+F(1,16)-neutral[1]
    print('sufficient charged window, inward millionths',
          up(10**6*lower.numerator,lower.denominator),
          10**6*upper.numerator//upper.denominator, flush=True)
    limits()


if __name__ == '__main__':
    main()
