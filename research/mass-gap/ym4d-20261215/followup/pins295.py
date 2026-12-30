"""Exact finite diagnostics for PM295. Uses only the standard library."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb


def require(condition, detail):
    if not condition:
        raise ArithmeticError(detail)


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def normalize(x):
    return [Q(a, sum(x)) for a in x]


def solve(a, b):
    """Square nonsingular system by elimination. Skip singular candidates."""
    t = [list(map(Q, row)) + [Q(rhs)] for row, rhs in zip(a, b)]
    for j in range(len(t)):
        i = next((i for i in range(j, len(t)) if t[i][j]), None)
        if i is None:
            return None
        t[j], t[i] = t[i], t[j]
        t[j] = [x/t[j][j] for x in t[j]]
        for i in range(len(t)):
            if i != j:
                t[i] = [x-t[i][j]*y for x, y in zip(t[i], t[j])]
    return [row[-1] for row in t]


def row_game(a):
    """Maximize the minimum by enumerating vertices on every simplex face."""
    best, weights = None, None
    m, k = len(a), len(a[0])
    for h in range(1, min(m, k)+1):
        for rows in combinations(range(m), h):
            for cols in combinations(range(k), h):
                t = [[a[i][j] for i in rows] + [-1] for j in cols]
                z = solve(t + [[1]*h + [0]], [0]*h + [1])
                if z is None or min(z[:-1]) < 0:
                    continue
                pi = [Q(0)]*m
                for i, u in zip(rows, z[:-1]):
                    pi[i] = u
                score = min(dot(pi, col) for col in zip(*a))
                if best is None or score > best:
                    best, weights = score, pi
    return best, weights


def winner_trace(a, q):
    # Delete rows with no winning column. Compare the stochastic trace
    # against the normalized joint law, including its stationary row prior.
    w = [col.index(max(col)) for col in zip(*a)]
    active = sorted({w[j] for j, t in enumerate(q) if t})
    k = len(active)
    den = [dot(row, q) for row in a]
    b = [normalize([u*v for u, v in zip(a[i], q)]) for i in active]
    m = [[sum(x for x, label in zip(row, w) if label == i)
          for i in active] for row in b]
    eq = [[m[i][j]-int(i == j) for i in range(k)] for j in range(k-1)]
    p = solve(eq + [[1]*k], [0]*(k-1) + [1])
    require(p is not None and min(p) > 0, 'stationary prior')
    joint = [[p[i]*t for t in row] for i, row in enumerate(m)]
    require([sum(col) for col in zip(*joint)] == p, 'winning marginals')
    tr = sum(joint[i][i]/p[i] for i in range(k))
    require(tr == sum(x/den[j] for x, j in zip(q, w)), 'trace identity')
    require(tr*max(den) >= 1, 'trace lower')
    if k == 2:
        # Singular numbers in stationary second norms are 1, |det M|.
        det = m[0][0]*m[1][1]-m[0][1]*m[1][0]
        hs2 = sum(joint[i][j]**2/(p[i]*p[j]) for i, j in product(range(k), repeat=2))
        require(hs2 == 1+det**2 and tr <= 1+abs(det), 'stationary singular numbers')
    return tr


def channel_checks():
    rows = [[9, 1, 6, 2, 5], [4, 1, 2, 8, 3], [1, 9, 3, 1, 4], [2, 2, 2, 1, 1]]
    k = [normalize(row) for row in rows]
    top = [max(col) for col in zip(*k)]
    a = [[x/y for x, y in zip(row, top)] for row in k]
    v, pi = row_game(a)
    dual, q = row_game([[-t for t in col] for col in zip(*a)])
    require(v == -dual and v > 0, 'primal and dual differ')
    require(max(max(col)/dot(pi, col) for col in zip(*k)) == 1/v, 'actual mixture')
    require(winner_trace(a, q) >= 1/v, 'dual witness')
    for x in product(range(5), repeat=len(top)):
        if sum(x) == 4:
            winner_trace(a, normalize(x))
    # The unweighted column maxima need not pay the actual mixture cost.
    d, eps = 4, Q(1, 2**20)
    k = [[1-eps] + [eps*(Q(1, 2*d)+Q(int(i == j), 2)) for j in range(d)]
         for i in range(d)]
    top = [max(col) for col in zip(*k)]
    a = [[x/y for x, y in zip(row, top)] for row in k]
    value, _ = row_game(a)
    require(sum(top) == 1+(d-1)*eps/2 and 1/value == Q(d+1, 2), 'spike values')
    require(sum(top) < 1/value, 'omitted output tilt escaped')
    require(winner_trace(a, [0]+[Q(1, d)]*d) == 1/value, 'spike tilt')
    print('table minimax and stationary traces agree; rare branch separates',
          sum(top), 'from', 1/value)


def bit_checks():
    # Two blocks of overlapping sites, with repeated locations allowed.
    fields = [[Q(1, 8), Q(3, 4), Q(2, 3)], [Q(1, 4), Q(1, 2), Q(5, 6)]]
    law = [Q(2, 5), Q(3, 5)]
    n = 4

    def enumerate_bits(row, bit):
        acc = 0
        for positions in product(range(len(row)), repeat=n):
            p = Q(1)
            for j in positions:
                p *= row[j] if bit else 1-row[j]
            acc += p
        return acc/len(row)**n

    means = [sum(row)/len(row) for row in fields]
    yes, no = [[enumerate_bits(row, bit) for row in fields] for bit in (1, 0)]
    actual = dot(law, yes)*dot(law, no)
    predicted = dot(law, [x**n for x in means])*dot(law, [(1-x)**n for x in means])
    require(actual == predicted, 'conditional sampling')
    require(actual != dot(law, [x*y for x, y in zip(yes, no)]), 'copied pins escaped')
    for p, q in product([Q(i, 10) for i in range(11)], repeat=2):
        shift = p+q-1  # F_i has means 2p-1 and 2q-1.
        c = min((Q(i, n) for i in range(-n, n+1)), key=lambda v: abs(v-shift))
        a, b = max(p, q), min(p, q)
        hi = Q(1, 2)+(2*a-1-c)/4
        lo = Q(1, 2)+(2*b-1-c)/4
        require(hi*(1-lo) >= (Q(1, 2)+(a-b)/4-Q(1, 4*n))**2, 'offset rounding')
        require(p-q <= p*(1-q) and (4*p*(1-p))**n <= 1, 'null or diameter')
    rare = Q(1, 100)
    require(4**n*rare*(1-rare) > 1, 'independent hidden labels escape common null')
    N = 16
    iid = sum(comb(N, j)*Q(j, N)**n for j in range(N+1))/2**N
    require(Q(1, 4)**n < iid**2 < Q(1, 4), 'iid versus exact static sign')
    print('bit enumeration, unequal conditional parameters and offset checks agree')


def powers():
    width = Q(14, 17)
    require(width-1 == -Q(3, 14)*width == -Q(3, 17), 'width powers')
    area = width+2
    r, n = Q(7, 2), Q(169, 17)
    require(r*area-n == n-4*(r-1) == -Q(1, 17), 'physical window')
    require(4/(4-area) == Q(17, 5) and 2*(r-1) < n, 'window and Gaussian scale')
    print('collar and moment powers agree')


if __name__ == '__main__':
    channel_checks()
    bit_checks()
    powers()
