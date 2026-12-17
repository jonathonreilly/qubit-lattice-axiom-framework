"""TN50 finite checks using exact fractions. Decimal displays are rounded."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import prod


# Weighted two-state reversible kernel against stationary probability.
pi = (F(2, 7), F(5, 7))
r = F(3, 5)
pairs = tuple(product(range(2), repeat=2))


def arc(x, y):
    return 1 - r + (r / pi[y] if x == y else 0)


def raw(path):
    return prod(arc(x, path[(i + 1) % len(path)][1]) / arc(x, y)
                for i, (x, y) in enumerate(path))


mass = {(x, y): pi[x] * pi[y] * arc(x, y)**2 for x, y in pairs}
B = sum(mass.values())
assert B == 1 + r**2
J = {z: v / B for z, v in mass.items()}
assert all(raw((z, z)) == 1 for z in pairs)


def reference_moment(k, fixed):
    """Enumerate the actual paths, then condition by grouping equal shared indices."""
    weights, weighted = defaultdict(F), defaultdict(F)
    for path in product(pairs, repeat=k):
        key = tuple(path[i] for i in fixed)
        w = prod(J[z] for z in path)
        weights[key] += w
        weighted[key] += w * raw(path)
    assert sum(weights.values()) == 1
    assert sum(weighted.values()) == (1 + r**(2*k)) / B**k
    return sum(weighted[t]**2 / w for t, w in weights.items())


def contracted(k, fixed):
    if not fixed:
        return ((1 + r**(2*k)) / B**k)**2
    runs = [((fixed[(i + 1) % len(fixed)] - x - 1) % k)
            for i, x in enumerate(fixed)]
    assert sum(runs) + len(fixed) == k
    return prod((1 + r**(4*d+2)) / B**(2*d+1) for d in runs)


def second_moment(k, roots, width):
    layers = [i for i in range(k) if i not in roots]
    result = F(0)
    for mask in product([0, 1], repeat=len(layers)):
        same = [i for i, identical in zip(layers, mask) if identical]
        retained = sorted(list(roots) + same)
        m = reference_moment(k, retained)
        assert m == contracted(k, retained)
        t, h = len(same), len(layers)
        result += m * F((width-1)**(h-t), width**h)
    target = reference_moment(k, sorted(roots))
    h = len(layers)
    assert reference_moment(k, list(range(k))) == 1
    variance = result - target
    bound = B**(-2*h) * ((1 + (B**2-1)/width)**h - (1 - F(1,width))**h)
    assert 0 <= variance <= bound
    # Plant the error of treating all paths as independent after conditioning.
    independent = (1-target) / width**h
    if h > 1:
        assert independent < variance
    return float(variance), float(independent)


assert reference_moment(2, []) < 1
print("weighted cycle means and second moments, shared-index expansion")
for count, roots in [(4, (0, 1)), (4, (0, 2)), (4, (0, 3)), (3, ())]:
    variance, wrong = second_moment(count, roots, 3)
    print(f"k={count} roots={roots} MSE={variance:.9g} independent-path error={wrong:.9g}")


def score_controls(s):
    """Bound the clipped score on all cells using endpoint kernel extrema."""
    L = s*s
    n, M, R = (L-1)**2, L**2, L
    z = F(1, s)
    b = 1 + (n-1)*z*z
    assert b == L-1
    count = (M+1)*(M+2)
    assert count * ((1-z) / (1+n*z))**2 > 1
    assert 2*b / (b-2)**2 < 1-2/b  # old full split cannot pass
    # Finite exact near-freezing control h, not a floating exponential.
    h = 1-F(1, 2**80)
    eta = F(1, 2**200)
    heat = b + h*h
    assert heat <= R and heat > 7
    # Bernoulli lower bound valid for every odd exponent through 2M+1.
    hmin = 1-(2*M+1)*(1-h)
    assert hmin-z >= F(1,2)
    assert count / (4 * (1+n*z)**2) > 1
    assert count * hmin**2 > 1
    mixed = 2*eta*(1-eta)*(1-h)**2 / heat
    rare = (eta+(1-eta)*h)**2 / heat
    common = ((1-eta + eta*h)**2 + (n-1)*z*z) / heat
    assert mixed + rare + common == 1
    # Cross-cell bound, using a_q <= heat^(q+1), original entries >= 1/2.
    cross_upper = count*heat*4*((2*M+1)*(1-h))**2
    assert cross_upper < F(1,10**8)
    qlo = 2*rare*common*(1-cross_upper)
    qhi = 2*rare*common+2*mixed
    p = (1+h**4+(n-1)*z**4) / heat**2
    c3 = (1+h**6+(n-1)*z**6) / heat**3
    assert 2*(p-c3) < qlo <= qhi < 1
    alo, ahi = (1-qhi)**R, (1-qlo)**R
    assert 0 < alo <= ahi < F(1, 2)
    print(f"L={L} reset B={int(b)} A=1, rare cell "
          f"Q in [{float(qlo):.10f},{float(qhi):.10f}] "
          f"A in [{float(alo):.10f},{float(ahi):.10f}]")
    return alo, ahi


small = score_controls(4)
large = score_controls(8)
assert large[1] < small[0]
print("Reused-root and independent-path errors detected. No Wilson sampling.")
