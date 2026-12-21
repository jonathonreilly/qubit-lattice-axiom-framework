"""Finite diagnostics for TR134. No Wilson samples or asymptotic certificates."""
from fractions import Fraction
from math import exp, log, sinh, sqrt

def one_frequency():
    # Double integral of exp(-w |t-u|) over the unit square, by integration
    # on a triangle. In the reflected pair |t-u| is replaced by t+u+lag.
    w = 0.4
    variance = 2 * (w - 1 + exp(-w)) / w**2
    laplace = (1 - exp(-w)) / w
    def moment(v, c):
        return exp(-v) * sinh(c) / c
    target = [moment(variance, exp(-w * lag) * laplace**2) for lag in (4, 8)]
    assert target[0] > target[1]
    previous = 1
    for n in (4, 8, 16, 32, 64):
        grid = [(j + 0.5) / n for j in range(n)]
        def integral(kernel):
            return sum(kernel(t, u) for t in grid for u in grid) / n**2
        v = integral(lambda t, u: exp(-w * abs(t - u)))
        values = [moment(v, integral(lambda t, u: exp(-w * (lag + t + u))))
                  for lag in (4, 8)]
        error = max(abs(x-y) for x, y in zip(values, target))
        assert 0 < error < previous / 3
        previous = error
        # Independent uniform rotations of the rows erase every cross term.
        assert abs(variance - 1 / n) > 0.6
    print("single frequency: two reflected midpoint moments converge, independent row rotations fail")

def phase_spread():
    # Two Bernoulli laws, reference uniform, local observation the first bit.
    for j in (3, 8, 32, 128, 1024):
        u = 1 / j**2
        v = 1 - u
        spread = v - u
        sigma = sqrt(u*v)
        z = 2*sigma
        entropy = v*log(2*v) + u*log(2*u)
        assert 2*exp(-entropy)-1 <= z + 1e-14
        assert z*spread <= 2*sigma + 1e-14
        assert entropy >= log(2) - log(1 + 2/(j*spread)) - 1e-14
    # A closed graph need not take the midpoint value at its first superlevel.
    def graph(x):
        return [0] if x < 0 else [1] if x > 0 else [0, 1]
    threshold = Fraction(1, 2)
    first = min(x for x in range(-10, 11) if max(graph(x)) >= threshold)
    assert min(graph(first)) < threshold < max(graph(first))
    assert threshold not in graph(first)
    print("phase spread: entropy and affinity bounds hold, midpoint selection fails")

def periodic_test():
    # Threshold in units of delta. Include both signs around the phase mean.
    for j in (2, 4, 16, 32, 128):
        for r in (1, 1.25, 1.5):
            for c in (-2, 0, r):
                for i in range(-300, 401):
                    y = i / 100
                    x = abs(y-c)
                    phi = min(1, max(0, y-1))
                    assert exp(-2*x-j*x*x) <= 1-phi+(r-1)+exp(-j/4)+1e-14
    # Dropping the linear term invalidates the O(1/J) penalty argument.
    j = 64
    x = 1/(2*j)
    assert exp(-j*x*x) > 1-x+exp(-j/4)
    assert exp(-15/44) > 0.5 + 2**-20
    assert log(44) > 3.775
    assert (64 * Fraction(1, 11) - 3) / 63 == Fraction(31, 693)
    assert Fraction(31, 693) > Fraction(1, 32)
    print("periodic test: ramp bound holds, quadratic-only replacement fails")

if __name__ == "__main__":
    one_frequency()
    phase_spread()
    periodic_test()
