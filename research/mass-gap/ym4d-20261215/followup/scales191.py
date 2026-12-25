"""Finite controls for SC191, using exact dyadic arithmetic in binary64."""
from itertools import product
from math import dist

R = 4
zero = (0, 0, 0)
axis = (1, 0, 0)
I = (1, 2, 3)
C = (2, 3, 1)    # a 120-degree colour rotation
D = (1, -2, -3)  # a half turn

def act(g, a):
    return tuple(a[k-1] if k > 0 else -a[-k-1] for k in g)

def inv(g):
    return tuple(next((j+1) * (1 if k > 0 else -1)
                      for j, k in enumerate(g) if abs(k) == i)
                 for i in (1, 2, 3))

def gauge(x):
    return act(C if sum(x) % 3 else I, D if x[1] % 2 else I)

def step(x, k, d):
    return tuple(t + d * (i == k) for i, t in enumerate(x))

def vertices(h):
    return product(range(-R, R+1, h), repeat=3)

def run(curved=False, omit=False):
    def link(x, k):
        y = step(x, k, 1)
        twist = C if curved and x == zero and k == 0 else I
        return act(gauge(x), act(twist, inv(gauge(y))))

    def transport(x, b, value):
        # Move the value from b to x, one fine step at a time.
        for k in range(3):
            while x[k] != b[k]:
                d = 1 if x[k] > b[k] else -1
                y = step(b, k, d)
                edge = inv(link(b, k)) if d > 0 else link(y, k)
                value = act(edge, value)
                b = y
        return value

    old = {v: axis if v == zero else zero for v in vertices(R)}
    for h in (2, 1):
        new = {}
        for v in vertices(h):
            corners = product(*[(t-h, t+h) if t % (2*h) else (t,) for t in v])
            data = [old[b] if omit else transport(v, b, old[b]) for b in corners]
            new[v] = tuple(sum(c)/len(data) for c in zip(*data))
        old = new

    assert old[zero] == axis
    assert all(a == zero for v, a in old.items() if max(map(abs, v)) == R)
    if not curved and not omit:
        for v, a in old.items():
            t = (R-abs(v[0]))*(R-abs(v[1]))*(R-abs(v[2]))/R**3
            assert a == act(gauge(v), (t, 0, 0))
    return max(dist(a, act(link(v, k), old[step(v, k, 1)]))
               for v, a in old.items() for k in range(3) if v[k] < R)

flat = run()
bad = run(omit=True)
curved = run(curved=True)
assert flat == 1/R and bad > flat and curved > flat
assert act(C, D) != act(D, C)
print("max unit-edge defects, flat / no transport / curved", flat, bad, curved)
