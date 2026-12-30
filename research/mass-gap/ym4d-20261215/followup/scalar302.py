"""SM302. Exact seam counts and coefficients, no Wilson scaling assumed."""
from fractions import Fraction as Q
from itertools import product


def main():
    safe_bound = Q(89, 100)
    margin = safe_bound * Q(4, 5) - Q(2, 3)
    assert margin == Q(17, 375)
    for n in (512, 1024, 2048, 4096):
        w = n//64
        for shift in (0, n//7, n-1):
            cuts = [shift, (shift+n//2) % n]
            bad = sum(any((cut-x) % n <= w for cut in cuts) for x in range(n))
            assert bad == 2*(w+1)
            assert Q(n-bad, n)**3 >= 1-3*Q(bad, n) >= safe_bound
    # Widening to n/16 would invalidate the chosen success threshold.
    assert Q(7, 8)**3 * Q(4, 5) < Q(2, 3)
    # Binary entropy inequality after projection. Reference is a
    # subprobability. Clear powers for failures of probability j/k.
    for j, k in ((1, 5), (2, 9), (3, 11)):
        e = Q(j, k)
        for q, r in product((Q(1, 8), Q(1, 2)), repeat=2):
            assert q+r <= 1
            exp_kD = ((1-e)/q)**(k-j) * (e/r)**j
            exp_kH = 1/((1-e)**(k-j) * e**j)
            assert q**(k-j)*exp_kD*exp_kH == 1/r**j >= 1
    # Taking the exponent one power of alpha off would change the bulk test.
    alpha = Q(17, 19)
    for p in (1, 2):
        d = 32-2*p
        assert alpha**d * alpha**(2*p) == alpha**32
        assert alpha**d * alpha**p != alpha**32
    print("SM302 exact seam, binary projection and normalization tests passed")


if __name__ == "__main__":
    main()
