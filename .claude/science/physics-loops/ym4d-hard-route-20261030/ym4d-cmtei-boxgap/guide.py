"""Row 2261 diagnostics. The finite support and the temperatures here are guides."""

from itertools import combinations, product
from math import cos, exp, log, pi, sin, tanh
import os
import resource


def step(x, direction, sizes):
    y = list(x)
    y[direction] = (y[direction] + 1) % sizes[direction]
    return tuple(y)


def cycle_colour(x, size):
    return 2 if size % 2 and x == size - 1 else x % 2


def colour(x, direction, sizes):
    return direction, sum(cycle_colour(x[j], sizes[j]) for j in range(3)
                          if j != direction) % 3


def check_faces(sizes):
    worst = [0, 0]
    for x in product(*(range(n) for n in sizes)):
        for j, k in combinations(range(4), 2):
            face = [(x, j), (step(x, j, sizes), k),
                    (step(x, k, sizes), j), (x, k)]
            labels = [colour(y, d, sizes) for y, d in face if d != 3]
            multiplicity = max(labels.count(c) for c in set(labels))
            temporal = int(k == 3)
            worst[temporal] = max(worst[temporal], multiplicity)
            if temporal:
                assert labels[0] == labels[1]
    assert worst == [1, 2]
    print("spatial/temporal face maxima", sizes, *worst)


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def hilbert(x, y):
    ratios = [log(a) - log(b) for a, b in zip(x, y)]
    return max(ratios) - min(ratios)


def check_chain(beta):
    points = [tuple(sign * int(k == axis) for k in range(4))
              for axis in range(4) for sign in (1, -1)]
    previous = [exp(beta * x[0]) for x in points]
    opposite = [exp(-beta * x[0]) for x in points]
    start = hilbert(previous, opposite)
    largest = 0.0
    for t in range(1, 8):
        field = [exp(beta * (cos(t) * x[1] + sin(t) * x[2])) for x in points]
        def advance(v):
            return [field[i] * sum(p * exp(beta * dot(x, y))
                                   for p, y in zip(v, points))
                    for i, x in enumerate(points)]
        before = hilbert(previous, opposite)
        previous, opposite = advance(previous), advance(opposite)
        after = hilbert(previous, opposite)
        largest = max(largest, after / before)
        assert after <= tanh(beta) * before + 1e-11
    print(f"chain beta={beta:g}, largest step ratio={largest:.7f}, "
          f"ceiling={tanh(beta):.7f}, final/initial={after / start:.7g}")


def check_environment():
    # Inversion sends (H,Y) to (-H,-Y). Endpoints are fresh conditional on H.
    mass = {(h, x, y): 0.5 * (0.9 if x == h else 0.1)
            * (0.9 if y == h else 0.1)
            for h, x, y in product((-1, 1), repeat=3)}
    total = sum(p * x * y for (h, x, y), p in mass.items())
    conditional = sum(p * (x - 0.8*h) * (y - 0.8*h)
                      for (h, x, y), p in mass.items())
    print(f"odd two-state reading: conditional connected={conditional:.7f}, "
          f"unconditional connected={total:.7f}")


if __name__ == "__main__":
    assert os.getpriority(os.PRIO_PROCESS, 0) > 0
    for box in [(3, 4, 5, 3), (4, 4, 4, 4)]:
        check_faces(box)
    for coupling in [0.25, 0.816, 2, 5]:
        check_chain(coupling)
    # beta=g1*log(D) is a slope surrogate, not a release root.
    for d in [10**3, 10**6, 10**9]:
        coupling = 11 * log(d) / (3 * pi**2)
        log_error = log(4 * coupling * 24) + 3 * log(d) + (d-1) * log(tanh(coupling))
        print(f"slope surrogate D={d}, log column density-error exponent={log_error:.4f}")
    check_environment()
    print("per_element: tested finite quaternion row ratios with opposite endpoint fields.")
    print("per_site: checked selected edge labels on every face of the two guide tori.")
    print("per_mode: the inversion-odd sign retains its environmental covariance.")
    print("per_block: seven inhomogeneous transitions contract in the discrete column guide.")
    print("lattice_wide: enumerated column incidences only. No full pressure was evaluated.")
    print("maximum resident set (Darwin bytes)", resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
