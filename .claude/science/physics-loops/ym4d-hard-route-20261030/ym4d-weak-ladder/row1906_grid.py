"""Checkpoint a positive-orthant tensor midpoint sum of the projected trace.

Run this single process under guard.py and the externally acquired lab lease.
A completed row encloses one actual matrix trace with directed endpoints.
Use an unused scratch TSV for a fresh run. The header binds the inputs.
"""
import argparse
from fractions import Fraction
import os
from math import lcm, prod
from pathlib import Path

from row1906_balls import library, up
from row1906_charged_rows import limits
from row1906_shell import Symbols, emit, projected, roots, source_digest

SCALE = 10**12


def stored(table, header, points, allowed):
    if not table.is_file():
        with table.open('x', encoding='ascii') as f:
            f.write(header+'\n')
            f.flush()
            os.fsync(f.fileno())
        return 0, [0]*4, header.rsplit("=", 1)[1]
    count, totals = 0, [0]*4
    with table.open('rb+') as f:
        actual = f.readline().decode('ascii').rstrip('\n')
        prefix, current = header.rsplit('=', 1)
        if not actual.startswith(prefix+'=') or actual.rsplit('=', 1)[1] not in (current, *allowed):
            raise ValueError('checkpoint has a different size or producer')
        last_producer = actual.rsplit('=', 1)[1]
        while True:
            start = f.tell()
            line = f.readline()
            if not line:
                break
            if not line.endswith(b'\n'):
                # A killed append did not commit this final record. The next
                # run will compute it from its retained alias checkpoints.
                f.seek(start)
                f.truncate()
                break
            if line.startswith(b'# producer '):
                fields = line.decode('ascii').split()
                if len(fields) != 4 or int(fields[2]) != count or fields[3] not in (current, *allowed):
                    raise ValueError('invalid checkpoint producer transition')
                last_producer = fields[3]
                continue
            fields = tuple(map(int, line.split()))
            idx = count
            if (len(fields) != 8 or idx >= len(points) or fields[:4] != points[idx]
                    or fields[4] > fields[5] or fields[6] > fields[7]):
                raise ValueError('invalid point order or interval')
            totals = [x+y for x, y in zip(totals, fields[4:])]
            count += 1
    return count, totals, last_producer


def endpoints(interval):
    a, b = interval
    return a.numerator*SCALE//a.denominator, up(b.numerator*SCALE, b.denominator)


def one_axis_tail(m):
    """Verify the scalar arithmetic of (12b) before pricing the integral."""
    f = Fraction
    internal = f(81,4)
    if (3*136 >= internal**2 or 1+f(49,20)*internal >= 51
            or f(71,50)*internal+f(16,3)*f(26,5) >= 57
            or 408+51**2+57**2 >= 80**2 or (6+80*12)**2+144**2 >= 1000**2):
        raise ArithmeticError('real minimizing lift bound failed')
    if 1240000**2+120000**2 >= 1250000**2 or 1000**2*1250000 >= 11000**3:
        raise ArithmeticError('complex interpolation bounds failed')
    if 6**2*108 >= (64-1)**2:
        raise ArithmeticError('middle tree projection bound failed')
    lift = f(64+6*6,3)
    mixed = lift*660*81*5+51
    outer = max(lift**2*300*81+mixed, mixed+25*1500*81)
    if outer > 35910051:
        raise ArithmeticError('outer inverse block norm failed')
    a, d, e = f(34,3), f(14,3), f(3133,2187)
    inner_y = 11000
    odd = f(4,3)*(a+d/192+e/192**2)*inner_y**2+a+d/64+(e+a/243)/64**2
    even_one = f(1702,2187)+f(6,81)*88
    if odd >= 1840000000 or even_one >= 8 or f(2,243)*88*12**2/9 >= 12:
        raise ArithmeticError('outer or inner vertex bound failed')
    squared = 4*((a+d/2+e/4)*inner_y)**2*2**23
    ch = 4*(even_one*inner_y**2+2*squared)/81+even_one+12
    ne = 4*even_one*inner_y**2/81+even_one+12
    bound = 2*248*64**2*(outer*odd)**2+248*outer*(ch+ne/2)
    if bound >= 2**133:
        raise ArithmeticError('projected strip majorant failed')
    return min(Fraction(2**317, 3**m-1), 2*bound/(f(24,7)**m-1))


def main(projector=projected, digest=source_digest):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('size', type=int)
    p.add_argument('--library', type=Path, required=True)
    p.add_argument('--table', type=Path, required=True)
    p.add_argument('--cache', type=Path)
    p.add_argument('--shape', nargs=4, type=int,
                   help='rectangular tensor sizes with least common multiple equal to size')
    p.add_argument('--integrate-axis', type=int, choices=range(4),
                   help='enclose the continuous integral in this axis using the checked strip bounds')
    p.add_argument('--line-fixed', nargs=3, type=int,
                   help='fix the other axes at three odd midpoint indices in their own grids')
    reuse = p.add_mutually_exclusive_group()
    reuse.add_argument('--embedded-eight', type=Path,
                   help='reuse matching certified nodes from a complete eight-grid with this producer')
    reuse.add_argument('--embedded-six', type=Path,
                   help='reuse matching nodes of the archived or newly produced complete six-grid')
    p.add_argument('--max-new', type=int)
    p.add_argument('--compatible-producer', action='append', default=[],
                   help='permit a checked equivalent producer for earlier rows and alias files')
    args = p.parse_args()
    limits()
    if not 1 <= args.size <= 256 or (args.size != 1 and args.size % 2):
        p.error('use size one or an even grid size from 2 through 256')
    if args.max_new is not None and args.max_new < 1:
        p.error('max-new must be positive')
    # Store a linear ordinal and recover its four base-extent digits on
    # demand. A large requested grid never materializes a list of nodes.
    sizes = tuple(args.shape or [args.size]*4)
    if any(m < 1 or (m != 1 and m % 2) for m in sizes) or lcm(*sizes) != args.size:
        p.error('each axis must be one or even, with the requested common size')
    axis_tail = None
    choices = [range(1,2*max(1,m//2),2) for m in sizes]
    if args.integrate_axis is not None:
        from row1906_price import one_axis_price
        m = sizes[args.integrate_axis]
        axis_tail = min(one_axis_tail(m),one_axis_price(m)[0])
    if args.line_fixed is not None:
        if args.integrate_axis is None:
            p.error('line-fixed requires an integrated axis')
        transverse = [j for j in range(4) if j != args.integrate_axis]
        for axis, midpoint in zip(transverse,args.line_fixed):
            if midpoint not in choices[axis]:
                p.error('fixed indices must be positive folded midpoints in their own grids')
            choices[axis] = (midpoint,)
    class Points:
        def __len__(self):
            return prod(map(len,choices))

        def __getitem__(self, index):
            if not 0 <= index < len(self):
                raise IndexError(index)
            digits = []
            for axis_nodes, size in zip(reversed(choices), reversed(sizes)):
                index, v = divmod(index, len(axis_nodes))
                digits.append(axis_nodes[v]*(args.size//size))
            return tuple(reversed(digits))
    points = Points()
    signature = digest(args.library)
    embedded = {}
    reuse_table = args.embedded_eight or args.embedded_six
    reuse_size = 8 if args.embedded_eight is not None else 6
    reuse_name = 'eight' if reuse_size==8 else 'six'
    if reuse_table is not None:
        if args.line_fixed is None:
            p.error('an embedded grid requires a fixed transverse line')
        from row1906_price import midpoint_rows
        records, old_scale = midpoint_rows(reuse_table,reuse_size,signature)
        if old_scale != SCALE:
            p.error('embedded grid has an incompatible endpoint scale')
        for node, row in records.items():
            if all(v*args.size%reuse_size == 0 for v in node):
                embedded[tuple(v*args.size//reuse_size for v in node)] = row
    shape_label = '' if len(set(sizes)) == 1 else ' shape='+','.join(map(str, sizes))
    if args.line_fixed is not None:
        shape_label += f' axis={args.integrate_axis} fixed='+','.join(map(str,args.line_fixed))
    header = f'# row1906 projected midpoint size={args.size}{shape_label} scale={SCALE} producer={signature}'
    first, totals, previous = stored(args.table, header, points, args.compatible_producer)
    lib, symbols, phases = library(args.library), Symbols(), roots(args.size)
    from row1906_ward import check
    check(symbols, lib)
    if args.cache is not None:
        args.cache.mkdir(parents=True, exist_ok=True)
    end = len(points) if args.max_new is None else min(len(points), first+args.max_new)
    with args.table.open('a', encoding='ascii') as f:
        if first < end and previous != signature:
            f.write(f'# producer {first} {signature}\n')
            f.flush()
            os.fsync(f.fileno())
        for idx in range(first, end):
            limits()
            point = points[idx]
            if point in embedded:
                row = embedded[point]
                print(f'reused exact {reuse_name}-grid momentum',*point,flush=True)
            else:
                c, n = projector(symbols, point, args.size, phases, lib, args.cache, signature, args.compatible_producer)
                row = endpoints(c)+endpoints(n)
            f.write(' '.join(map(str, point+row))+'\n')
            f.flush()
            os.fsync(f.fileno())
            totals = [x+y for x, y in zip(totals, row)]
            print('saved', idx+1, 'of', len(points), *point, flush=True)
    if end == len(points):
        lo, hi, nl, nh = (Fraction(v, SCALE*len(points)) for v in totals)
        emit('grid charged', (lo, hi))
        emit('grid neutral', (nl, nh))
        emit('grid full', (lo+nl, hi+nh))
        if axis_tail is not None:
            emit('absolute one-axis tail', (Fraction(0),axis_tail))
            emit(f'continuous axis {args.integrate_axis}, other axes at their tensor nodes',
                 (lo+nl-axis_tail, hi+nh+axis_tail))
            shared = [embedded[points[i]] for i in range(len(points)) if points[i] in embedded]
            if len(shared)==reuse_size//2:
                ref_lo = Fraction(sum(r[0]+r[2] for r in shared),len(shared)*SCALE)
                ref_hi = Fraction(sum(r[1]+r[3] for r in shared),len(shared)*SCALE)
                emit(f'embedded {reuse_name}-point line',(ref_lo,ref_hi))
                emit(f'continuous line minus embedded {reuse_name}-point line',
                     (lo+nl-axis_tail-ref_hi,hi+nh+axis_tail-ref_lo))
    limits()


if __name__ == '__main__':
    main()
