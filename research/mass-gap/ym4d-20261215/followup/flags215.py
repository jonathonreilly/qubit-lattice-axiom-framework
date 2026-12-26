"""Exact small controls for FL215, using two coupled signs and no Wilson data."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import prod

rows = tuple(product((-1, 1), repeat=2))
cells = range(2)
k = F(1, 4)


def H(x, y):
    return 4 if x == y else 3


# Single-side factors couple the two private cells. P is reversible and positive.
def side(x):
    return 1 + k*x[0]*x[1]


joint = {(x, y): side(x)*side(y)*prod(H(u, v) for u, v in zip(x, y))
         for x, y in product(rows, repeat=2)}
total = sum(joint.values())
joint = {xy: w/total for xy, w in joint.items()}
mu = {x: sum(joint[x, y] for y in rows) for x in rows}
P = {(x, y): joint[x, y]/mu[x] for x, y in joint}
assert len(set(mu.values())) > 1

# Integrate against uniform two-point Haar. Derive exp(-epsilon) from all odds.
signs = (-1, 1)
q = min(F(H(a, b)*H(c, d), H(a, d)*H(c, b))
        for a, b, c, d in product(signs, repeat=4))
marg = {a: F(sum(H(a, b) for b in signs), 2) for a in signs}
rank1 = {(a, b): q*marg[a]*marg[b]/(sum(marg.values())/2)
         for a, b in product(signs, repeat=2)}
assert all(q*q*H(a, b) <= r <= H(a, b) for (a, b), r in rank1.items())


def local(x, y, bad):
    accept = F(0) if bad else rank1[x, y]/H(x, y)
    return ((0, 0, accept), (1, x, (1-accept)/2), (2, y, (1-accept)/2))


def reverse(z):
    g, wall, marks = z
    return g, wall[::-1], tuple((3-t if t else 0, u) for t, u in marks)


def split(grids):
    # g=2 has two private cells. For g=0 or 1, that coordinate is the wall.
    data = defaultdict(F)
    for (x, y), w in joint.items():
        for g in grids:
            wall = () if g == 2 else (x[g], y[g])
            choices = [local(x[i], y[i], wall == (-1, -1)) for i in cells if i != g]
            for options in product(*choices):
                z = g, wall, tuple((t, u) for t, u, p in options)
                data[x, y, z] += w*prod(p for t, u, p in options)/len(grids)
    return {key: w for key, w in data.items() if w}


def collapse(data, key):
    answer = defaultdict(F)
    for (x, y, z), w in data.items():
        answer[x, y, key(z)] += w
    return answer


def conditionals(data):
    m, l, r = defaultdict(F), defaultdict(F), defaultdict(F)
    for (x, y, z), w in data.items():
        m[z] += w
        l[x, z] += w
        r[z, y] += w
    return (m, {(x, z): l[x, z]/mu[x] for x in rows for z in m},
            {(z, y): r[z, y]/m[z] for y in rows for z in m})


def independent(data):
    m, a, b = conditionals(data)
    return all(data.get((x, y, z), 0) == mu[x]*a[x, z]*b[z, y]
               for x, y, z in product(rows, rows, m))


def verify(grids, cuts=False):
    data = split(grids)
    assert all(data[y, x, reverse(z)] == w for (x, y, z), w in data.items())
    assert independent(data)
    # Keeping the indicators and sides but erasing values breaks the separation.
    assert not independent(collapse(data, lambda z: (z[:2], tuple(t for t, u in z[2]))))
    m, a, b = conditionals(data)
    assert all(sum(a[x, z]*b[z, y] for z in m) == P[x, y] for x, y in joint)
    Q = {(z, w): sum(b[z, x]*a[x, w] for x in rows) for z, w in product(m, m)}
    assert all(sum(m[z]*Q[z, w] for z in m) == m[w] for w in m)
    assert sum(Q[z, w]*Q[w, z] for z, w in Q) == sum(P[x, y]*P[y, x] for x, y in P)
    assert any(m[z]*Q[z, w] != m[w]*Q[w, z] for z, w in Q)
    orbit = {z: min(z, reverse(z)) for z in m}
    reduced = collapse(data, orbit.get)
    n, c, d = conditionals(reduced)
    assert all(n[z]*d[z, x] == mu[x]*c[x, z] for x, z in c)
    for x, y in P:
        aa = sum(a[x, z]*a[y, z]*mu[y]/m[z] for z in m)
        assert sum(c[x, z]*d[z, y] for z in n) == (aa+P[x, y])/2
    # Aggregate directed stationary flows independently of the orbit formula.
    flow = defaultdict(F)
    for (z, w), value in Q.items():
        flow[orbit[z], orbit[w]] += m[z]*value
    for (z, w), value in flow.items():
        assert value == sum(mu[x]*c[x, z]*c[x, w] for x in rows)
    if cuts:
        # Binary cuts of all orbits, evaluating escape from the flow matrix.
        phi = F(1)
        for bits in product((0, 1), repeat=len(n)):
            event = [z for z, use in zip(n, bits) if use]
            p = sum(n[z] for z in event)
            if 0 < p <= F(1, 2):
                escape = sum(flow[z, w] for z in event for w in n if w not in event)
                phi = min(phi, escape/p)
        # The two odd eigenvectors and centered parity span the centered rows.
        avg = sum(mu[x]*prod(x) for x in rows)
        fs = (lambda x: sum(x), lambda x: x[0]-x[1], lambda x: prod(x)-avg)
        ratios = []
        for f in fs:
            x = next(x for x in rows if f(x))
            t = sum(P[x, y]*f(y) for y in rows)/f(x)
            assert all(sum(P[x, y]*f(y) for y in rows) == t*f(x) for x in rows)
            ratios.append(t)
        assert min(ratios) > 0 and phi**2/2 <= 1-max(ratios) <= 4*phi
        print('orbits', len(n), 'cut infimum', phi, 'centered ratio', max(ratios))


def mask_check():
    # A true alarm may overreport a good cell. Do not use it as an iid draw.
    delta = F(3, 4)
    missed = False
    for x, y in product(signs, repeat=2):
        for bad, alarm in ((False, False), (False, True), (True, True)):
            law = defaultdict(F)
            for mask, w in ((True, delta), (False, 1-delta)):
                available = mask or alarm
                if bad:
                    assert available
                    prob = F(1)
                elif mask:
                    assert available
                    prob = (1-rank1[x, y]/H(x, y))/delta
                else:
                    prob = F(0)
                assert 0 <= prob <= 1
                law[0, 0] += w*(1-prob)
                law[1, x] += w*prob/2
                law[2, y] += w*prob/2
            assert all(law[t, u] == p for t, u, p in local(x, y, bad))
            if alarm and not bad:
                # Treating every available cell as an iid candidate overflags.
                missed |= (1-rank1[x, y]/H(x, y))/delta != 1-law[0, 0]
    assert missed


def controls():
    # Rare persistent bit. The unordered ++ event has small relative escape.
    for i in (1, 3, 6):
        p = F(1, 10**i)
        r = 1-p*p
        keep = r+(1-r)*p
        mass = p*keep
        escape = mass*(1-keep)
        assert 0 < mass < F(1, 2) and escape/mass < 1-r <= 4*escape/mass
    # Enumerate adjacent iid triples directly, forgetting the orientation later.
    flow, pair = defaultdict(F), defaultdict(F)
    for x, y, z in product(signs, repeat=3):
        flow[(x, y), (y, z)] += F(1, 8)
        pair[tuple(sorted((x, y))), tuple(sorted((y, z)))] += F(1, 8)
    assert sum(w*left[1]*right[0] for (left, right), w in flow.items()) == 1
    assert sum(w*(left[0]-right[0])**2 for (left, right), w in flow.items()) > 0
    for u in set(left for left, right in pair):
        mass = sum(w for (left, right), w in pair.items() if left == u)
        val = sum(w*sum(right) for (left, right), w in pair.items() if left == u)
        assert val == mass*F(sum(u), 2)
        parity = sum(w*prod(right) for (left, right), w in pair.items() if left == u)
        assert parity == 0


if __name__ == '__main__':
    verify((2,), cuts=True)
    verify((0, 1, 2))
    mask_check()
    controls()
    print('FL215 exact finite checks passed')
