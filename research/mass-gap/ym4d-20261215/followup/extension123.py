"""Exact controls for the two exceptional decisions of AC123b."""
from fractions import Fraction as Q
from itertools import product

# A visible adjoint label a, a rare true defect b, a free interior sign x,
# and a free exterior sign y. Here a defect is shared across both sides.
s = Q(1, 128)
t = Q(1, 8)
law = {}
for a, b, x, y in product(range(2), repeat=4):
    p = Q(1, 2) if a else Q(1, 64)
    law[a, b, x, y] = (s if a else 1-s) * (p if b else 1-p) / 4
assert sum(law.values()) == 1


def mean(f):
    return sum(w * f(k) for k, w in law.items())


def flag(u):
    a, b, x, y = u
    return bool(b or (a and x == y) or (not a and x and y))


def by_label(f, a):
    return mean(lambda u: f(u) * (u[0] == a)) / (s if a else 1-s)


# A refined interior alphabet allows a flag to change under the swap.
# Suppress the extra flag at the ordinary label by instead using a rare
# independent value of x for the non-defective state.
for u in law:
    a, b, x, y = u
    if not a:
        law[u] *= 2*(Q(1, 8) if x else Q(7, 8))
assert sum(law.values()) == 1
p = [by_label(flag, a) for a in range(2)]
assert p[0] < t < p[1]
budget = mean(flag)
assert mean(lambda u: p[u[0]] > t or flag(u)) <= budget/t + budget
moved = 0
for f0, g0 in product(range(1, 4), repeat=2):
    def f(u):
        a, b, x, _ = u
        return (1 + 3*a) * (11*b - f0*x + 1)

    def g(u):
        a, b, _, y = u
        return (1 + 2*a) * (13*b - g0*y + 4)

    q = [by_label(f, a) for a in range(2)]
    # M=F here because the boundary retains the full inner reading.
    err = mean(lambda u: (f(u)-q[u[0]])*(p[u[0]] <= t and not flag(u))*g(u))
    same = cross = stale = Q(0)
    for u, v in product(law, repeat=2):
        a, b, x, y = u
        if a != v[0] or p[a] > t:
            continue
        mass = law[u]*law[v]/(s if a else 1-s)
        hit = b != v[1]
        new = u if hit else (a, b, v[2], y)
        moved += int(not hit and flag(new) != flag(u))
        same += mass*(hit and not flag(u))*f(u)*g(u)
        cross += mass*((not hit and not flag(new))-(not flag(u)))*f(v)*g(u)
        stale -= mass*(hit and not flag(u))*f(v)*g(u)
    assert same + cross == err and same + stale != err
    norms = mean(lambda u: f(u)**2)*mean(lambda u: g(u)**2)
    assert same**2 <= t*t*norms and cross**2 <= 3*t*norms
assert moved
print("non-invariant flag", p, "moved", moved)


# H is uniformly unlikely given either side, but p(A) need not be small
# after weighting by one of the squared readings.
rare = {(0, 0, 0): 1-s, (1, 1, 0): s/2,
        (1, 0, 1): s/4, (1, 0, -1): s/4}
norm = sum(w*x*x for (a, h, x), w in rare.items())
assert (s/2)/(1-s/2) <= s
assert sum(w*h*x*x for (a, h, x), w in rare.items()) == 0
assert sum(w*(Q(a, 2))*x*x for (a, h, x), w in rare.items()) == norm/2
assert sum(w*x for (a, h, x), w in rare.items() if a) == 0
print("squared tilt", norm, "posterior bad probability", Q(1, 2))
