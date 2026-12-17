"""Finite algebraic fault tests for MW47. Python standard library only."""

from fractions import Fraction as Q
from itertools import product


def add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def sub(a, b):
    return tuple(x - y for x, y in zip(a, b))


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def cross(a, b):
    return tuple(a[(i+1)%3]*b[(i+2)%3]-b[(i+1)%3]*a[(i+2)%3]
                 for i in range(3))


def mul(a, b):
    return tuple(tuple(dot(row, col) for col in zip(*b)) for row in a)


def mv(a, v):
    return tuple(dot(row, v) for row in a)


def diff(a, b):
    return tuple(sub(r, s) for r, s in zip(a, b))


basis = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
zero = (0, 0, 0)
# Quarter turns, adjoints of unit quaternions on the coordinate axes.
rx = ((1, 0, 0), (0, 0, -1), (0, 1, 0))
ry = ((0, 0, 1), (0, 1, 0), (-1, 0, 0))
rz = ((0, -1, 0), (1, 0, 0), (0, 0, 1))


def strip():
    """Compare the sum from both rail products with a dyadic assembly."""
    length = 16
    u = [rx, ry, rz, ry] * 4
    v = [rz, rx, rx, ry] * 4
    c = [ry, rz, rx, rx] * 4
    y = [(k*k-7, k-3, (k+1)**3) for k in range(length)]
    p, q, W, raw = rx, rz, [], zero
    for k in range(length):
        raw = add(raw, sub(mv(p, y[k]), mv(q, mv(c[k], y[k]))))
        W.append(diff(p, mul(q, c[k])))
        p, q = mul(p, u[k]), mul(q, v[k])

    def build(a, b, wrong):
        if b-a == 1:
            return y[a], zero
        mid = (a+b)//2
        left, lerr = build(a, mid, wrong)
        right, rerr = build(mid, b, wrong)
        rail = basis
        for link in u[a:mid]:
            rail = mul(rail, link)
        bias = diff(W[mid], mul(rail, W[a]) if wrong else mul(W[a], rail))
        return add(left, mv(rail, right)), add(add(lerr, rerr), mv(bias, right))

    answers = []
    for bug in (False, True):
        row, err = build(0, length, bug)
        answers.append(add(mv(W[0], row), err))
    assert raw == answers[0] and raw != answers[1]
    print("strip direct", raw, "dyadic", answers[0], "reversed order", answers[1])


def seam():
    """Generate the reflected face by traversing actual signed edges."""
    def field(x, y, axis):
        return x*x*(y+1) + (axis+1)*(x+2*y*y)

    def traversal(x, y, steps):
        total = 0
        for axis, sign in steps:
            dx, dy = (sign, 0) if axis == 0 else (0, sign)
            total += sign * field(min(x, x+dx), min(y, y+dy), axis)
            x, y = x+dx, y+dy
        return total

    steps = [(0, 1), (1, 1), (0, -1), (1, -1)]
    reflected = [(a, -s if a == 0 else s) for a, s in steps]
    h = traversal(-3, 2, reflected)
    assert h == -traversal(-4, 2, steps) and h != -traversal(-3, 2, steps)
    d = [tuple(h*x for x in e) for e in basis]
    contracted = [cross(e, row) for e, row in zip(basis, d)]
    assert h and all(x == zero for x in contracted)
    assert cross(basis[0], mv(rz, d[0])) != zero
    print("reflected differential", h, "wrong base", -traversal(-3, 2, steps),
          "rotated residue", cross(basis[0], mv(rz, d[0])))


def support():
    """Use all corner-to-cell paths, including their common origin."""
    n, radius = 6, 1
    points = list(product(range(n), repeat=4))
    counts = dict.fromkeys(points, 0)
    maxcol = 0
    for p in points:
        path = {(0, 0, 0, 0)}
        for k in range(4):
            for t in range(1, p[k]+1):
                path.add(p[:k]+(t,)+(0,)*(3-k))
        boxes = {tuple(x+d for x, d in zip(v, offset)) for v in path
                 for offset in product(range(-radius, radius+1), repeat=4)}
        col = boxes.intersection(counts)
        for v in col:
            counts[v] += 1
        maxcol = max(maxcol, len(col))
        assert len(col) <= (2*radius+1)**4 + sum(p)*(2*radius+1)**3
    assert counts[(0,)*4] == n**4 and maxcol < n**4
    print("support row maximum", max(counts.values()), "column maximum", maxcol)


def powers(delta):
    eta = delta/200
    m, r, i = 1-eta, Q(4, 3)-delta, Q(1, 6)
    n, t = r-m, 2*m/3
    terms = {}
    for label, B, K in (("cube", 2*i, i), ("row", n/2, 3*n/2)):
        for k, cost in enumerate((2*B+K, B+3*K/2, B+(K+m)/2)):
            terms[label+str(k)] = 2*eta+cost-1
    big = 2*eta+(i+m)/2-1
    small = max(t/2, m-t, 2*i)-1
    terms.update(near=n+3*i+2*big, mixed=n+3*i+big+small,
                 far=2*n+small, corner=eta+2*(n-i)+r/2-1,
                 rewind=5*n/2+i-1, strip=3*n-1, frame=eta+n+r/2-1)
    # Negative controls. Ignore the contraction, price every distant pair,
    # or multiply each hat separately by the long strip norm.
    bad = (2*n+2*m-2*t-1, 4*n+small+big, 7*n/2-1)
    assert min(bad) > 0
    assert max(terms.values()) <= 0 and (delta == 0 or max(terms.values()) < 0)
    if delta:
        a = 2*delta/5
        restoration = max(terms['near']/2+a, terms['mixed']/2+a,
                          terms['far']+a, terms['corner']+a, terms['rewind']+a,
                          terms['strip']+2*a, terms['frame']+2*a)
        assert restoration < 0 and terms['near']/2+delta/2 > 0
        print("whitened price at a=2 delta/5", restoration,
              "same argument at endpoint", terms['near']/2+delta/2)
    print("delta", delta, "largest price power", max(terms.values()),
          "wrong powers", *(str(v) for v in bad))


def spectra():
    # Transfer factors 1-1/k have energies decreasing to zero. A time
    # difference has positive norm even with arbitrarily low excitations.
    for h in (8, 32):
        factors = [Q(k-1, k) for k in range(2, h+1)]
        norm = sum((1-x)**2*x**4 for x in factors)
        heat = 1+sum(x**2 for x in factors)
        extended = [x for x in [Q(1)]+factors for _ in range(2)]
        assert norm > 0 and max(factors) == Q(h-1, h)
        assert extended.count(Q(1)) == 2 and sum(x*x for x in extended) == 2*heat
        # Unit constant vector in the second factor has weights (1,0).
        marked = sum((1-x)**2*x**4*(j % 2 == 0) for j, x in enumerate(extended))
        assert marked == norm
        print("smallest 1-transfer", 1-max(factors),
              "positive differenced norm retained with two invariant states")


if __name__ == "__main__":
    strip()
    seam()
    support()
    # Every tested exponent is affine in delta for eta=delta/200.
    for slack in (Q(0), Q(1, 200), Q(1, 100)):
        powers(slack)
    spectra()
