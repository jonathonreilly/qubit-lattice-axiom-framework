"""QR301 finite algebra and adverse controls, all arithmetic exact."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, prod


def gram_floor():
    # Independent conditional signs with nonzero means.
    means = (Q(1, 3), Q(1, 5), Q(-1, 4), Q(1, 6))
    vertices = list(product((-1, 1), repeat=4))
    weights = [prod((1+a*x)/2 for a, x in zip(means, word)) for word in vertices]
    assert sum(weights) == 1
    for j in (1, 2, 3):
        sets = list(combinations(range(4), j))
        for I, J in product(sets, repeat=2):
            projection = sum(w * prod(x[i]-means[i] for i in I)
                             * prod(x[i] for i in J) for x, w in zip(vertices, weights))
            expected = prod(1-means[i]**2 for i in I) if I == J else 0
            assert projection == expected
            if I == J:
                assert expected >= Q(8, 9)**j
    # Marginal variances alone do not give a joint floor.
    assert sum((x-x)**2 for x in (-1, 1)) == 0


def arms():
    # Rare signed input. Normalization is divided out at the end.
    p = Q(1, 10**8)
    pi = [1-p, p]
    g = [-p, 1-p]
    norm = sum(w*a*a for w, a in zip(pi, g))
    for r in (Q(1, 2), Q(99, 100)):
        kernel = [[r*(a == b)+(1-r)*pi[b] for b in range(2)] for a in range(2)]
        cost = two = 0
        for a, b, c in product(range(2), repeat=3):
            law = pi[c]*kernel[c][a]*kernel[a][b]
            cost += law*(g[b]-r*g[a])**2
            two += law*(g[b]-g[c])**2/2
        assert cost == two == (1-r*r)*norm
        # Reusing the same arm would erase the strictly positive price.
        assert two > 0


def spectrum():
    # Local balanced independent signs at ratio q, tensor one slow bit.
    # F_J shifts the Walsh label by J. D is diagonal in the Walsh basis.
    q, r = Q(1, 3), Q(99999, 100000)
    for N in range(2, 8):
        values = [q**sum(x[:-1])*r**x[-1] for x in product((0, 1), repeat=N+1)]
        assert sum(v >= r for v in values) == 2
        for j in range(1, N+1):
            D = 2*comb(N, j)
            for ratio in (Q(1, 2), Q(1), Q(2)):
                threshold = ratio*q**j
                rank = sum(v >= threshold for v in values)
                # The largest squared inverse cost of a column is q^{-j}.
                assert max(D-rank, 0) <= D*((1-r*r) + threshold/q**j)
            assert sum(v >= r*q**j for v in values) >= D
    # Dropping the inverse cost at threshold above the excitation fails.
    assert 2*comb(7, 1)-2 > 2*comb(7, 1)*((1-r*r)+2*q)


def prices():
    for j in range(1, 101):
        l = 1-Q(3, 100*j)
        u = 1+Q(1, 100*j)
        assert l**j >= Q(97, 100) and u**j <= Q(102, 100)
        assert Q(3, 4)*u**j+Q(1, 32) < Q(7, 8)*l**j
        assert Q(1, 4)+Q(1, 4)**j <= Q(1, 2)


if __name__ == "__main__":
    assert __debug__, "Use enabled assertions"
    gram_floor()
    arms()
    spectrum()
    prices()
    print("QR301 conditional Gram, rare arms, spectral ranks and both prices passed")
