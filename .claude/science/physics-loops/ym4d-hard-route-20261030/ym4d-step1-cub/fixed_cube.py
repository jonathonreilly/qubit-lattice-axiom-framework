"""Exact finite-cube SU(2) coefficient and rational data for the 5D comparison.

Wilson normalization is beta = 4/g^2. The algorithm uses the averaged gauge
of row 1827, (8)-(12), with the based-ghost term. No sampling or floats.
"""

from collections import Counter, defaultdict
from decimal import Decimal
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, product
from math import factorial, prod
import argparse


def add(x, y):
    return tuple(a + b for a, b in zip(x, y))


def sub(x, y):
    return tuple(a - b for a, b in zip(x, y))


@lru_cache(maxsize=None)
def axes(dim):
    return tuple(tuple(int(i == j) for i in range(dim)) for j in range(dim))


def plaquette(dim, mu, nu):
    zero = (0,) * dim
    return ((mu, zero, 1), (nu, axes(dim)[mu], 1),
            (mu, axes(dim)[nu], -1), (nu, zero, -1))


def solve(matrix, values):
    """Gauss elimination over Q. The pinned orbit Laplacian is invertible."""
    a = [list(row) + [value] for row, value in zip(matrix, values)]
    for j in range(len(a)):
        pivot = next(i for i in range(j, len(a)) if a[i][j])
        a[j], a[pivot] = a[pivot], a[j]
        divisor = a[j][j]
        a[j] = [x / divisor for x in a[j]]
        for i in range(j + 1, len(a)):
            scale = a[i][j]
            if scale:
                a[i] = [x - scale*y for x, y in zip(a[i], a[j])]
    x = [F(0)] * len(a)
    for i in reversed(range(len(a))):
        x[i] = a[i][-1] - sum(a[i][j]*x[j] for j in range(i+1, len(a)))
    return x


class Green:
    """G_s = (Delta^+)^s at displacement r, for s = 1,...,4."""

    def __init__(self, n, dim=4):
        self.n = n
        self.dim = dim
        self.volume = n**dim
        zero = (0,) * dim
        orbits = list(combinations_with_replacement(range(n//2 + 1), dim))
        index = {r: i for i, r in enumerate(orbits)}
        weights = []
        for r in orbits:
            permutations = factorial(dim) // prod(factorial(m) for m in Counter(r).values())
            signs = 2**sum(z != 0 and 2*z != n for z in r)
            weights.append(permutations * signs)
        assert sum(weights) == self.volume
        self.weights = dict(zip(orbits, weights))
        matrix = []
        for i, r in enumerate(orbits[1:], 1):
            row = [F(0)] * len(orbits)
            row[i] = F(2 * dim)
            for axis in axes(dim):
                row[index[self.orbit(add(r, axis))]] -= 1
                row[index[self.orbit(sub(r, axis))]] -= 1
            matrix.append(row[1:])
        rhs = [F(int(r == zero)) - F(1, self.volume) for r in orbits]
        self.powers = {}
        for s in range(1, 5):
            pinned = [F(0)] + solve(matrix, rhs[1:])
            mean = sum(v*m for v, m in zip(pinned, weights)) / self.volume
            rhs = [v - mean for v in pinned]
            self.powers[s] = dict(zip(orbits, rhs))

    def orbit(self, r):
        return tuple(sorted(min(x % self.n, -x % self.n) for x in r))

    def __call__(self, s, r):
        return self.powers[s][self.orbit(r)]


def vacuum(green):
    """Vacuum coefficient b_* from the two Wilson vertices, Haar and ghosts."""
    vol = green.volume
    dim = green.dim
    zero = (0,) * dim
    count_planes = dim*(dim-1)//2
    g0 = green(1, zero)
    g1 = green(1, axes(dim)[0])
    total = F(3*vol*count_planes, 2)*(g0**2-3*g0*g1)
    total += F(3*dim*vol-9*(vol-1), 8)*g0 + 3*green(2, zero)
    # Each oriented cubic minor reduces to a two-by-two minor times a covariance.
    # Signed axis permutations preserve the sum of the cubic and ghost terms.
    for r, weight in green.weights.items():
        g = green(1, r)
        lap = F(1, vol) - int(r == zero)
        per_site = F(0)
        for axis in axes(dim):
            plus, minus = green(1, add(r, axis)), green(1, sub(r, axis))
            second = plus + minus - 2*g
            minor = g*g - plus*minus
            per_site += minor*(4*(dim-1)*g + lap - second) - g*(plus-minus)**2
        total += F(3*vol*weight, 4)*per_site
    return total


def quaternion_sign(i, j):
    if i == 0 or j == 0:
        return 1
    if i == j:
        return -1
    return 1 if (i, j) in ((1, 2), (2, 3), (3, 1)) else -1


@lru_cache(maxsize=None)
def link_jet(active, sign, derivatives):
    """Terms (degree in t, quaternion basis, coefficient), at b=t*e_active."""
    on = active >= 0
    if not derivatives:
        terms = [(0, 0, F(1))]
        if on:
            terms.extend([(1, active+1, F(sign, 2)), (2, 0, -F(1, 8)), (4, 0, -F(1, 128))])
    elif len(derivatives) == 1:
        a, = derivatives
        terms = [(0, a+1, F(sign, 2))]
        if a == active:
            terms.extend([(1, 0, -F(1, 4)), (3, 0, -F(1, 32))])
    else:
        a, b = derivatives
        same = int(a == b)
        along = int(a == active and b == active)
        terms = [(0, 0, -F(same, 4)),
                 (2, 0, -F(same*on, 32)-F(along, 16)),
                 (4, 0, -F(3*same*on, 512)-F(3*along, 128))]
    return tuple(item for item in terms if item[-1])


@lru_cache(maxsize=None)
def scalar_jet(factors):
    coefficients = {(0, 0): F(1)}
    for factor in factors:
        nxt = defaultdict(F)
        for (a, i), c in coefficients.items():
            for b, j, h in factor:
                if a+b <= 4:
                    nxt[a+b, i ^ j] += quaternion_sign(i, j)*c*h
        coefficients = nxt
    return tuple(coefficients.get((k, 0), F(0)) for k in range(5))


def wilson_stencils(probe):
    """Coefficients of degrees 1 to 4 in the mean-zero vector Hessian."""
    jets = [defaultdict(F) for _ in range(5)]
    for mu, nu in combinations(range(len(probe)), 2):
        face = plaquette(len(probe), mu, nu)
        for i, (axis, x, _) in enumerate(face):
            for j, (other, y, _) in enumerate(face):
                for a, b in product(range(3), repeat=2):
                    derivatives = [[] for _ in face]
                    derivatives[i].append(a)
                    derivatives[j].append(b)
                    factors = tuple(link_jet(probe[direction], s, tuple(ds))
                                    for (direction, _, s), ds in zip(face, derivatives))
                    coeff = scalar_jet(factors)
                    key = (3*axis+a, 3*other+b, sub(y, x))
                    for k in range(1, 5):
                        jets[k][key] -= 4*coeff[k]
    return jets


def ghost_stencils(probe):
    """d* applied to c(b)d + (b cross)/2 times the sum of the two endpoints."""
    jets = [defaultdict(F) for _ in range(5)]
    zero = (0,) * len(probe)
    for direction, colour in enumerate(probe):
        if colour < 0:
            continue
        e = axes(len(probe))[direction]
        neg = sub(zero, e)
        for a in range(3):
            for k, coefficient in ((2, -F(1, 8)), (4, -F(1, 128))):
                for shift, weight in ((zero, 2), (e, -1), (neg, -1)):
                    jets[k][a, a, shift] += coefficient*weight
            if a != colour:
                row = ((colour+1) ^ (a+1)) - 1
                cross = F(quaternion_sign(colour+1, a+1), 2)
                jets[1][row, a, neg] += cross
                jets[1][row, a, e] -= cross
    return jets


def multiply(left, right):
    by_row = defaultdict(list)
    for (i, j, y), coeff in right.items():
        if coeff:
            by_row[i].append((j, y, coeff))
    result = defaultdict(F)
    for (i, j, x), a in left.items():
        if a:
            for k, y, b in by_row[j]:
                result[i, k, add(x, y)] += a*b
    return {key: v for key, v in result.items() if v}


def trace_stencil(stencil):
    result = defaultdict(F)
    for (i, j, x), a in stencil.items():
        if i == j:
            result[tuple(sorted(map(abs, x)))] += a
    return result


@lru_cache(maxsize=None)
def trace_terms(probe, ghost):
    _, a, b, c, d = (ghost_stencils if ghost else wilson_stencils)(probe)
    aa = multiply(a, a)
    return (
        ((1, F(1), trace_stencil(b)), (2, -F(1, 2), trace_stencil(aa))),
        ((1, F(1), trace_stencil(d)), (2, -F(1), trace_stencil(multiply(a, c))),
         (2, -F(1, 2), trace_stencil(multiply(b, b))),
         (3, F(1), trace_stencil(multiply(aa, b))),
         (4, -F(1, 4), trace_stencil(multiply(aa, aa)))),
    )


def probe_coefficients(green, probe):
    active = sum(a >= 0 for a in probe)
    w2, w4 = F(active, 8), F(active, 64)
    for ghost, weight in ((True, F(1)), (False, -F(1, 2))):
        l2, l4 = (sum(coefficient*sum(v*green(s, x) for x, v in stencil.items())
                      for s, coefficient, stencil in terms)
                  for terms in trace_terms(probe, ghost))
        w2 += weight*l2
        w4 += weight*l4
    quadratic = green.volume*w2
    return quadratic, green.volume*w4 + quadratic**2/2


@lru_cache(maxsize=None)
def coefficient(n):
    if n < 1:
        raise ValueError("box side must be positive")
    green = Green(n)
    _, u = probe_coefficients(green, (0, -1, -1, -1))
    _, v = probe_coefficients(green, (0, 0, -1, -1))
    _, w = probe_coefficients(green, (0, 1, -1, -1))
    return vacuum(green) + (-8*u + 6*w - F(13, 4)*v)/green.volume


def five_dimensional_data(n):
    if n < 1:
        raise ValueError("box side must be positive")
    green = Green(n, dim=5)
    rho, u = probe_coefficients(green, (0, -1, -1, -1, -1))
    _, v = probe_coefficients(green, (0, 0, -1, -1, -1))
    _, w = probe_coefficients(green, (0, 1, -1, -1, -1))
    return rho, vacuum(green) + (-115*u+105*w-85*v)/(14*green.volume)


def display(value):
    """Convert arbitrary-size integers to decimal text without rounding."""
    numerator = Decimal(value.numerator)
    return str(numerator) if value.denominator == 1 else f"{numerator}/{Decimal(value.denominator)}"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("n", type=int, help="fixed side, suitable for small diagnostic boxes")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--step", nargs=2, type=int, metavar=("QFACTOR", "LFACTOR"))
    mode.add_argument("--five", action="store_true", help="print rho and c_n in (5a)-(5c)")
    args = parser.parse_args()
    if args.step:
        q, l = args.step
        if q <= 1 or l <= 1:
            parser.error("the two dilation factors must exceed one")
        step = q**4*(coefficient(l*args.n)-coefficient(args.n)) - (
            coefficient(q*l*args.n)-coefficient(q*args.n))
        print(display(step))
    elif args.five:
        rho, c_n = five_dimensional_data(args.n)
        print(f"rho = {display(rho)}\nc_n = {display(c_n)}")
    else:
        print(display(coefficient(args.n)))
