"""LT183i. Direct enumeration on positive transfers, with and without degeneracy."""

from decimal import Decimal as D, getcontext
from functools import cache
from itertools import product

getcontext().prec = 110
states = range(3)
basis = ((1, -1, 0), (1, 1, -2))
slow = D("0.8")


def check(fast, n, k, h):
    # Uniform stationary probability. Powers below are transition probabilities.
    start = [[D(1)/3 + slow*basis[0][i]*basis[0][j]/2 + fast*basis[1][i]*basis[1][j]/6
              for j in states] for i in states]
    assert min(map(min, start)) > 0

    @cache
    def path(t):
        if t == 1:
            return start
        a, b = path(t//2), path(t-t//2)
        return [[sum(a[i][k]*b[k][j] for k in states) for j in states] for i in states]

    near = path(h)
    a, b = n//2-k, n//2+k
    weights = [(r**a - r**b)**2 for r in (slow, fast)]
    target = D(0)
    for vec, r, w in zip(basis, (slow, fast), weights):
        residual = D(0)
        for u, v in product(states, repeat=2):
            mass = [near[x][u]*near[x][v] for x in states]
            mean = sum(t*y for t, y in zip(mass, vec)) / sum(mass)
            residual += sum(t*(y-mean)**2 for t, y in zip(mass, vec))
        residual /= sum(x*x for x in vec)
        assert 0 < residual <= (1-r**(2*h))/(1+r**(2*h)) + D("1e-95")
        target += w*residual
    target /= sum(weights)

    def kl(p, q):
        return sum(x*(x/y).ln() for x, y in zip(p, q))

    errors = []
    for i in (a, b):
        z_ref = sum(path(2*i)[x][x] for x in states)
        z_change = sum(path(n)[x][x] for x in states)
        ref, alt = [], []
        for u, v, z in product(states, repeat=3):
            rows = [near[x][u]*near[x][v]*path(i-h)[u][z]*path(i-h)[v][z] for x in states]
            ref.append([t/z_ref for t in rows])
            alt.append([t*path(n-i)[x][z]/path(i)[x][z]/z_change for x, t in enumerate(rows)])
        whole = sum(kl(p, q) for p, q in zip(alt, ref))
        outer = kl(list(map(sum, alt)), list(map(sum, ref)))
        errors.extend([abs(2*whole/sum(weights)-1), abs(1-outer/whole-target)])
    return max(errors)


for other in (D("0.5"), slow):
    for length in (40, 160, 480):
        worst = max(check(other, length, k, h) for k in (1, length//4) for h in (1, 4))
        print("second rate, period, maximum error", other, length, f"{worst:.4e}")
    assert worst < D("1e-10")
