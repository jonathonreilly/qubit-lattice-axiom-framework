"""RL307. Run with python3 critic307.py. Exact finite controls, no Wilson sampling."""
from fractions import Fraction as Fr
from itertools import product
from math import prod

ONE = (1, 0, 0, 0)
ZERO = (0, 0, 0, 0)


def scale(c, v):
    return tuple(c * x for x in v)


def add(*vectors):
    return tuple(map(sum, zip(*vectors)))


def conj(a):
    return (a[0], *scale(-1, a[1:]))


def mul(a, b):
    w, x, y, z = a
    t, i, j, k = b
    return (w*t-x*i-y*j-z*k, w*i+x*t+y*k-z*j,
            w*j-x*k+y*t+z*i, w*k+x*j-y*i+z*t)


def ad(a, v):
    return mul(a, mul(v, conj(a)))


def cross(u, v):
    return mul((0, *u), (0, *v))[1:]


def unit(t):
    a, b, c = t + 1, t % 4 - 2, 3 - t % 5
    r, d = a*a + b*b + c*c, 100
    return scale(Fr(1, d*d+r), (d*d-r, 2*a*d, 2*b*d, 2*c*d))


def differentiate(path):
    # Multiply values and derivatives on the original links by Leibniz.
    q, dq = ONE, ZERO
    for a, da in path:
        q, dq = mul(q, a), add(mul(dq, a), mul(q, da))
    return q, dq


def rotations():
    n = 5
    top = [unit(b+3) for b in range(n)]
    rungs = [unit(2*b+2) for b in range(n+1)]
    g = [ONE]
    for t in top:
        g.append(mul(g[-1], t))
    x = list(map(mul, g, rungs))
    bottom = [mul(conj(x[b]), mul(unit(b+1), x[b+1])) for b in range(n)]
    t = [Fr(2-b, 3+b) for b in range(n)]
    r = [Fr(1+b, 3+2*b) for b in range(n+1)]
    l = [-y for y in t]
    loops = []
    for b in range(n):
        p = list(range(b)) + [n+b, 2*n+1+b, n+1+b] + list(range(b, -1, -1))
        loops.append((p, b+2))
    missed_rotation = False
    for k in range(3):
        i = tuple(int(m == k) for m in range(3))
        axis = (0, *i)
        vals = top + rungs + bottom
        gens = [scale(h, ad(conj(u), axis))
                for h, u in zip(t+r+l, g[:-1]+g+x[:-1])]
        corrections, targets = [], []

        def raw(b, fields):
            p, split = loops[b]
            path = [(vals[e], mul(fields[e], vals[e])) for e in p]
            return differentiate(path[:split] + [(conj(u), conj(du))
                                                  for u, du in path[split:]])

        for b in range(n):
            q, dq = raw(b, gens)
            assert q == unit(b+1) and q[0] > Fr(1, 2)
            u = q[1:]
            a = sum(t[:b]) + r[b] + l[b]
            y = sum(t[:b+1]) + r[b+1]
            c = a - y
            naive = scale(c*q[0], i)
            assert dq[1:] == add(naive, scale(a+y, cross(i, u)))
            missed_rotation |= dq[1:] != naive
            # Allow a nonzero covariance truncation error.
            goal = scale(c+Fr(1, (b+4)**3), i)
            targets.append(goal)
            z = add(goal, scale(-1, dq[1:]))
            dot = sum(m*j for m, j in zip(z, u))
            v = add(scale(q[0], z), cross(u, z), scale(dot/q[0], u))
            corrections.append(ad(conj(x[b]), (0, *v)))
        changed = gens[:2*n+1] + list(map(add, gens[2*n+1:], corrections))
        assert all(raw(b, changed)[1][1:] == targets[b] for b in range(n))
    assert missed_rotation, "a missing rotation escaped the fixture"


def energy(p, h):
    # n=3. Enumerate all target raw links and both possible source classes.
    order = (3, 0, 2, 1)
    by_prefix = [{} for _ in range(5)]
    for row in product((-1, 1), repeat=10):
        a, b, r = row[:3], row[3:6], row[6:]
        label = prod(a[j]*b[j]*r[j]*r[j+1] for j in (0, 2)) > 0
        for start in (True, False):
            prob = h*(label == start) + (1-h)*(p if label else 1-p)
            mass = (p if start else 1-p)*prob / 512
            for length, counter in enumerate(by_prefix):
                key = (a, b, tuple(r[j] for j in order[:length]))
                weight, signal = counter.get(key, (0, 0))
                counter[key] = weight+mass, signal+mass*(start-p)
    moments = []
    for counter in by_prefix:
        assert sum(w for w, _ in counter.values()) == 1
        moments.append(sum(s*s/w for w, s in counter.values()) / (p*(1-p)))
    return tuple(b-a for a, b in zip(moments, moments[1:]))


if __name__ == "__main__":
    rotations()
    print("Exact raw-path derivatives and corrections agree. Rotation omission detected.")
    for retention in (Fr(1, 2), Fr(999, 1000), Fr(1)):
        gains = energy(Fr(1, 10**8), retention)
        assert gains == (0, 0, 0, retention**2)
        print("Interval retention", retention, "rung gains", *gains)
