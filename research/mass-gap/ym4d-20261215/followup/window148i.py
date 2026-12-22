"""Finite controls for CW148i. Exact tilted likelihoods and power products."""

from fractions import Fraction as Q


def tilts():
    # Unscaled energies and multiplicities on one finite sample space.
    energy = [0, 1, 2, 4, 5]
    multiplicity = [1, 6, 1, 2, 11]
    probe = [Q(8, 7), Q(1, 2), Q(7), Q(1, 5), Q(1, 3)]

    def weights(t):
        return [n * t**e for n, e in zip(multiplicity, energy)]

    def law(t):
        w = weights(t)
        return [a / sum(w) for a in w]

    def moment(p, f):
        return sum(a * b for a, b in zip(p, f))

    def collision(x, y):
        return sum(a * a / b for a, b in zip(law(x), law(y)))

    def ratio(x, y):
        return sum(weights(y)) * sum(weights(x*x/y)) / sum(weights(x))**2

    cases = 0
    for x, y in [(Q(1, 3), Q(1, 4)), (Q(1, 4), Q(1, 3)),
                 (Q(7, 10), Q(3, 5)), (Q(2, 3), Q(3, 4))]:
        assert collision(x, y) == ratio(x, y) > 1
        assert ratio(y, x) != ratio(x, y)
        assert moment(law(x), probe)**2 < moment(law(y), [v*v for v in probe]) * ratio(x, y)
        likelihood = [a/b for a, b in zip(law(x), law(y))]
        assert moment(law(x), likelihood)**2 == moment(
            law(y), [v*v for v in likelihood]) * ratio(x, y)
        if ratio(x, y) > ratio(y, x):
            assert moment(law(x), likelihood)**2 > moment(
                law(y), [v*v for v in likelihood]) * ratio(y, x)
            cases += 1
    assert cases == 2
    print("four exact collisions, two failures with reversed likelihood")


def powers():
    # Exponentiate CW (8) to integer powers. Include a static tensor
    # multiplicity and a common spectral rescaling for the slope inequality.
    tested = 0
    for eigen in [(Q(1), Q(7, 8), Q(1, 8)), (Q(1), Q(1), Q(1, 3))]:
        for b in range(2, 10):
            for s in range(3*b, 4*b+2):
                r = s // b
                v = (2*r-1)*b
                for scale in (Q(1), Q(11, 10), Q(7, 8)):
                    def trace(t):
                        return 5 * sum((e * scale)**t for e in eigen)
                    a = trace(b) * trace(v) / trace(r*b)**2
                    h = trace(b) / trace(s)
                    ratio = trace(s) / trace(v)
                    assert (ratio * a)**(s-b) >= h**(v-s)
                    if scale == 1:
                        assert trace(r*b)**2 * a >= h
                    tested += 1
    for q in (21, 25, 100):
        sigma = (5-Q(103, q)) / 36
        assert sigma > 0 and (1+Q(1, q))*Q(103, 36) == 3-sigma
    print(f"{tested} exact slope checks, three scale exponents")


if __name__ == "__main__":
    tilts()
    powers()
