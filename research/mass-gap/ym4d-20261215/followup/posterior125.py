"""Finite probability controls for PO125, using the Python standard library."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
from math import log


def entropy(values):
    return -sum(float(p)*log(float(p)) for p in values if p)


def check_copy():
    # A is constant, X a rare bit, Y erased unless the readout fires.
    rare, rate = Q(1, 2**36), Q(1, 100)
    prior = (1-rare, rare)
    prob = {(x, x if fire else None): prior[x]*(rate if fire else 1-rate)
            for x, fire in product(range(2), repeat=2)}
    py = {y: sum(p for (x, z), p in prob.items() if z == y)
          for y in (None, 0, 1)}
    eta = 1-(1-rate)**2
    f = (Q(0), 1/rare)
    residual, coupled, mismatch = (defaultdict(Q) for _ in range(3))
    for (x, y), (u, v) in product(prob, repeat=2):
        p = prob[x, y]*prob[u, v]
        cross = y is not None or v is not None
        if cross:
            residual[y] += p*(f[x]-f[u])
        else:
            assert prob[u, y]*prob[x, v] == p
        yprime = v if cross else y
        tilted = p/(2*prior[x])
        coupled[x, yprime] += tilted
        if yprime != y:
            mismatch[x] += tilted
    post = {y: sum(p*f[x] for (x, z), p in prob.items() if z == y)/py[y]
            for y in py}
    for y in py:
        assert residual[y] == py[y]*(post[y]-1)
        for x in range(2):
            assert coupled[x, y] == py[y]/2
            assert mismatch[x] <= eta/2
    for k in [1, 2, 4]:
        lhs = sum(py[y]*abs(post[y]-1)**k for y in py)
        assert lhs <= 2**k*eta*sum(prior[x]*f[x]**k for x in range(2))
    # The input tilt is essential for interpreting a rare static signal.
    h = entropy([eta, 1-eta])
    assert float(rate)*log(2) <= h + float(eta)*log(2)
    assert entropy(prior) < 1e-7 and entropy([Q(1, 2)]*2) > 0.69
    print("crossing bound, mismatch by input", eta, [2*mismatch[x] for x in range(2)])


def check_many():
    # Visible label A can be recorded exactly or binned with its neighbor.
    # Conditioned on A two input bits have product priors, followed by
    # independent erasures. Tilt each input and the label, then normalize.
    rate, eps = Q(1, 100), Q(1, 256)
    table = {}
    for a, x, u, f, g in product(range(2), repeat=5):
        p = Q(1, 2)+(2*a-1)*eps
        w = (1+a)*(1+7*x)*(1+13*u)
        table[a, x, u, f, g] = (w*(p if x else 1-p)*(p if u else 1-p)
                               *(rate if f else 1-rate)*(rate if g else 1-rate))
    total = sum(table.values())
    def H(*columns):
        part = defaultdict(Q)
        for (a, x, u, f, g), weight in table.items():
            row = (a, x, u, x if f else None, u if g else None)
            part[tuple(row[i] for i in columns)] += weight/total
        return entropy(part.values())
    info = H(1, 2)+H(0, 3, 4)-H(0, 1, 2, 3, 4)
    fine = H(0, 1, 2)+H(0, 3, 4)-H(0)-H(0, 1, 2, 3, 4)
    assert 0 < fine < info and info-fine <= float(16*eps)**2
    assert abs(fine-float(rate)*(H(0, 1, 2)-H(0))) < 1e-12
    # Joint relative entropy to a product drawing each input from its
    # coarse conditional marginal. Both coarse cells are singletons.
    full, out, left, right = [defaultdict(Q) for _ in range(4)]
    for (a, x, u, f, g), weight in table.items():
        w = (a, x if f else None, u if g else None)
        full[x, u, w] += weight/total
        out[w] += weight/total
        left[x] += weight/total
        right[u] += weight/total
    div = sum(float(p)*log(float(p/(out[w]*left[x]*right[u])))
              for (x, u, w), p in full.items())
    first = H(1)+H(0, 3, 4)-H(1, 0, 3, 4)
    second = H(2)+H(0, 3, 4, 1)-H(0, 3, 4, 1, 2)
    assert abs(div-first-second) < 1e-12
    assert div > info and abs(div-info-(H(1)+H(2)-H(1, 2))) < 1e-12
    print("two tilted inputs, exact and merged label costs", round(fine, 9), round(info, 9))


if __name__ == "__main__":
    check_copy()
    check_many()
