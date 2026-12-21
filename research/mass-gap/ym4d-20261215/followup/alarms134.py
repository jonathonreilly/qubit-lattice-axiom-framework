"""AL134. Exact scale, sampling, and threshold checks. Run with assertions."""
from fractions import Fraction as Q
from math import comb


def check_scales():
    for last in range(1, 27):
        scales = [Q(1, 2**j) for j in range(last + 1)]
        cuts = sorted({Q(0), Q(1), *scales, *(t / 4 for t in scales)})
        for z in cuts:
            # Both sides of every jump. Between them the RHS is linear.
            for closed in (False, True):
                low = 2 * sum(t for t in scales if t < z or (closed and t == z))
                high = 2 * sum(t for t in scales if t < 4*z or (closed and t == 4*z))
                assert low >= z - scales[-1] and high <= 16*z
        assert Q(3, 4) + Q(1, 4) == 1
        assert (Q(3, 4) - Q(1, 4))**2 == Q(1, 4)
        assert 2 * sum(scales) < 4
        if last >= 3:
            # One active site, z=1/4, in a sea of nulls.
            for sites in [1, 7, 17, 1024]:
                rate = sum(2 * sites * t * Q(1, sites)
                           for t in scales if t <= Q(1, 4))
                assert rate >= Q(1, 4) - scales[-1]


def check_signs():
    for k in range(2, 23):
        for d in [Q(0), Q(1, 4), Q(-2, 3), Q(1)]:
            p = (1+d)/2
            law = [comb(k, j) * p**j * (1-p)**(k-j) for j in range(k+1)]
            values = [(1-Q(2*j-k, k)**2) / (1-Q(1, k)) for j in range(k+1)]
            assert sum(w*a for w, a in zip(law, values)) == 1-d*d
            moment = sum(w*a*a for w, a in zip(law, values))
            assert moment == ((1 + Q(2, k*(k-1))) * (1-d*d)**2
                              + Q(4,k)*d*d*(1-d*d))
            assert moment <= 1 + Q(2,k*(k-1))


if __name__ == "__main__":
    check_scales()
    check_signs()
    assert 11*3 > 1
    assert (Q(1+3, 16) + Q(3, 1+3)) / 2 == Q(1, 2)
    assert Q(3, 1+3) - Q(1+3, 16) == Q(1, 2)
    # exp(1)>1+1+1/2+1/6=8/3 gives 1-exp(-1)>5/8.
    assert (Q(1, 1000)+2*Q(1, 100000)) / Q(5, 8) < Q(1, 550)
    assert (1-6*Q(1, 550))**2 > Q(44, 45)
    print("Both sides of dyadic jumps, sparse site, sign moments and threshold pass.")
