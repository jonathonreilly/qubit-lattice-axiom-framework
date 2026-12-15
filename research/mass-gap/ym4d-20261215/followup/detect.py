"""Finite controls for the conserved two-point spectral example.

Uses Fraction only.  The finite product enforces a finite number of zeros.
The smooth infinite construction is justified in detect.md instead.
"""
from fractions import Fraction as Q
from math import factorial


def coefficients(count, copies):
    """Multiply by (2**j-x)/(2**j-1) once for each requested root."""
    p = [Q(1)]
    for j in range(1, count + 1):
        for _ in range(copies):
            a = 2**j
            out = [Q(0)] * (len(p) + 1)
            for k, coefficient in enumerate(p):
                out[k] += coefficient * a / (a - 1)
                out[k + 1] -= coefficient / (a - 1)
            p = out
    return p


def check_nodes(p, count, multiplicity):
    # The second quantity is the dilational logarithmic moment divided
    # by log(4), after cancellation of the ordinary moment.
    assert sum(p) == 1
    for j in range(1, count + 1):
        weights = [a * 2**(j * n) for n, a in enumerate(p)]
        assert sum(weights) == 0
        logmoment = sum(n * a for n, a in enumerate(weights))
        assert (logmoment == 0) == (multiplicity == 2)


# For point-sample controls use a piecewise-linear, compact plateau.
# Smoothness is not needed for these particular finite assertions.
def reading(p, x, scale):
    return sum(
        a * max(0, min(1, 2 - Q(x, scale * 4**n)))
        for n, a in enumerate(p)
    )


def main():
    n = 12
    doubled = coefficients(n, 2)
    single = coefficients(n, 1)
    check_nodes(doubled, n, 2)
    check_nodes(single, n, 1)
    # Use one exact reading at s=2 to construct a vanishing combination.
    u = reading(doubled, 2, 1)
    assert u != 1 and u != 0

    def v(s):
        return (reading(doubled, s, 1) - u * reading(doubled, s, 2)) / (1-u)

    assert v(0) == v(1) == 1 and v(2) == 0
    assert reading(doubled, 2, 1) != 0  # no matching without the correction
    bound = sum(map(abs, doubled)) * (1 + abs(u)) / abs(1-u)
    eps = Q(1, 1) / (1 + bound)
    # On s >= 1 the perturbation of the unit background is strictly
    # positive, tested at all breakpoints of the piecewise-linear model.
    for k in range(len(doubled) + 1):
        for s in (4**k, 2 * 4**k):
            assert abs(v(s)) <= bound and 1 + eps * v(s) > 0
    assert 2 * factorial(4) == 48
    print("Double roots, single-root failure, point matching and positivity verified.")


if __name__ == "__main__":
    main()
