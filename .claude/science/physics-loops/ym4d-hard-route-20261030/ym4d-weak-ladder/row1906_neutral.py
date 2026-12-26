"""Independent neutral check with the straight lift and scalar alias sums.

At a symmetric final momentum this checks the neutral shell value from
the bordered matrices. At a general point this gives the mean over planes.
All sums use dyadic intervals. Supply a grid size and four odd indices.
"""
import argparse
from itertools import product
from math import prod

from row1906_balls import P, up
from row1906_charged_rows import limits
from row1906_shell import roots

UNIT = 1 << 100


class I:
    """Closed interval in units 2^-100."""
    __slots__ = ('lo', 'hi')

    def __init__(self, lo, hi=None):
        self.lo, self.hi = lo, lo if hi is None else hi

    def __add__(self, b):
        if isinstance(b, int):
            b = I(b*UNIT)
        return I(self.lo+b.lo, self.hi+b.hi)

    __radd__ = __add__

    def __neg__(self):
        return I(-self.hi, -self.lo)

    def __sub__(self, b):
        return self+(-b)

    def __rsub__(self, b):
        return (-self)+b

    def __mul__(self, b):
        if isinstance(b, int):
            return I(min(self.lo*b, self.hi*b), max(self.lo*b, self.hi*b))
        values = (self.lo*b.lo, self.lo*b.hi, self.hi*b.lo, self.hi*b.hi)
        return I(min(values)//UNIT, up(max(values), UNIT))

    __rmul__ = __mul__

    def __truediv__(self, b):
        if isinstance(b, int):
            if b <= 0:
                raise ValueError('positive integer divisor required')
            return I(self.lo//b, up(self.hi, b))
        if b.lo <= 0:
            raise ArithmeticError('scalar divisor lacks a positive lower bound')
        return self*I(UNIT**2//b.hi, up(UNIT**2, b.lo))

    def square(self):
        lo = 0 if self.lo <= 0 <= self.hi else min(self.lo**2, self.hi**2)
        return I(lo//UNIT, up(max(self.lo**2, self.hi**2), UNIT))


ONE = I(UNIT)
PAIRS = [(i, j) for i in range(4) for j in range(4) if i != j]


def scalar_symbol(N, point, x_all):
    """Return the plane average B_J(k) for N=3 or 9 from row 1902 (3)-(4)."""
    period = len(x_all)
    stride = period//N
    coarse = [x_all[(N*p) % period] for p in point]
    fine = [[(p+stride*j) % period for j in range(N)] for p in point]
    total = (ONE-ONE/(N**4))/4
    for mesh in ((1,) if N == 3 else (1, 3)):
        limits()
        h = N//(3*mesh)
        den = [I(0) for _ in range(4)]
        straight = {(i, j): I(0) for i, j in PAIRS}
        ends = {(i, j): I(0) for i, j in PAIRS}
        # Precompute the one-dimensional factors for each input axis.
        axes = []
        for i in range(4):
            rows = []
            for q in fine[i]:
                x = x_all[q]
                y = x_all[(mesh*q) % period]
                z = x_all[(3*mesh*q) % period]
                wn = y/x/(mesh**2)
                wh = coarse[i]/z/(h**2)
                w = ONE-y/3
                rows.append((x, y, w, w.square(), wn*wh, coarse[i]/x, y/x))
            axes.append(rows)
        for ix, row in enumerate(product(*axes)):
            if ix % 128 == 0:
                limits()
            x, y, w, w2, omega, HN, Hn = zip(*row)
            measure = prod(omega, start=ONE)/sum(x)
            allw = prod(w, start=ONE)
            flat = measure*prod(w2, start=ONE)
            weigh = [measure*(w[j]*(w[j]-1)/3)*prod((w2[t] for t in range(4) if t != j), start=ONE)
                     for j in range(4)]
            linear = measure*allw
            for i in range(4):
                den[i] += flat*HN[i]
            for i, j in PAIRS:
                straight[i, j] += HN[i]*weigh[j]
                t, u = [v for v in range(4) if v not in (i, j)]
                poly = ONE-(y[t]+y[u])/6+y[t]*y[u]/27
                ends[i, j] += linear*Hn[i]*poly
        g = sum(coarse[i]/den[i] for i in range(4))
        v = [coarse[i]/(den[i]*g) for i in range(4)]
        straight_trace = sum((ONE-v[i])*straight[i, j]/den[i] for i, j in PAIRS)
        end_trace = -g*sum(v[i]*v[j]*ends[i, j] for i, j in PAIRS)/9
        total += (straight_trace+end_trace)*(18*mesh**4)/(12*N**4)
    return total


def evaluate(size, point, x_all):
    N = 9
    period = len(x_all)
    if period != 18*size:
        raise ValueError('incompatible phase table')
    if any(x % 2 != 1 or not 0 <= x < 2*size for x in point):
        raise ValueError('point must contain four odd midpoint indices')
    full = scalar_symbol(N, point, x_all)
    parent = I(0)
    for a in product(range(3), repeat=4):
        ell = tuple(point[i]+2*size*a[i] for i in range(4))
        parent += scalar_symbol(3, ell, x_all)
    return full-parent/81


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('size', type=int)
    parser.add_argument('--point', nargs=4, type=int, default=(1,)*4)
    parser.add_argument('--grid', action='store_true')
    args = parser.parse_args()
    limits()
    x_all = []
    for a, _ in roots(3*args.size):
        x_all.append(I((2*P-2*a-2)*UNIT//P, up((2*P-2*a+2)*UNIT, P)))
    if args.grid and args.size != 1 and args.size % 2:
        parser.error('folded grid sum needs an even size or size one')
    points = (product(range(1, max(2, args.size), 2), repeat=4)
              if args.grid else [tuple(args.point)])
    sums = I(0)
    count = 0
    memo = {}
    for point in points:
        key = tuple(sorted(point))
        if key not in memo:
            memo[key] = evaluate(args.size, key, x_all)
        sums += memo[key]
        count += 1
    ans = sums/count
    print('grid size', args.size, 'points', count, 'sorted representatives', len(memo))
    print('plane-mean neutral shell nanounit endpoints', ans.lo*10**9//UNIT,
          up(ans.hi*10**9, UNIT))
    limits()


if __name__ == '__main__':
    main()
