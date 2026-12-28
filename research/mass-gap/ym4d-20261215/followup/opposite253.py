"""OD253. Finite proof diagnostics, using only the standard library."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import cos, erfc, exp, hypot, isclose, log, sin, sqrt


def faces_and_pairs():
    # Genuine 4D periodic edge lists. Check isolation of every chosen pair.
    side = 5
    def step(x, i):
        return x[:i] + ((x[i] + 1) % side,) + x[i + 1:]
    faces, incidence, pairs = {}, {}, {}
    for x in product(range(side), repeat=4):
        for i, j in combinations(range(4), 2):
            p = x, i, j
            edges = ((x, i), (step(x, i), j), (step(x, j), i), (x, j))
            faces[p] = edges
            pairs[p] = (edges[0], edges[2])
            for e in edges:
                incidence.setdefault(e, set()).add(p)
    assert all(len(t) == 6 for t in incidence.values())
    used, colors = {}, {}
    for p, (e, f) in pairs.items():
        assert incidence[e] & incidence[f] == {p}
        touched = incidence[e] | incidence[f]
        color = next(c for c in range(300) if all((q, c) not in used for q in touched))
        colors[p] = color
        for q in touched:
            used[q, color] = p
    # Validate directly from face edges. The all-one-color proposal fails.
    owners = {e: set() for e in incidence}
    for p, pair in pairs.items():
        for e in pair:
            owners[e].add(p)
    overlaps = [set().union(*(owners[e] for e in face)) for face in faces.values()]
    assert all(len({colors[p] for p in t}) == len(t) for t in overlaps)
    assert any(len(t) > 1 for t in overlaps)
    print("periodic faces, colors", len(faces), len(set(colors.values())))


def qmul(x, y):
    a, b, c, d = x
    e, f, g, h = y
    return (a*e-b*f-c*g-d*h, a*f+b*e+c*h-d*g,
            a*g-b*h+c*e+d*f, a*h+b*g-c*f+d*e)


def qbar(x):
    return (x[0], -x[1], -x[2], -x[3])


def mixed_phase():
    # Effective variables x and y on perpendicular base radii. The first
    # tangent is shared. Recover the original opposite link via frozen factors.
    A, B = (0.5, 0.5, -0.5, 0.5), (0, 0, 1, 0)
    for lam in (1, 4, 19, 80):
        def phase(s, z, mixed):
            x = (cos(s/lam), 0, sin(s/lam), 0)
            y = (0, cos(z/lam), sin(z/lam), 0)
            # x A U^-1 B = x y^-1, so U = B y A
            U = qmul(B, qmul(y, A))
            loop = qmul(qmul(qmul(x, A), qbar(U)), B)
            return lam**2 * (mixed * loop[0] + 7*x[0] - 9*U[3])
        def rect(mixed):
            return sum(i*j*phase(i*.05, j*.04, mixed)
                       for i, j in product((-1, 1), repeat=2))
        expected = 4*lam**2*sin(.05/lam)*sin(.04/lam)
        assert abs(rect(1)-expected) < 1e-9
        assert .5*.1*.08 <= rect(1) <= 2*.1*.08
        assert abs(rect(0)) < 1e-9
    print("opposite mixed rectangle isolated")


def frame():
    # A genuinely redundant rational tight frame, tested by exact arithmetic.
    vectors = [(1, 0), (0, 1), (Q(3, 5), Q(4, 5)), (Q(-4, 5), Q(3, 5))]
    b = Q(1, 2)
    def dot(u, v):
        return sum(x*y for x, y in zip(u, v))
    def residual(scores, weight):
        mean = [weight*dot(scores, u) for u in zip(*vectors)]
        return weight*dot(scores, scores)-dot(mean, mean)
    for scores in product(range(-2, 3), repeat=4):
        assert residual(scores, b) >= 0
    assert residual([v[0] for v in vectors], b) == 0
    assert residual([v[0] for v in vectors], 1) < 0
    print("heat derivative and missing weights tested")


def occupied_grid():
    labels = list(product((0, 3, 11), repeat=4))
    for active in (labels, labels[::4], labels[2:39:3]):
        rank = [{v: i for i, v in enumerate(sorted(set(x[j] for x in active)))}
                for j in range(4)]
        for x in active:
            near = 0
            for y in active:
                adjacent = all(abs(rank[j][x[j]]-rank[j][y[j]]) <= 1 for j in range(4))
                witness = any(min(x[j], y[j]) < z[j] < max(x[j], y[j])
                              for j in range(4) for z in active)
                assert adjacent == (not witness)
                near += adjacent
            assert near <= 81
    print("ordered witness count tested")


def adverse():
    def tail(x):
        return erfc(x/sqrt(2))/2
    for q in (0.08, 1-exp(-1)):
        for L in (8, 16, 28):
            p = exp(-L*L/4)
            u = 2*q*p*(1-p)
            for t in (-L/8, -1/L, 0, 1/L, L/8):
                a, d = 1-q*p, 1-q*(1-p)
                b = q*sqrt(p*(1-p))*exp(t*L)
                top = (a+d+hypot(a-d, 2*b))/2
                log_norm = t*t/2 - t*u*L + log(top)
                assert log_norm <= 17*t*t+1e-12
            for threshold in (.9*L, L+4):
                row0, row1 = [tail(threshold-L*(i-u)) for i in (0, 1)]
                prob = [(1-f)*row0+f*row1 for f in (q*p, q*(1-p))]
                mean = (1-p)*prob[0]+p*prob[1]
                norm_sq = ((1-p)*(prob[0]-mean)**2+p*(prob[1]-mean)**2)/(mean*(1-mean))
                formula = p*(1-p)*q*q*(1-2*p)**2*(row1-row0)**2/(mean*(1-mean))
                assert isclose(norm_sq, formula, rel_tol=1e-12)
                if L == 28:
                    assert norm_sq > .99*q*row1/2
                    assert norm_sq < 1.01*q*row1/2
                    # The squared end concentrated at the rare state sees
                    # frequent events in spite of vanishing ordinary mass.
                    assert prob[1] > 10**60 * mean
                    print("q, threshold, raw prediction squared", q, threshold, norm_sq)
    for J in (16, 256, 4096):
        slow = J**-4*exp(-8*log(J)/J**2)
        fast = (1-J**-4)*J**-8
        assert slow/(slow+fast) > .99
        assert J**-3*J**4 > 2
    masses = [2**(-j) for j in range(1, 25)]
    assert sum(M**3/M**2 for M in masses) < 1
    assert sum(M**2/M**2 for M in masses) == len(masses)
    print("gapped, tower and threshold controls tested")


if __name__ == "__main__":
    faces_and_pairs()
    mixed_phase()
    frame()
    occupied_grid()
    adverse()

