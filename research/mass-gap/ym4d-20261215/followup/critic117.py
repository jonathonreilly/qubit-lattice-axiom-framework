"""CR117 (4) finite check. Binary auxiliary displays, exact integer weights."""
from fractions import Fraction as Fr
from itertools import product

D = 4
signs = list(product((-1, 1), repeat=D))


def weight(X, A, k):
    # P(A|X) is proportional to a product of 1+k_i X_i A_i.
    out = 1
    for x, a, t in zip(X, A, k):
        out *= t.denominator + x * a * t.numerator
    return out


def contrast(c, leaf, permuted):
    # Enumerate the conditional population before differencing the scores.
    # Target correlations to the short midpoint are both one half.
    half = [Fr(1, 2)] * D
    kernels = {x: [(a, weight(x, a, half)) for a in signs] for x in signs}
    contrast_sum = Fr(0)
    pop = 0
    for y in signs:
        score = {a: sum(i * j for i, j in zip(a[1:], y[1:])) for a in signs}
        n = s = u = v = 0
        for x in signs:
            q = (x[0],) + tuple(x[0]*i for i in x[1:]) if permuted else x
            z = weight(q, y, [c]+[leaf]*(D-1))
            for a, wa in kernels[x]:
                for b, wb in kernels[x]:
                    p = z * wa * wb
                    n += p
                    s += p * score[a]
                    u += p * score[b]
                    v += p * score[a] * score[b]
        contrast_sum += v - Fr(s*u, n)
        pop += n
    return contrast_sum / (D*pop)


h = Fr(1, 2)
visible = contrast(Fr(1), h, True)
hidden = contrast(Fr(0), h, True)
partial = contrast(Fr(1, 3), h, True)
plain = contrast(Fr(1, 3), h, False)
exact = contrast(Fr(1), Fr(1), True)
for c, result in [(Fr(1), visible), (Fr(0), hidden), (Fr(1, 3), partial)]:
    assert result == (3*(1-h*h) + (1-c*c)*9*h*h)/16
assert hidden > partial > visible == plain == Fr(9, 64)
assert exact == 0
print("hidden, partial, visible, identity, all exact:", hidden, partial, visible, plain, exact)
