"""Price the full depth-one quadrature using the checked ternary tree bounds."""
import argparse
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from pathlib import Path

from row1906_charged_rows import limits
from row1906_shell import emit
from row1906_stencil import c_interval, outward


def shell_bound(circle, lift, outer, fine_inverse=2**23, *,
                fold=F(4), waves=2, base_lift=None, base_outer=None):
    """Paired trace and opposite-wave square on |p| <= 1/circle."""
    a, d, e = F(34,3), F(14,3), F(3133,2187)
    base_lift = lift if base_lift is None else base_lift
    base_outer = outer if base_outer is None else base_outer
    linear = (fold/3*(a+d/(3*circle)+e/(3*circle)**2)*base_lift*lift
              +a+d/circle+(e+a/243)/circle**2)
    one = F(1702,2187)+F(6,81)*88
    square = 4*((a+d/2+e/4)*base_lift)**2*fine_inverse
    charged = fold*(one*base_lift**2+2*square)/81+one+12
    neutral = fold*one*base_lift**2/81+one+12
    return waves*248*circle**2*outer*base_outer*linear**2+248*base_outer*(charged+neutral/2)


def bounds():
    # The four tree operators and the factor 13.12 have a separate exact replay.
    mixed_inner = 32*5*2450+27
    if mixed_inner**2+120000**2 >= 411000**2:
        raise ArithmeticError('three-block contour lift bound failed')
    if F(7,2)**8 >= F(17,4)**7 or 218**17*411000**7 >= 2000**24:
        raise ArithmeticError('interpolated lift bound failed')
    middle = F(25,3)
    mixed = middle*660*81*5+26
    outer = max(middle**2*300*81+mixed, mixed+25*1500*81)
    if F(27)*(1+F(12*49,25)) >= 26**2 or outer > 5265026:
        raise ArithmeticError('nine-block contour inverse bound failed')
    curl = F(1312,100)
    mixed_real = F(26,5)+36*curl
    outer_real = max(curl**2+mixed_real, mixed_real+36**2)
    if outer_real >= 1775 or 1775**7*outer >= 5000**8 or 218**23*411000 >= 300**24:
        raise ArithmeticError('near-real inverse norm bound failed')
    real_bound = shell_bound(8,300,5000)
    return outer, real_bound


def sharp_bounds():
    curl = F(1312,100)
    for n, cap in ((3,113),(9,351)):
        t = 1-F(4*(n*n-1),6*n*n)
        if 12*n/t+4/t**2 >= cap:
            raise ArithmeticError('real stiffness from alias moments failed')
    if F(1064,100)**2<113 or F(1874,100)**2<351:
        raise ArithmeticError('real square root enclosure failed')
    field3 = F(26,5)+curl*F(1064,100)
    field9 = F(26,5)+curl*F(1874,100)
    if field3**2+113**2>=185**2 or max(curl**2+field9,351+field9)>=603:
        raise ArithmeticError('real three- and nine-block bounds failed')
    def projected(r):
        return 1+12/(r-1)**2
    for r, pos, neg in ((F(7,2),F(171,100),F(496,100)),
                        (F(17,4),F(147,100),F(465,100))):
        if projected(r)>=pos**2 or projected(1/r)>=neg**2:
            raise ArithmeticError('one-sided axial projection bound failed')
    mixed3 = F(263,10)*F(465,100)*2450+27
    last3 = F(147,100)*F(465,100)*4800
    if mixed3**2+last3**2 >= 305000**2:
        raise ArithmeticError('sharpened ternary contour lift bound failed')
    w = F(241,30)
    pos,neg = F(171,100),F(496,100)
    blocks = (w*w*300*81,w*660*81*pos+26,w*660*81*neg+26,pos*neg*1500*81)
    outer = 2950000
    if sum(v*v for v in blocks)>=outer**2 or 185**17*305000**7>=1620**24:
        raise ArithmeticError('projected contour blocks or interpolation failed')
    if (F(7,3)**3<=F(7,2)**2 or F(24,23)>=F(21,20)
            or 603**7*outer>=1800**8 or 185**23*305000>=255**24):
        raise ArithmeticError('Fourier or near-real interpolation bound failed')
    real = shell_bound(8,255,1800,fold=F(21,20),waves=1,base_lift=185,base_outer=603)
    return outer, real


def one_axis_price(m, previous=False):
    outer, _ = bounds() if previous else sharp_bounds()
    # log(1-1/d) <= -1/d ensures room in the outer tube for the p circle.
    def cost(d):
        radius = F(7,2)*(1-F(1,d))
        norm = (shell_bound(d,2000,outer) if previous else
                shell_bound(d,1620,outer,fold=F(7,3),waves=1))
        return 2*norm/(radius**m-1)
    return min((cost(d),d) for d in range(8,129))


def midpoint_rows(table, size, producer=None):
    records = {}
    archived_six = (size == 6 and sha256(table.read_bytes()).hexdigest()
                    == '76819f826b0e501b6c5cd889713210d65b27df7bb647e092eeaa21a336cd2323')
    with table.open(encoding='ascii') as f:
        header = next(f)
        if not header.startswith(f'# row1906 projected midpoint size={size} scale='):
            raise ValueError('incorrect tensor header')
        scale = int(header.split('scale=',1)[1].split()[0])
        if producer is not None and not archived_six and header.rstrip().rsplit('=',1)[1]!=producer:
            raise ValueError('embedded grid has a different producer')
        rows = (line for line in f if not (archived_six and line.startswith('# producer ')))
        for point in product(range(1,size,2), repeat=4):
            data = tuple(map(int,next(rows).split()))
            if len(data)!=8 or data[:4]!=point or data[4]>data[5] or data[6]>data[7]:
                raise ValueError('incomplete, unordered, or reversed tensor row')
            records[point] = data[4:]
        if next(rows,None) is not None or scale <= 0:
            raise ValueError('incorrect tensor coverage or scale')
    return records, scale


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('table',type=Path,nargs='?')
    parser.add_argument('--previous',action='store_true',help='replay the first tree-stencil prices')
    args = parser.parse_args()
    limits()
    outer, real = bounds() if args.previous else sharp_bounds()
    c_lo, c_hi = c_interval()
    known_lo, known_hi = F(73917982,10**9), F(73953651,10**9)
    low_edge, high_edge = c_lo-F(1,16), c_hi+F(1,16)
    low_fail = outward(low_edge-known_hi,10**6,True)
    high_fail = outward(high_edge-known_lo,10**6,False)
    if low_fail+known_hi >= low_edge or high_fail+known_lo <= high_edge:
        raise ArithmeticError('failure thresholds must separate strictly')
    print('Wilson vector guaranteed failure at or below / at or above, millionths',
          int(10**6*low_fail),int(10**6*high_fail))
    k7 = F(800,1053)
    emit('K7 identity-branch bare entry',(F(758187368,10**9)+k7,F(790770219,10**9)+k7))
    emit('K7 identity-branch depth one minus Wilson vector',
         (known_lo+k7/81,known_hi+k7/81))
    print('sufficient Wilson vector for fixed K7 depth-one centre, inward millionths',
          int(10**6*outward(c_hi-F(1,16)-known_lo-k7/81,10**6,False)),
          int(10**6*outward(c_lo+F(1,16)-known_hi-k7/81,10**6,True)))
    print('outer contour inverse upper bound',outer)
    print('real absolute shell bound rounded up to integer',-((-real.numerator)//real.denominator))
    first = None
    for m in range(56,93,2):
        tail,d = one_axis_price(m,args.previous)
        if first is None and 4*tail<F(1,16):
            first=m
        if first is not None and m in (first,first+2,first+4,88,92):
            print('tensor',m,'circle denominator',d,'folded count',(m//2)**4,flush=True)
            emit('absolute full tensor tail',(F(0),4*tail))
            lo, hi = c_hi-F(1,16)+4*tail, c_lo+F(1,16)-4*tail
            print('passing midpoint window, inward millionths',
                  int(10**6*outward(lo,10**6,False)),int(10**6*outward(hi,10**6,True)))
    if first is None:
        raise ArithmeticError('no passing price in tested range')
    tail,d = one_axis_price(first-2,args.previous)
    if 4*tail < F(1,16):
        raise ArithmeticError('lower bracket on tensor size failed')
    print('previous tensor',first-2,'circle denominator',d)
    emit('previous absolute full tensor tail',(F(0),4*tail))
    if args.table is not None:
        records, scale = midpoint_rows(args.table,8)
        lo = F(sum(r[0]+r[2] for r in records.values()),256*scale)
        hi = F(sum(r[1]+r[3] for r in records.values()),256*scale)
        emit('eight-grid full sum',(lo,hi))
        margin = min(lo-(c_hi-F(1,16)),c_lo+F(1,16)-hi)
        print('eight-grid distance from nearer window edge, downward billionths',
              int(10**9*outward(margin,10**9,True)))
        error = 4*one_axis_price(8,args.previous)[0]
        lo,hi = max(lo-error,-real), min(hi+error,real)
        if lo>hi:
            raise ArithmeticError('real-bound and tensor enclosures are disjoint')
        print('full SU2 bulk outward integer endpoints',lo.numerator//lo.denominator,
              -((-hi.numerator)//hi.denominator))
    limits()


if __name__ == '__main__':
    main()
