"""Finite proof diagnostics for SH137. Standard library only. No field samples."""
from collections import defaultdict
from fractions import Fraction
from itertools import product
from math import asinh, asin, cosh, exp, fsum, log, pi, sin, tanh


def edge(a, b):
    assert sum(abs(i - j) for i, j in zip(a, b)) == 1
    return tuple(sorted((a, b)))


def snake(x, y, z):
    plane = [(i, j) for k, j in enumerate(y)
             for i in (x if k % 2 == 0 else x[::-1])]
    return [(i, j, v) for u, v in enumerate(z)
            for i, j in (plane if u % 2 == 0 else plane[::-1])]


def internal(vertices):
    links, squares = set(), []
    for v in vertices:
        nbr = {}
        for i in range(3):
            w = tuple(k + (r == i) for r, k in enumerate(v))
            if w in vertices:
                links.add(edge(v, w))
                nbr[i] = w
        for i, a in nbr.items():
            for j, b in nbr.items():
                if i >= j:
                    continue
                w = tuple(k + (r == j) for r, k in enumerate(a))
                if w in vertices:
                    squares.append({edge(v, a), edge(v, b), edge(a, w), edge(b, w)})
    return links, squares


def close(known, squares):
    known = set(known)
    while True:
        old = len(known)
        for square in squares:
            if len(square - known) == 1:
                known.update(square)
        if old == len(known):
            return known


def geometry(h, q, extend=False):
    assert h % 2 == q % 2 == 0 and 2 <= q <= h
    mirror = lambda path: [(2*h - 1 - x, y, z) for x, y, z in path]
    d = q if extend else 0
    assert h - d >= 2
    left = snake(range(h)[::-1], range(h), range(h-d))
    left += snake(range(h - q//2, h)[::-1], range(q), range(h-d, h))
    roof = h + q - 2
    stem = snake(range(h - q//2, h)[::-1], range(q), range(h, roof))
    top = snake([h-1], range(2), range(roof, roof+2))
    unit = top + mirror(top)[::-1]
    transit = stem + unit + mirror(stem)[::-1]
    cap = set(product(range(h - q//2, h + q//2), range(q), range(h, h+q)))
    path = left + transit + mirror(left)[::-1]
    assert len(path) == len(set(path))
    whole = set(product(range(2*h), range(h), range(h)))
    occupied = whole | cap
    assert len(occupied) == 2*h**3 + q**3
    tree = {edge(v, w) for v, w in zip(path, path[1:])}
    for x, y, z in occupied - set(path):
        assert z >= roof or h-d <= z < h
        tree.add(edge((x, y, z), (x, y, z-1)))
    assert len(tree) == len(occupied) - 1
    bottom = edge(path[-1], path[0])
    assert bottom not in tree
    assert path.index((0, 0, 0)) == h - 1
    caplinks, capsquares = internal(cap)
    unitlinks, unitsquares = internal(set(unit))
    observed = tree | {bottom}
    first = close(observed, unitsquares)
    assert len(first - observed) == 5 and unitlinks <= first
    if stem:
        bridge = edge(stem[-1], mirror(stem)[-1])
        assert bridge not in first
        assert any(square - first == {bridge} for square in capsquares)
    revealed = close(first, capsquares)
    b = q - 1
    assert len(revealed - observed) == b*b*(2*b+3)
    assert caplinks <= revealed
    # Remove the only crossing at the top. A square cannot create the first one.
    cross = edge(top[-1], mirror(top)[-1])
    assert not caplinks <= close(observed - {cross}, capsquares)
    if extend:
        block = set(product(range(h - q//2, h + q//2), range(q), range(h-q, h+q)))
        blo_links, blo_sq = internal(block)
        assert len(tree & blo_links) == len(block)-1
        revealed = close(revealed, blo_sq)
        assert blo_links <= revealed
        assert len(revealed - observed) == 4*q**3 - 5*q*q + 1
    links, squares = internal(occupied)
    assert close(revealed, squares) == links
    # A naive attachment along a bottom row enters the other cell's arms.
    root = path.index((0, 0, 0))
    far = path.index((2*h - 1, 0, 0))
    assert set(transit) <= set(path[root:far])
    assert not set(path).intersection((x, -1, 0) for x in range(2*h))
    return len(caplinks), len(links)


def mult(a, b):
    # Quaternion labels 1, i, j, k and their negatives.
    table = ((1, 2, 3, 4), (2, -1, 4, -3), (3, -4, -1, 2), (4, 3, -2, -1))
    return (1 if a*b > 0 else -1)*table[abs(a)-1][abs(b)-1]


def inv(a):
    return a if abs(a) == 1 else -a


def arm_test(bias):
    group = (-4, -3, -2, -1, 1, 2, 3, 4)
    joint = defaultdict(Fraction)
    for x in (-1, 1):
        f = 1 if x == 1 else 3
        pairs = set()
        for a, b in product(group, repeat=2):
            u, v = mult(f, a), mult(b, inv(f))
            t = mult(u, v)
            c = mult(mult(u, 2), inv(u))
            pairs.add((u, t))
            weight = 1 + (bias if abs(b) <= 2 else -bias)
            joint[x, t, c] += weight / 128
        assert len(pairs) == 64
    assert sum(joint.values()) == 1
    value = Fraction()
    for x, t in product((-1, 1), group):
        px = sum(joint[x, t, c] for c in (-2, 2))
        assert px == Fraction(1, 16)
        for c in (-2, 2):
            f = joint[x, t, c] / px
            h = (joint[x, t, c] + joint[-x, t, c]) / (2*px)
            value += px*(f-h)**2 / (2*(f+h))
    return value


def marginal(law, keep):
    result = defaultdict(float)
    for key, p in law.items():
        result[tuple(key[i] for i in keep)] += p
    return result


def posterior_test():
    # X, W, T, first reading, second reading, two discarded shell records.
    p = {key: (1 + (sum(3**i*x for i, x in enumerate(key)) % 19))
         for key in product(range(2), repeat=7)}
    p = {key: prob / sum(p.values()) for key, prob in p.items()}
    xw, other = marginal(p, (0, 1)), marginal(p, range(1, 7))
    w = marginal(p, (1,))
    q = {k: xw[k[:2]]*other[k[1:]]/w[k[1:2]] for k in p}
    fs = [tuple(range(7-i)) for i in range(3)]
    zs = [tuple(range(3+i)) for i in range(3)]
    laws = {s: (marginal(p, s), marginal(q, s)) for s in set(fs+zs)}

    def divergence(s):
        a, b = laws[s]
        return fsum(y*log(y/b[k]) for k, y in a.items())

    def square(s, r):
        # Integrate directly in u = t/(1+t) by composite Simpson quadrature.
        assert set(r) <= set(s)
        a, b = laws[s]
        c, d = laws[r]
        n = 512
        vals = []
        for k, y in a.items():
            j = tuple(k[s.index(i)] for i in r)
            det = y*d[j] - b[k]*c[j]
            def term(i):
                u = i/n
                top, sub = y*(1-u) + b[k]*u, c[j]*(1-u) + d[j]*u
                return u*det**2 / (top*sub**2)
            vals.append(fsum((1 if i in (0, n) else 2+2*(i % 2))*term(i)
                             for i in range(n+1))/(3*n))
        return fsum(vals)

    balances = [square(f, z) for f, z in zip(fs, zs)]
    for i in (1, 2):
        lhs = balances[i-1] - balances[i]
        charge = square(zs[i], zs[i-1])
        removed = square(fs[i-1], fs[i])
        assert abs(lhs - charge - removed) < 1e-10
        assert abs(charge - divergence(zs[i]) + divergence(zs[i-1])) < 1e-10
        pre, pre0 = laws[zs[i-1]]
        post, post0 = laws[zs[i]]
        tri = 0
        for k, y in post.items():
            f = y/pre[k[:-1]]
            h = post0[k]/pre0[k[:-1]]
            tri += pre[k[:-1]]*(f-h)**2/(2*(f+h))
        assert 0 < tri <= charge and removed > 0
    return balances


def surface_tilt():
    # A positive channel on a surface with unequal masses and a tilted exterior.
    base, tilted = [0.98, 0.02], [0.70, 0.30]
    channel = [[0.75, 0.25], [0.02, 0.98]]
    def marginal_at(weight):
        return [sum(u*row[v] for u, row in zip(weight, channel)) for v in range(2)]
    def information(weight):
        target = marginal_at(weight)
        return fsum(w*x*log(x/y) for w, row in zip(weight, channel)
                    for x, y in zip(row, target))
    ref = marginal_at(base)
    l4 = fsum(u*y*(x/y-1)**4 for u, row in zip(base, channel)
              for x, y in zip(row, ref))
    tilt2 = fsum(v*v/u for u, v in zip(base, tilted))
    upper = (tilt2*l4)**0.5
    assert tilt2 < 8 and information(base) < information(tilted) <= upper
    return information(base), information(tilted), upper


def modes():
    m = 1024
    period, side = 16*m, 1024*m
    c = 1/cosh(period/(2*m*m))
    bit = c*c/(4-c*c)
    energy = 2*asinh(sin(pi/side))
    massless = (asin(1/cosh(period*energy/2))/pi)**2
    massive = -log(tanh(period/(2*m)))
    assert bit > 0.33 and massless > 0.2 and 0 < massive < 1e-5
    for wait in (0, 3, 100):
        assert abs(exp(-(wait+1)/m)/exp(-wait/m)-exp(-1/m)) < 1e-14
    return bit, massless, massive


if __name__ == '__main__':
    print('upper and whole graph edge counts', [geometry(h, q) for h, q in
                                                [(4, 2), (6, 4), (8, 6)]])
    print('double cube graph controls', [geometry(h, q, True) for h, q in
                                          [(4, 2), (6, 4), (8, 6)]])
    values = [arm_test(x) for x in (Fraction(0), Fraction(1, 3), Fraction(1))]
    assert values[0] == 0 < values[1] < values[2] == Fraction(1, 3)
    print('two arms, biased second, lost second randomization', *values)
    print('integrated squared residuals', posterior_test())
    print('ordinary and tilted information, surface upper', surface_tilt())
    print('slow bit, massless lower, massive one-mode upper', modes())
