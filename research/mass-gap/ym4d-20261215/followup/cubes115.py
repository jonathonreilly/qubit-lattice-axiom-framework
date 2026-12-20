"""Two independent copies and the pressure derivative in DC115 (18)."""
from fractions import Fraction as Q
from itertools import product

# Periodic row law on four binary sites. The weights are not a product.
words = list(product((0, 1), repeat=4))
weights = [Q(1 + sum(x[i]*x[i-1] for i in range(4))) for x in words]
law = list(zip(words, [w/sum(weights) for w in weights]))
feature = ((1, 0), (0, 2))  # diagonal coordinates of rank-one matrices
m = [sum(p*feature[x[0]][a] for x, p in law) for a in range(2)]


def centered(x, i, a):
    return feature[x[i]][a]-m[a]


def overlap(x, y, i):
    return sum(centered(x, i, a)*centered(y, i, a) for a in range(2))


def score(x, i, n):
    return sum(feature[x[i]][a]*m[a]**(n-1) for a in range(2))/sum(v**n for v in m)


def check():
    total = linked = wrong = 0
    for i in range(4):
        gamma = {(a, b): sum(p*centered(x, 0, a)*centered(x, i, b) for x, p in law)
                 for a, b in product(range(2), repeat=2)}
        total += sum(v*v for v in gamma.values())
        linked += sum(p*q*overlap(x, y, 0)*overlap(x, y, i)
                      for x, p in law for y, q in law)
        wrong += sum(p*overlap(x, x, 0)*overlap(x, x, i) for x, p in law)
        for n in (4, 8):
            slope = sum((m[a]*m[b])**(n-1)*v for (a, b), v in gamma.items())
            trace = sum((m[a]*m[b])**n for a, b in gamma)
            covariance = sum(p*(score(x, 0, n)-1)*(score(x, i, n)-1) for x, p in law)
            assert slope/trace == covariance
    assert 0 < total == linked != wrong
    print("DC115 derivative and replica identity pass", total, "copy reuse gives", wrong)


if __name__ == "__main__":
    check()
