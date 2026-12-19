"""Enclose one point of the SU(2) projected depth-one density.

Use the existing guard and numeric lease. Supply an integer-candidate shared
library built from row1906_proposal.c. The cache, if requested, is scratch for
one uninterrupted source revision. This program reports point enclosures.
"""
import argparse
from collections import defaultdict
from fractions import Fraction
from hashlib import sha256
from itertools import product
import json
from math import factorial, isqrt
from pathlib import Path

import numpy as np

from row1906_balls import Ball, P, PackedSymbol, Solver, Sparse, ThinJets, library, up
from row1906_charged_rows import limits
from stencil import DEN, build, free_links

SLOTS = ('S', 'S1', 'S2', 'A', 'D', 'E', 'C', 'N', 'C0')
DIV = (1, 1, 2, 3, 9, 54, 81, 81, 9)
FOLDED = ('T0', 'T1', 'T2', 'B0', 'B1', 'B2', 'C', 'N')


def roots(size):
    """Dyadic centres. Both component errors are at most one unit."""
    if size < 1 or size > 256:
        raise ValueError('supported grid sizes are 1 through 256')
    if size > 2:
        # Machin's identity, alternating arctan series, and Taylor's
        # theorem. The temporary angle is itself rounded to a dyadic.
        def atan(q):
            low = sum(Fraction((-1)**j, (2*j+1)*q**(2*j+1)) for j in range(40))
            return low, low+Fraction(1, 81*q**81)
        a, b = atan(5)
        c, d = atan(239)
        pl, ph = 16*a-4*d, 16*b-4*c
        period = 6*size
        out = []
        for h in range(period):
            quadrant = (8*h+period)//(2*period)
            f = Fraction(2*h, period)-Fraction(quadrant, 2)
            x = Fraction(round(f*(pl+ph)*P*128), P*256)
            angle_error = abs(f)*(ph-pl)/2+Fraction(1, P*512)
            error = angle_error+Fraction(1, factorial(46))
            if abs(x) >= 1 or P*error >= Fraction(1, 2):
                raise ArithmeticError('trigonometric remainder too large')
            cr = sum((-1)**j*x**(2*j)/factorial(2*j) for j in range(23))
            sr = sum((-1)**j*x**(2*j+1)/factorial(2*j+1) for j in range(23))
            rr, ii = round(P*cr), round(P*sr)
            for _ in range(quadrant % 4):
                rr, ii = -ii, rr
            out.append((rr, ii))
        return out
    a = isqrt(3*P**2)//2
    angles = [(P, 0), (a, P//2), (P//2, a), (0, P), (-P//2, a), (-a, P//2)]
    angles += [(-x, -y) for x, y in angles]
    return angles[::2] if size == 1 else angles


class Symbols:
    def __init__(self):
        self.n, stencil, _ = build()
        self.loc = free_links()
        bonds = list(self.loc)
        self.full = []
        self.border = []
        for (t, i, j), (s, a, d, e, c, ne) in stencil.items():
            border = i >= len(bonds) or j >= len(bonds)
            c0 = 0
            if border:
                row_is_output = i >= len(bonds)
                axis = (i if row_is_output else j)-len(bonds)
                offset, nu = bonds[j if row_is_output else i]
                # The fine position is relative to the multiplier row's cell.
                pos2 = offset[1]+(3*t[1] if row_is_output else -3*t[1])
                m0 = 2*pos2+(nu == 1)-3*(axis == 1)
                c0 = -s*m0**2
                if axis <= 1:
                    c += 6*s
                    ne += 6*s
            values = (s, t[0]*s, -t[0]**2*s, a, d, -e, c, ne, c0)
            row = (t, i, j, values)
            self.full.append(row)
            if border:
                self.border.append(row)

        self.prepared = [self.prepare(terms) for terms in (self.full, self.border)]

    def prepare(self, terms):
        shifts = sorted({t for t, _, _, _ in terms})
        index = {t: i for i, t in enumerate(shifts)}
        slots = []
        for col, divisor in enumerate(DIV):
            den = DEN*divisor
            selected = sorted((x*self.n+y, index[t], v[col])
                              for t, x, y, v in terms if v[col])
            if not selected:
                slots.append(None)
                continue
            positions, disp, values = zip(*selected)
            flat, starts = np.unique(positions, return_index=True)
            weight = sum(abs(v) for v in values)
            err = up(2*weight, den)+2*len(selected)
            slots.append((flat//self.n, flat % self.n, starts, np.array(disp),
                          np.array(values, dtype=object), den, err))
        return shifts, slots

    def at(self, point, angles, border=False, thin=False):
        shifts, slots = self.prepared[int(border)]
        phase = [angles[sum(x*y for x, y in zip(t, point)) % len(angles)] for t in shifts]
        re, im = np.array(phase, dtype=object).T
        out = {}
        for col, key in enumerate(SLOTS if border else SLOTS[:-1]):
            limits()
            x, y, starts, disp, coeff, den, err = slots[col]
            a, b = (-im, re) if key in ('S1', 'D') else (re, im)
            real = np.add.reduceat(coeff*a[disp], starts)//den
            imag = np.add.reduceat(coeff*b[disp], starts)//den
            packed = PackedSymbol(self.n, x, y, real, imag, err)
            out[key] = packed if thin else Sparse(packed.r, packed.i, err)
        return out


def inner(symbols, point, angles, lib):
    m = symbols.at(point, angles, thin=True)
    solver = ThinJets(m['S'], lib)
    e = np.zeros((symbols.n, 4), dtype=object)
    e[-4:] = P*np.eye(4, dtype=object)
    zero = Ball.zero(symbols.n, 4)
    y = solver.jets(m['S1'], m['S2'], (Ball(e, np.zeros_like(e)), zero, zero))
    y0 = y[0]
    w = [m[key]@y0 for key in ('A', 'D', 'E')]
    odd = []
    for h in range(3):
        entry = Ball.zero(4, 4)
        for r in range(h+1):
            entry = entry+y[r].adj()@w[h-r]
        odd.append(entry)
    z0, z1, z2 = solver.jets(m['S1'], m['S2'], w)
    bubble = (w[2].adj()@z0)+(w[1].adj()@z1)+(w[0].adj()@z2)
    # The mixed even form is Hermitian: replace twice the real quadratic
    # form by its polarized matrix. The anti-Hermitian part cancels.
    c = ((y0.adj()@(m['C']@y0))-bubble-bubble.adj()).scale(1, 81)
    ne = (y0.adj()@(m['N']@y0)).scale(1, 81)
    return [v.bottom().scale(-1) for v in y]+odd+[c, ne]


def pack(balls):
    return [[b.r.tolist(), b.i.tolist(), b.err] for b in balls]


def unpack(data):
    if len(data) != len(FOLDED):
        raise ValueError('wrong number of cached blocks')
    out = [Ball(r, i, err) for r, i, err in data]
    if any(b.shape != (4, 4) or b.err < 0 for b in out):
        raise ValueError('invalid cached point')
    return out


def inner_data(symbols, point, size, angles, lib, cache, signature, compatible):
    aliases = []
    for j, a in enumerate(product((-1, 0, 1), repeat=4)):
        limits()
        ell = tuple((x+2*size*h) % len(angles) for x, h in zip(point, a))
        path = cache/('alias-'+'-'.join(map(str, ell))+'.json') if cache else None
        if path is not None and path.is_file():
            record = json.loads(path.read_text())
            if record['source'] not in (signature, *compatible) or record['size'] != size or record['point'] != list(ell):
                raise ValueError('stale cached point')
            data = unpack(record['blocks'])
        else:
            data = inner(symbols, ell, angles, lib)
            if path is not None:
                tmp = path.with_suffix('.pending')
                tmp.write_text(json.dumps({'source': signature, 'size': size, 'point': ell,
                                           'blocks': pack(data)}, separators=(',', ':')))
                tmp.replace(path)
        aliases.append((ell, data))
        if j == 0 or (j+1) % 9 == 0:
            print('completed inner momenta', j+1, 'of 81', flush=True)
    return aliases


def fourier(t, aliases, angles):
    """The eight 4 by 4 Fourier coefficients at a given cell displacement."""
    dims = (len(FOLDED), 4, 4)
    r, i = np.zeros(dims, dtype=object), np.zeros(dims, dtype=object)
    error = [0]*len(FOLDED)
    for ell, data in aliases:
        a, b = angles[sum(x*y for x, y in zip(t, ell)) % len(angles)]
        for k, v in enumerate(data):
            r[k] += a*v.r-b*v.i
            i[k] += b*v.r+a*v.i
            # Use the true (unitary) phase on the original ball error.
            error[k] += v.err+up(2*v.size, P)
    den = 81*P
    return [Ball(r[k]//den, i[k]//den, up(error[k], 81)+8) for k in range(len(FOLDED))]


def synthesize(symbols, aliases, point, angles):
    bonds = list(symbols.loc)
    n = symbols.n
    matrix = [np.zeros((n, n), dtype=object) for _ in FOLDED]
    imag = [np.zeros((n, n), dtype=object) for _ in FOLDED]
    errors = [0]*len(FOLDED)
    # Use a separate scalar error for each entry. The output Frobenius
    # radius is bounded by n times its largest entry error.
    groups = defaultdict(list)
    for x, (t, mu) in enumerate(bonds):
        for y, (s, nu) in enumerate(bonds):
            d = tuple(a-b for a, b in zip(t, s))
            groups[d].append((x, y, t[0], mu, nu))
    freq = {}
    for d, group in groups.items():
        limits()
        rr = tuple((x+1) % 3-1 for x in d)
        if rr not in freq:
            freq[rr] = fourier(rr, aliases, angles)
        # A shift of 3 middle cells is one final Bloch phase.
        a, b = angles[(sum((x-y)*u for x, y, u in zip(d, rr, point))) % len(angles)]
        values = []
        for mat in freq[rr]:
            re = (a*mat.r-b*mat.i)//P
            im = (a*mat.i+b*mat.r)//P
            err = mat.err+up(2*mat.size, P)+2
            values.append((re, im, err))
        for x, y, t0, mu, nu in group:
            rs = [int(v[0][mu, nu]) for v in values]
            ss = [int(v[1][mu, nu]) for v in values]
            ee = [v[2] for v in values]
            for start, h, u in ((0, 1, d[0]), (3, 3, t0)):
                # Fourier phase exp(i*u*p/3) times the 3 inner coefficients.
                rr0, rr1, rr2 = rs[start:start+3]
                ii0, ii1, ii2 = ss[start:start+3]
                e0, e1, e2 = ee[start:start+3]
                nums = ((rr0, ii0, e0, h),
                        (rr1-u*ii0, ii1+u*rr0, e1+abs(u)*e0, 3*h),
                        (2*rr2-2*u*ii1-u*u*rr0, 2*ii2+2*u*rr1-u*u*ii0,
                         2*e2+2*abs(u)*e1+u*u*e0, 18*h))
                for j, (real, im, err, den) in enumerate(nums):
                    key = start+j
                    matrix[key][x, y], imag[key][x, y] = real//den, im//den
                    errors[key] = max(errors[key], up(err, den)+2)
            for key in (6, 7):
                matrix[key][x, y], imag[key][x, y] = rs[key], ss[key]
                errors[key] = max(errors[key], ee[key])
    return [Ball(r, i, n*err) for r, i, err in zip(matrix, imag, errors)]


def real_trace(x, y):
    """Real trace of a product as a scalar (integer centre, outward radius)."""
    r = int((x.r*y.r.T-x.i*y.i.T).sum())
    error = up(x.size*y.err+y.size*x.err+x.err*y.err, P)
    return r//P, error+1


def density(m, lib):
    t0, t1, t2, A, D, E, C, N = m
    inv = Solver(t0, lib)
    x0 = inv.solve(Ball.eye(t0.shape[0]))
    x1 = (x0@(t1@x0)).scale(-1)
    x2 = (x0@((t1@x1)+(t2@x0))).scale(-1)
    ax, dx, ex = (v@x0 for v in (A, D, E))
    charged, ce = real_trace(C, x0)
    charged = -charged
    for v, w, mult in ((ax, A.adj()@x2, 1), (dx, A.adj()@x1, 2),
                       (dx, D.adj()@x0, 1), (ex, A.adj()@x0, 2)):
        val, err = real_trace(v, w)
        charged += mult*val
        ce += mult*err
    ne, err = real_trace(N, x0)
    return (Fraction(charged-ce, P), Fraction(charged+ce, P)), (
        Fraction(-ne-err, 2*P), Fraction(-ne+err, 2*P))


def source_digest(lib_path):
    src = Path(__file__).resolve().parent
    used = [src/f for f in ('row1906_shell.py', 'row1906_balls.py', 'row1906_proposal.c',
                             'row1906_charged_rows.py')]
    used += [src.parent/'ym4d-weak-charged'/'stencil.py', lib_path]
    return sha256(b''.join(p.read_bytes() for p in used)).hexdigest()


def projected(symbols, point, size, angles, lib, cache, signature, compatible=()):
    aliases = inner_data(symbols, point, size, angles, lib, cache, signature, compatible)
    fine = synthesize(symbols, aliases, point, angles)
    b = symbols.at(tuple(3*x for x in point), angles, border=True)
    order = ('S', 'S1', 'S2', 'A', 'D', 'E', 'C', 'N')
    border = [b[key] for key in order]
    border[5] = b['E']-b['A'].scale(1, 243)
    border[6] = b['C']-b['C0'].scale(2, 243)
    return density([x+y for x, y in zip(fine, border)], lib)


def emit(label, values):
    a, b = values
    scale = 10**9
    print(label, 'nanounit endpoints',
          a.numerator*scale//a.denominator, up(b.numerator*scale, b.denominator), flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--library', type=Path, required=True)
    parser.add_argument('--size', type=int, default=1)
    parser.add_argument('--point', nargs=4, type=int, default=(1,)*4)
    parser.add_argument('--cache', type=Path)
    parser.add_argument('--compatible-source', action='append', default=[],
                        help='allow a previously checked equivalent producer digest for scratch aliases')
    parser.add_argument('--one-stage', action='store_true', help='check this engine at one ternary stage')
    args = parser.parse_args()
    limits()
    if any(x % 2 != 1 or x < 0 or x >= 2*args.size for x in args.point):
        parser.error('indices must be odd and in the final grid')
    lib = library(args.library)
    symbols = Symbols()
    angles = roots(args.size)
    point = tuple(args.point)
    outer_point = tuple(3*x for x in point)
    if args.one_stage:
        m = symbols.at(outer_point, angles)
        ch, ne = density([m[key] for key in ('S', 'S1', 'S2', 'A', 'D', 'E', 'C', 'N')], lib)
        name = 'one-stage'
    else:
        if args.cache:
            args.cache.mkdir(parents=True, exist_ok=True)
        signature = source_digest(args.library)
        ch, ne = projected(symbols, point, args.size, angles, lib, args.cache, signature,
                           args.compatible_source)
        name = 'depth-one shell'
    print('grid size', args.size, 'point', *point)
    emit(name+' charged', ch)
    emit(name+' neutral', ne)
    emit(name+' full', (ch[0]+ne[0], ch[1]+ne[1]))
    limits()


if __name__ == '__main__':
    main()
