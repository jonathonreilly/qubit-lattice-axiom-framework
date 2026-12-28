"""CR240b. Projected differences on a finite frozen mixture."""
from fractions import Fraction as Q
from itertools import product


def test_projected_event():
    # The candidate sees the bucket a and a sign, missing a frozen bit b.
    # Different buckets have different rates and opposite minority values of b.
    for eps in (Q(1, 3), Q(1, 2**120)):
        priors = (eps, 1 - eps/2)
        weights = (Q(2, 5), Q(3, 5))
        rates = (Q(2, 3), Q(4, 5))
        states = list(product(range(2), range(2), (-1, 1)))
        pi = [weights[a] * (priors[a] if b else 1-priors[a]) / 2
              for a, b, x in states]
        n, k = 4, 3

        def joint(i, j, lag):
            a, b, x = states[i]
            c, d, y = states[j]
            return pi[i] * ((a, b) == (c, d)) * (1+x*y*rates[a]**lag)/2

        def gram(f, g):
            return sum(f[i]*g[j]*(joint(i, j, n)-joint(i, j, n+k))
                       for i, j in product(range(len(states)), repeat=2))

        cols = [[int(a == c and x == 1) for a, b, x in states] for c in range(2)]
        assert gram(cols[0], cols[1]) == 0
        assert gram([1]*8, [1]*8) == 0

        def residual(f, basis):
            return gram(f, f)-sum(gram(f, u)**2/gram(u, u) for u in basis)

        T = [int(b == (priors[a] <= Q(1, 2))) for a, b, x in states]
        event = [t*int(x == 1) for t, (a, b, x) in zip(T, states)]
        diffs = [r**n*(1-r**k) for r in rates]
        expected = sum(w*d*p*(1-p)/4 for w, d, p in zip(weights, diffs, priors))
        assert residual(event, cols) == expected
        assert residual(T, cols) == 0
        pT = sum(w*t for w, t in zip(pi, T))
        assert expected >= pT*min(diffs)/8
        # A linear positive-energy span can contain every moving mode
        # while omitting some invariant vectors. It is not a product algebra.
        modes = [[x*int((a, b) == (c, d)) for a, b, x in states]
                 for c, d in product(range(2), repeat=2)]
        assert residual(event, modes) == 0
        assert residual(T, modes) == 0
        assert 0 < pT < 1


if __name__ == "__main__":
    test_projected_event()
    print("CR240b: projected event and missed invariant controls passed")
