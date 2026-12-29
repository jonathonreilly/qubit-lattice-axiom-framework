"""VG264. Exact local controls only. No Wilson trajectory data."""
from fractions import Fraction as F
from itertools import product


def reset(p, s):
    marginal = (1-p, p)
    return [marginal[i] * (s*(i == j) + (1-s)*marginal[j])
            for i, j in product(range(2), repeat=2)]


def divergence(p, q):
    return sum((x-y)**2/(x+y) for x, y in zip(p, q) if x+y)


def mean(p, f):
    return sum(x*y for x, y in zip(p, f))


def check():
    # Posterior variance for an equiprobable binary label and the score in (4).
    for j, s in product((4, 16, 64, 256), (F(1, 3), F(3, 4))):
        r = F(1, j*j)
        p, q = reset(r, s), reset(2*r, s)
        assert sum(p) == sum(q) == 1
        d = divergence(p, q)
        mix = [(x+y)/2 for x, y in zip(p, q)]
        posterior = [x/(x+y) for x, y in zip(p, q)]
        score = [2*x-1 for x in posterior]
        assert mean(mix, score) == 0
        assert mean(p, score)-mean(q, score) == d
        assert mean(mix, [x*x for x in score]) == d/2
        assert 0 < d <= 12*r
        # Deleting the amplitude restriction would allow this discrepancy.
        difference = j*j*(q[3]-p[3])
        assert difference == s+3*(1-s)*r and difference >= s

    # The lower conditional mass on BOTH sides of a median matters.
    for a, b, c in product(range(9), repeat=3):
        if a+b+c != 8:
            continue
        law = [F(x, 8) for x in (a, b, c)]
        values = [-2, 0, 7]
        center = mean(law, values)
        variance = mean(law, [(x-center)**2 for x in values])
        if a+b >= 2 and b+c >= 2:
            assert center**2 <= 4*variance
        if c == 8:
            assert center**2 > 4*variance

    # Appendix A.2 normalization, also with a zero in the input density.
    for t in map(F, (0, 1, 7, 127)):
        p, q = (F(1, 2), F(1, 2)), (F(1), F(0))
        pt = [(x+t*y)/(1+t) for x, y in zip(p, q)]
        chi = sum((y-x)**2/x for x, y in zip(pt, q))
        assert chi == 1/(1+2*t)
        # Derivative of log((1+2t)/(1+t)).
        derivative = 2/(1+2*t)-1/(1+t)
        assert chi/(1+t) == derivative
        if t:
            assert chi != derivative
    print("VG264: posterior, amplitude, median and entropy controls passed")


if __name__ == "__main__":
    check()
