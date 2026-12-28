"""CR240. Exact controls for rare, frozen and positive-energy readings."""
from fractions import Fraction as Q
from itertools import product


def test_sign_chain():
    # Independent sign evolution within each value of a frozen binary label.
    states = list(product(range(2), (-1, 1)))
    n, k = 4, 3
    for den in (7, 2**120):
        p = Q(1, den)
        pi = [(p if a else 1 - p)/2 for a, x in states]
        for rate in (Q(1), Q(3, 4)):
            rates = (Q(2, 3), rate)

            def joint(i, j, lag):
                a, x = states[i]
                b, y = states[j]
                return pi[i] * (a == b) * (1 + x*y*rates[a]**lag) / 2

            def kernel(i, j):
                return joint(i, j, n) - joint(i, j, n + k)

            def cost(f):
                return sum(f[i]*f[j]*kernel(i, j) for i, j in product(range(4), repeat=2))

            assert all(sum(kernel(i, j) for j in range(4)) == 0 for i in range(4))
            assert kernel(0, 1) < 0
            assert cost([0, 0, 1, 1]) == 0
            assert cost([0, 1, 0, 1]) > 0
            truth = rate**n * (1 - rate**k)
            best = max(cost([0, 0, u, v]) / (p*(u+v)/2)
                       for u, v in ((1, 0), (0, 1), (1, 1)))
            assert best == truth/2
            assert cost([0, 0, 0, 1]) == p*truth/4
            # Even on a rare support the best indicator need not be a unit eigenvector.
            assert cost([0, 0, -1, 1]) == 2*p*best
            assert cost([0, 0, Q(1, 4), Q(3, 4)]) == p*truth/16
            assert (best == 0) == (rate == 1)


def test_relative_levels():
    for den in (53, 2**120):
        p = Q(1, den)
        weights = [1-5*p, 2*p, p, 2*p]
        local = [0, Q(1, 3), Q(3, 4), Q(1)]
        inv = [0, Q(1, 2), Q(1, 2), Q(1)]
        levels = sorted(set(x*x for x in local + inv))
        ratios, total = [], Q(0)
        for a, b in zip(levels, levels[1:]):
            err = sum(w for w, x, y in zip(weights, local, inv)
                      if (x*x > a) != (y*y > a))
            mass = sum(w for w, y in zip(weights, inv) if y*y > a)
            if mass:
                ratios.append(err/mass)
            total += (b-a)*err
        assert total == sum(w*abs(x*x-y*y) for w, x, y in zip(weights, local, inv))
        assert min(ratios) <= total/sum(w*y*y for w, y in zip(weights, inv))
        assert max(ratios) > min(ratios)


def test_slow_bits():
    # One-step eigenvalues i/(i+1), energies log(1+1/i) accumulating at zero.
    for i in (1, 5, 10**6):
        r = Q(i, i+1)
        n, k = 4, 3
        p = Q(1, 2**120)
        q = Q(1)
        returns = [q]
        for _ in range(n+k):
            q = q*(r+(1-r)*p)+(1-q)*(1-r)*p
            returns.append(q)
        diff = returns[n] - returns[n+k]
        assert diff == (1-p)*r**n*(1-r**k)
        assert 0 < diff <= Q(k, i+1)


if __name__ == "__main__":
    test_sign_chain()
    test_relative_levels()
    test_slow_bits()
    print("CR240: frozen label, missing conditional signal, relative levels and slow bits passed")
