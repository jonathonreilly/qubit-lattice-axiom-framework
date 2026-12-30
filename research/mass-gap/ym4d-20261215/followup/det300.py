"""Finite, non-Wilson controls for DT300. Standard library only."""

from fractions import Fraction as Q
from itertools import combinations, permutations, product
from math import comb, exp, factorial, fsum, isclose, log1p, pi, prod, sqrt


def det(matrix):
    """Leibniz expansion, including the empty minor."""
    size = len(matrix)
    return sum((-1)**sum(order[i] > order[j]
                         for i, j in combinations(range(size), 2))
               * prod(matrix[i][order[i]] for i in range(size))
               for order in permutations(range(size)))


def columns():
    """Enumerate a nonorthogonal, nonuniform, reversible three-state model."""
    B = 4
    omega = [Q(1, 3), Q(2, 3), Q(2, 3)]
    gamma = Q(2, 3)
    labels = range(len(omega))
    transfer = [[gamma * (i == j) + (1-gamma) * omega[i] * omega[j]
                 for j in labels] for i in labels]
    rows = [[Q(i == j) for j in labels] for i in labels]
    for _ in range(B):
        rows = [[sum(rows[i][k] * transfer[k][j] for k in labels)
                 for j in labels] for i in labels]
    diag = [rows[i][i] for i in labels]
    z = sum(diag)
    law = [x/z for x in diag]
    levels = [Q(1)/z, gamma**B/z, gamma**B/z]
    assert sum(levels) == sum(law) == 1
    assert law != [x*x for x in omega]
    pair = [[rows[i][j]**2/(diag[i]*diag[j]) for j in labels] for i in labels]
    purity = sum(x*x for x in levels)
    assert sum(law[i]*law[j]*pair[i][j] for i, j in product(labels, repeat=2)) == purity

    coefficients = []
    for size in range(5):
        average, unscaled = Q(0), Q(0)
        for seq in product(labels, repeat=size):
            probability = prod(law[i] for i in seq)
            minor = det([[rows[i][j] for j in seq] for i in seq])
            gram = minor / Q(prod(diag[i] for i in seq))
            assert 0 <= gram <= 1
            if len(set(seq)) < size:
                assert gram == 0
            average += probability * gram
            unscaled += probability * minor
        expected = factorial(size)*sum(prod(sub) for sub in combinations(levels, size))
        assert average == expected
        if size == 2:
            assert average == 1-purity and unscaled != expected
        coefficients.append(average)
    for t in (0.25, 2.0, 5.0):
        rate = t/sqrt(purity)
        observed = exp(-rate)*fsum(rate**i/factorial(i)*v
                                   for i, v in enumerate(coefficients))
        predicted = profile([(1, x) for x in levels], t)[1]
        assert isclose(observed, predicted, abs_tol=1e-13)
    return law, pair, purity


def deletion(law, pair, purity):
    """Check the deletion and moment steps on every six-column list."""
    n = 6
    values = []
    for seq in product(range(len(law)), repeat=n):
        weight = prod(law[i] for i in seq)
        scores = {(i, j): pair[seq[i]][seq[j]] for i, j in combinations(range(n), 2)}
        total = sum(scores.values())
        f = sqrt(1+total)
        changes = []
        for i in range(n):
            old = sum(v for key, v in scores.items() if i not in key)
            assert (total-old)**2 <= 3*(1+old)
            changes.append(f-sqrt(1+old))
        assert min(changes) >= 0 and max(changes) <= sqrt(3)/2
        assert sum(changes) <= 2*f
        values.append((weight, f, total))
    assert sum(w*s for w, _, s in values) == comb(n, 2)*purity
    mean = fsum(w*f for w, f, _ in values)
    for z in (-1, -0.125, 0.125, 0.375):
        mgf = fsum(w*exp(z*f) for w, f, _ in values)
        assert mgf <= exp(mean*z/(1-2*z))


def profile(groups, t):
    """Groups are pairs of multiplicity and unnormalized level."""
    square = fsum(n*x*x for n, x in groups)
    scale = t/sqrt(square)
    return square / max(x for n, x in groups if n)**2, exp(
        fsum(n*(log1p(scale*x)-scale*x) for n, x in groups))


def threshold(a, t):
    x, y = t/sqrt(a), t*sqrt(1-1/a)
    return (1+x)*(1+y)*exp(-x-y)


def boundaries():
    t = 2
    cut = threshold(10/9, t)
    assert profile([(1, 1), (1, 0.04)], t)[1] > cut
    assert profile([(1, 1), (1, 0.9999)], t)[1] < cut
    assert isclose(profile([(2, 1)], t)[1], threshold(2, t))
    assert isclose(profile([(1, 1), (1, 1/3)], t)[1], cut)
    for x, y, z in product(range(10), repeat=3):
        heat, val = profile([(1, 10), (1, x), (1, y), (1, z)], t)
        assert val <= threshold(min(heat, 2.0), t) + 1e-13
    # Two quanta among the first five shells on side twice the target period.
    factors = [exp(-pi*sqrt(i)) for i, n in enumerate((0, 6, 12, 8, 6, 24))
               for _ in range(n)]
    pairs = [v*factors[j] for i, v in enumerate(factors)
             for j in range(i, len(factors))]
    heat, val = profile([(1, 1)] + [(1, sqrt(p)) for p in pairs], t)
    assert heat > 10/9 and val < cut
    print("t=2, rank one, compact threshold, static bit, two-quanta control",
          threshold(1, t), cut, threshold(2, t), val)


def hard_family():
    """Use the two-dimensional compression and both orthogonal complements."""
    for k in (32, 128, 512):
        d, c = k**3, k**-4
        target = 2/k**2+(1-2/k)**2/(d-2)
        a = (1+sqrt((d-1)*(d*target-1)))/d
        assert 1/k < a < 2/k
        trials = []
        for h, x in ((1, a), (2, 1/k)):
            n = d-h
            y = (1-h*x)/n
            first, second = (1+(h-1)*c)*x, (1+(n-1)*c)*y
            rad = sqrt((first-second)**2+4*c*c*h*n*x*y)
            groups = [(1, (first+second+rad)/2), (1, (first+second-rad)/2),
                      (h-1, (1-c)*x), (n-1, (1-c)*y)]
            assert isclose(fsum(i*v for i, v in groups), 1)
            purity = fsum(i*v*v for i, v in groups)
            assert isclose(purity, c*c+(1-c*c)*target, rel_tol=1e-12)
            heat, val = profile(groups, 2)
            trials.append((purity, heat, val, y))
        (p0, z0, v0, y0), (p1, z1, v1, y1) = trials
        assert isclose(p0, p1, rel_tol=1e-12)
        assert z0 < 10/9 < z1 and v0 > threshold(10/9, 2) > v1
        tv = (abs(a-1/k)+abs(y0-1/k)+(d-2)*abs(y0-y1))/2
        assert tv < 2/k
        print("K, equal purity, two heat values, normalized observables, TV",
              k, p0, z0, z1, v0, v1, tv)


def pilot_alternatives():
    """Exact purity separation and the single-label chi-square bound."""
    for k in (16, 64, 511):
        d, mix = k**3, Q(1, k**4)
        for error in (Q(1, 16), Q(1, 256), Q(1, 2**18)):
            x, y = Q(1, k), (1+8*error)/k
            masses = [(a, (1-a)/(d-1)) for a in (x, y)]
            values = []
            for head, tail in masses:
                norm = head**2 + (d-1)*tail**2
                values.append(norm + (1-norm)*mix**2)
            assert (1+error)*values[0] < (1-error)*values[1]
            ratio = (x-y)**2/y+(d-1)*(masses[0][1]-masses[1][1])**2/masses[1][1]
            assert ratio <= 80*error**2/k


if __name__ == "__main__":
    deletion(*columns())
    boundaries()
    hard_family()
    pilot_alternatives()
