"""EX254. Finite checks of the probability steps, not of the Wilson inputs."""
from fractions import Fraction as F
from itertools import product
from math import exp, log, sqrt


def rare_mark():
    # Complete refresh on two states. Mark both endpoints rare. Ordinary
    # probability, operator norm and relative error give three distinct answers.
    p = 1.e-5
    mu = (p, 1-p)
    pair = [(mu[i]*mu[j], i, j) for i, j in product(range(2), repeat=2)]
    ordinary = sum(w for w, i, j in pair if i == j == 0)
    f = (1/sqrt(p), 0)
    weighted = sum(w*f[i]*f[j] for w, i, j in pair if i == j == 0)
    mass = sum(w*f[i]*f[j] for w, i, j in pair)
    assert abs(ordinary-p**2) < 1.e-18 and abs(weighted-p) < 1.e-16
    assert weighted/mass == 1.0
    # A single exterior selection of any event in four marks pays once.
    paths = list(product(range(2), repeat=5))
    prob = [(1/2)**5*(2 if x[0] == 0 and x[-1] == 1 else 0)
            for x in paths]
    scores = [sum(a == b for a, b in zip(x, x[1:])) for x in paths]
    theta = 1.4
    norm = (1 + exp(theta))/2
    assert sum(w*exp(theta*s) for w, s in zip(prob, scores)) <= norm**4
    viable = [i for i, w in enumerate(prob) if w]
    fails_without_charge = False
    for flags in product((0, 1), repeat=len(viable)):
        picked = [i for bit, i in zip(flags, viable) if bit]
        if not picked:
            continue
        mass = sum(prob[i] for i in picked)
        value = theta*sum(prob[i]*scores[i] for i in picked)/mass
        assert value <= 4*log(norm)-log(mass)+1.e-13
        fails_without_charge |= value > 4*log(norm)
    assert fails_without_charge
    print("rare mark, unit endpoint weights and single selection charge passed")


def comparison():
    # Exhaust every binary test on the two-site product at every given exterior.
    # Site biases need not be equal or have the same sign.
    words = list(product((0, 1), repeat=2))
    worst = 0.
    for p, q in product([F(1, 32), F(1, 3), F(1, 2), F(7, 8)], repeat=2):
        true = [(p if i else 1-p)*(q if j else 1-q) for i, j in words]
        cost = sum(-log(4*x)/4 for x in true)
        assert abs(cost + log(16*p*(1-p)*q*(1-q))/2) < 2.e-14
        for event in product((0, 1), repeat=4):
            if sum(event) < 2:
                continue
            prob = sum(bit*x for bit, x in zip(event, true))
            assert prob >= exp(-2*cost)/4 - 1.e-14
            worst = max(worst, 1/(4*exp(cost)*float(prob)))
    assert worst > 1  # Incorrect exponent 1 in place of 2.
    # At a bad exterior the true law misses the majority event completely.
    # A deterministic parity pair has two fair marginals and zero mass off parity.
    parity = [F(1, 2) if x == y else 0 for x, y in words]
    assert all(sum(a for a, w in zip(parity, words) if w[j]) == F(1, 2)
               for j in range(2))
    assert sum(a for a, (x, y) in zip(parity, words) if x != y) == 0
    assert sum(x != y for x, y in words) == 2
    print("all product tests, wrong exponent and nonproduct control passed")


if __name__ == "__main__":
    rare_mark()
    comparison()
