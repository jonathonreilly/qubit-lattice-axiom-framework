"""Exact finite checks for HG266. Python 3 standard library."""
from fractions import Fraction as Q
from itertools import product


def selection():
    # Rational version of the overlap calculation including a pole that
    # moves with the test scale. The axial expression divided by (4-t)
    # is positive and monotone even through the crossover.
    for pole in (0, 1, 8, 35, 77):
        mass2 = Q(1, 4**pole)

        def axial(t):
            return t / ((4-t)*(mass2+t))

        width = 8
        window = 2**width
        intervals = [(Q(1, window*4**j), Q(window, 4**j))
                     for j in range(width, 90)]
        total = sum(axial(hi)-axial(lo) for lo, hi in intervals)
        assert 0 < total <= width*axial(Q(1))
        if pole >= width:
            lo, hi = intervals[pole-width]
            assert axial(hi)-axial(lo) > Q(1, 5)
            assert mass2 / (mass2+mass2) == Q(1, 2)


def duality():
    # Stationary iid laws with different parameters. Integrate exactly
    # against both laws before and after a common scale choice.
    parameters = (Q(1, 3), Q(3, 5))

    def density(word, p):
        n = sum(word)
        return p**n * (1-p)**(len(word)-n)

    def pairing(L):
        total = 0
        for word in product((0, 1), repeat=L):
            a, b = (density(word, p) for p in parameters)
            d = 2*(a-b)/(a+b)
            mark = Q(sum(word), L) - sum(parameters)/2
            total += (a+b)/2 * d * L**2 * mark
        return total

    pairs = [pairing(L) for L in (2, 4, 8)]
    assert sum(z/L**2 for z, L in zip(pairs, (2, 4, 8)))/3 == pairing(1)
    assert sum(pairs)/3 != pairing(1)


def composition():
    # Adjacent block averages. Using the old stride twice gives a
    # triangular kernel instead of the next contiguous average.
    for b, l in product((2, 4, 8), repeat=2):
        points = [i+b*j for j in range(l) for i in range(b)]
        assert sorted(points) == list(range(l*b))
        assert sorted(i+j for j in range(l) for i in range(b)) != sorted(points)

    # Exponent p=3 and delta=1/N. Check the weighted comparison
    # induced by a hypothetical norm 1/2 on an envelope J^(-2-delta).
    N = 5
    for k in (10, 20, 64):
        base = Q(1, 2**(2*k+k//N))
        prior = sum(Q(1, 2**(2*j+2*(k-j)+(k-j)//N))
                    for j in range(1, N+1))/(8*N)
        assert prior <= base/4
        wrong = sum(Q(1, 2**(2*(k-j)+(k-j)//N))
                    for j in range(1, N+1))/(8*N)
        assert wrong > base


def replication():
    # Identical marginals, different shared-label evidence.
    for J in (4, 8, 16):
        for rare in (False, True):
            prob = Q(1, J*J) if rare else Q(1)
            jump = Q(2) if rare else Q(2, J)
            law = [(-jump, prob/2), (jump, prob/2), (Q(0), 1-prob)]
            second = sum(d*d*w for d, w in law)
            third = sum(abs(d)**3*w for d, w in law)
            assert J**2*second == 4
            assert J**2*third == (8 if rare else Q(8, J))
            k = 3
            norm = cross = 0
            for word in product(law, repeat=k):
                a = b = weight = 1
                for d, w in word:
                    a *= 1+d/2
                    b *= 1-d/2
                    weight *= w
                norm += a*a*weight
                cross += a*b*weight
            assert norm == (1+second/4)**k
            assert cross == (1-second/4)**k
            assert norm != 1+second/4


if __name__ == "__main__":
    selection()
    duality()
    composition()
    replication()
    print("HG266 scale, duality, composition and perturbation checks passed")
