"""Enclose the full charged rooted-ghost contribution with a tensor midpoint rule."""
import argparse
import ctypes as ct
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations, combinations_with_replacement, product
from math import factorial, isqrt, prod
import os
from pathlib import Path

import numpy as np

from row1906_balls import P, up
from row1906_charged_rows import limits
from row1906_grid import stored
from row1906_neutral import I, ONE, UNIT
from row1906_shell import emit, roots

Q = 1 << 46
SCALE = 10**12
PAIRS = list(combinations(range(4), 2))
ERROR = (400,)+(6000,)*4+(100000, 40000, 220000, 220000, 1100000)*6


def phases(n, m):
    # Half-angle roots extend the earlier circle table. Bound each new sine
    # and each 2-2*cos to one unit at Q before conversion to native integers.
    base = roots(n*m//6)
    period = 2*len(base)
    hscale = 256*Q
    out = []
    for j in range(period):
        c = base[j % len(base)][0]
        def half(sign, negative):
            v = P+sign*c
            lo = isqrt(max(0, (v-1)*hscale**2//(2*P)))
            hi = isqrt(max(0, (v+1)*hscale**2//(2*P)))+1
            return (-hi, -lo) if negative else (lo, hi)
        cl, ch = half(1, period < 4*j < 3*period)
        sl, sh = half(-1, 2*j > period)
        row = []
        for lo, hi in ((2*hscale-2*ch, 2*hscale-2*cl), (sl, sh)):
            mid = round(F((lo+hi)*Q, 2*hscale))
            if max(mid*hscale-lo*Q, hi*Q-mid*hscale) > hscale:
                raise ArithmeticError('half-angle centre exceeds one unit')
            row.append(mid)
        out.append(row)
    return np.ascontiguousarray(out, dtype=np.int64)


def box(x, error=1):
    return I((int(x)-error)*(UNIT//Q), (int(x)+error)*(UNIT//Q))


def projected(n, point, angles, moment):
    raw = np.empty(35, dtype=np.int64)
    coords = np.ascontiguousarray(point, dtype=np.int32)
    p64, p32 = ct.POINTER(ct.c_int64), ct.POINTER(ct.c_int32)
    code = moment(n, len(angles), coords.ctypes.data_as(p32),
                  angles.ctypes.data_as(p64), raw.ctypes.data_as(p64))
    if code:
        raise ArithmeticError(f'high-alias moment range {code} at {n}, {point}')
    vals = [box(v, e*(n**4-1)) for v, e in zip(raw, ERROR)]
    h = vals[0]
    a0 = sum((box(angles[q, 0]) for q in point), I(0))
    s = [box(angles[q, 1]) for q in point]
    v = ONE/(1+a0*h)
    a, d = h*v, -a0*v
    aa, bb, dd = a.square(), v.square(), d.square()
    ab2, db2, d3 = a*bb, d*bb, d*dd
    total = I(0)
    for k, (i,j) in enumerate(PAIRS):
        base, g2, giij, gjji, g4 = vals[5+5*k:10+5*k]
        x, y, z, w = s[i], vals[1+i], s[j], vals[1+j]
        p, cross, r = x*z, x*w+y*z, y*w
        two = gjji*(bb*x+dd*y) + giij*(bb*z+dd*w) + dd*g2.square()
        three = g2*(ab2*p+db2*cross+d3*r)
        four = (aa*p+bb*cross+dd*r).square()-2*bb*p*r
        total += base+4*d*g4+2*two+4*three+four
    return 64*total/(6*n**4)


def direct_three(point, angles):
    # One plane at an equal-coordinate point. Multiply the whole 81-by-81
    # compressed inverse on its original alias basis without the rank-two trace.
    step = len(angles)//3
    ds, sn = [], []
    for digits in product(range(3), repeat=4):
        q = [(v+step*j) % len(angles) for v,j in zip(point, digits)]
        ds.append(ONE/sum((box(angles[t,0]) for t in q), I(0)))
        sn.append([box(angles[q[h],1]) for h in (0,1)])
    inv = ONE/sum(ds,I(0))
    x = [[(di if i==j else I(0))-di*dj*inv for j,dj in enumerate(ds)]
         for i,di in enumerate(ds)]
    total = I(0)
    for i in range(len(ds)):
        for j in range(i+1):
            a = sum((u*v*s[0] for u,v,s in zip(x[i],x[j],sn)), I(0))
            total += (1 if i==j else 2)*a.square()*sn[i][1]*sn[j][1]
    return 64*total/81


def strip_norm(n):
    # The two directed finite gap bounds below are verified before use.
    d = 1010 if n == 9 else 40
    y = F(1, 4*n)
    loss = d*y*y/(1-y*y)
    shear = 1+y*y/(2*(1-y*y))+y*(isqrt(d)+1)/(1-y*y)
    return F(64, n**4)*shear**2/(1-loss)**4*(d*d+(n**4-1)*F(n**4,81))


def gap_check(n, angles):
    step = len(angles)//n
    x = [max(0,int(angles[step*i,0])-1) for i in range(n)]
    total = highest = 0
    for p in product(range(n), repeat=4):
        if any(p):
            b = up(8*Q*10**6, sum(x[j] for j in p))
            total += b
            highest = max(highest,b)
    limit = 1010 if n==9 else 40
    if total+highest >= 8*limit*10**6:
        raise ArithmeticError('the strip exceeds the checked killed gap')
    print('block', n, 'inverse gap for I-P, upward millionths', total+highest, flush=True)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('size', type=int)
    p.add_argument('--library', type=Path, required=True)
    p.add_argument('--table', type=Path, required=True)
    p.add_argument('--max-new', type=int)
    args = p.parse_args()
    m = args.size
    if m < 4 or m > 168 or m % 4:
        p.error('use a multiple of four from 4 through 168')
    limits()
    code = ct.CDLL(str(args.library.resolve()))
    moment = code.ghost_moments
    moment.argtypes = [ct.c_int, ct.c_int, ct.POINTER(ct.c_int32),
                       ct.POINTER(ct.c_int64), ct.POINTER(ct.c_int64)]
    tables = {n: phases(n,m) for n in (3,9)}
    for n in (3,9):
        gap_check(n,tables[n])
    test = (m-1,)*4
    left, right = projected(3,test,tables[3],moment), direct_three(test,tables[3])
    if left.hi < right.lo or right.hi < left.lo:
        raise ArithmeticError('charged trace disagrees with the 81-row direct product')
    print('full 81-row direct product agrees at', *test, flush=True)
    paths = [Path(__file__), Path(__file__).with_suffix('.c'), args.library,
             Path(__file__).with_name('row1906_shell.py'), Path(__file__).with_name('row1906_neutral.py')]
    sig = sha256(b''.join(path.read_bytes() for path in paths)).hexdigest()
    header = f'# row1906 positive ghost sizes nine and three at m={m} scale={SCALE} producer={sig}'
    points = list(combinations_with_replacement(range(1,m,2),4))
    first, totals, _ = stored(args.table,header,points,())
    end = len(points) if args.max_new is None else min(len(points), first+args.max_new)
    with args.table.open('a',encoding='ascii') as f:
        for i in range(first,end):
            limits()
            pt = points[i]
            weight = 24//prod(factorial(a) for a in Counter(pt).values())
            row = []
            for n in (9,3):
                g = projected(n,pt,tables[n],moment)
                row += [weight*(g.lo*SCALE//UNIT),weight*up(g.hi*SCALE,UNIT)]
            totals = [x+y for x,y in zip(totals,row)]
            f.write(' '.join(map(str,(*pt,*row)))+'\n')
            if (i+1)%250 == 0:
                f.flush()
                os.fsync(f.fileno())
            if (i+1)%5000 == 0:
                print('saved ghost representatives',i+1,'of',len(points),flush=True)
        f.flush()
        os.fsync(f.fileno())
    if end == len(points):
        a,b,c,d = (F(x,SCALE*(m//2)**4) for x in totals)
        exp_lower = sum((F(m,4)**j/factorial(j) for j in range(3*m+1)),F(0))
        tail = 8*(strip_norm(9)+strip_norm(3))/(exp_lower-1)
        print('weighted endpoint sums',*totals,'divisor',SCALE*(m//2)**4)
        emit('Q rooted ghost', (a-d,b-c))
        emit('absolute ghost tail', (F(0),tail))
        lower, upper = a-d-tail, b-c+tail
        emit('full bulk rooted ghost', (lower,upper))
        if upper < F(107852783,110075314176) or lower > F(185785763,10**9):
            raise ArithmeticError('bulk answer misses the independent killed-walk bound')
        # These two outward neutral endpoints are in the recorded 48-point run.
        other = (lower+F(487564,10**9),upper+F(487703,10**9))
        emit('full bulk ghost plus neutral', other)
        from row1906_stencil import c_interval
        cl, ch = c_interval()
        vl, vh = ch-F(1,16)-other[0], cl+F(1,16)-other[1]
        print('sufficient charged vector window, inward millionths',
              up(10**6*vl.numerator,vl.denominator),10**6*vh.numerator//vh.denominator)
    limits()


if __name__=='__main__':
    main()
