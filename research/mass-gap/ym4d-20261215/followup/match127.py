"""Exact finite diagnostics of AM127. No lattice estimates or sampling."""
from collections import defaultdict
from fractions import Fraction as F


def marginal(law, columns):
    result = defaultdict(F)
    for key, mass in law.items():
        result[tuple(key[i] for i in columns)] += mass
    return result


def posterior_test(exponent):
    # Coordinates are phase, input, inner record, thin record, failure, exterior.
    s = F(1, 2 ** (2 * exponent))
    d = F(1, 2 ** exponent)
    rare = [s ** 2, s ** 3]
    law = {}
    for j, p in enumerate(rare):
        law[j, 1, 0, 1, 0, 1] = p / 2
        law[j, 0, 1, 1, 1, 0] = (1 - p) * s / 2
        law[j, 0, 0, 0, 0, 0] = (1 - p) * (1 - s) / 2
    assert sum(law.values()) == 1
    ba = marginal(law, [2, 3])
    bah = marginal(law, [2, 3, 4])
    a_only = marginal(law, [3])
    ah = marginal(law, [3, 4])
    h = {k: bah[*k, 1] / p for k, p in ba.items()}
    assert ah[1, 1] / a_only[1,] > 1 - 2 * s
    xmass = marginal(law, [1])
    hx = defaultdict(F)
    loss = defaultdict(F)
    success = defaultdict(F)
    for (j, x, b, a, failure, y), mass in law.items():
        hx[x] += mass * h[b, a]
        if h[b, a] <= d:
            success[j, x, a, y] += mass
        else:
            loss[x] += mass
    for x in (0, 1):
        assert hx[x] <= s * xmass[x,]
        assert loss[x] <= d * xmass[x,]
    ax = marginal(success, [2, 1])
    am = marginal(success, [2])
    ayj = marginal(success, [2, 3, 0])
    # Every point mass agrees with the decoder, even in the rare branch.
    for (a, y, j), p in ayj.items():
        for x in (0, 1):
            assert success[j, x, a, y] == p * ax[a, x] / am[a,]
    thin = marginal(law, [0, 3])
    succ = marginal(success, [0, 2])
    for a in (0, 1):
        ratio = thin[0, a] / thin[1, a]
        assert 1 - 2 * s <= ratio <= 1 + 2 * s
    assert succ[0, 1] / succ[1, 1] == rare[0] / rare[1] == 1 / s
    print("Rare input ratio", 1 / s, "thin ratio", float(thin[0, 1] / thin[1, 1]))


def transfer_test(p, factor):
    # Reversible two-state step with stationary rare mass p.
    pi = (1 - p, p)
    kernel = [[factor * int(i == j) + (1 - factor) * pi[j]
               for j in range(2)] for i in range(2)]
    assert all(sum(row) == 1 for row in kernel)
    joint = {(i, j): pi[i] * kernel[i][j] for i in range(2) for j in range(2)}
    assert joint[0, 1] == joint[1, 0]
    assert (joint[1, 1] - p * p) / (p * (1 - p)) == factor
    for visible in (False, True):
        law = {(i, i if visible else 0, j): w for (i, j), w in joint.items()}
        ax = marginal(law, [1, 0])
        ay = marginal(law, [1, 2])
        a = marginal(law, [1])
        charge = sum(abs(w - ax[u, i] * ay[u, j] / a[u,]) / p
                     for (i, u, j), w in law.items() if i == 1)
        assert charge == (0 if visible else 2 * factor * (1 - p))


if __name__ == "__main__":
    for n in (3, 8, 24):
        posterior_test(n)
        for rate_factor in (F(1, 2), 1 - F(1, n), F(1)):
            transfer_test(F(1, 2 ** n), rate_factor)
    print("Posterior, mixture, visible and hidden transfer checks passed")
