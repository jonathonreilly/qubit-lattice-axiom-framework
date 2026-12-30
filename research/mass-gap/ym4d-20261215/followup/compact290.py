"""Finite exact self-checks for CB290. No Wilson heat data are estimated."""

from fractions import Fraction as Q
from itertools import product
from math import prod


def bridge():
    """A normalized real Gaussian pair, covariance q, physical beta chosen accordingly."""
    count = 0
    for q in (Q(1, 9), Q(1, 2), Q(5, 6), Q(29, 30)):
        beta = q / (1 - q*q)
        for t in (Q(1, 7), Q(1, 4), Q(4, 9)):
            a = 1 - t
            var = a*a + t*t + 2*a*t*q + a*t/beta
            cov = 2*a*t + (a*a + t*t)*q + t*t/beta
            slope = (a + t*q)/var
            h = slope*slope*var
            assert slope*slope*cov == q
            # Omitting the bridge noise covariance destroys the cross Gram.
            assert slope*slope*(cov - t*t/beta) < q
            assert slope*slope*(var + cov)/2 == (h + q)/2
            dv = (1-2*t)*(2*q-2+1/beta)
            dh = 2*(q-1)*slope - slope*slope*dv
            assert -beta*dh == slope*slope
            # Quadratic forms of the pullback on general two-direction gradients.
            for v, w in product(range(-3, 4), repeat=2):
                row = ((a*v + t*w)**2 + (t*v + a*w)**2)/4
                noise = (a*t*(v*v + w*w) + 2*t*t*v*w)/4
                assert (v*v+w*w)*Q(1, 4) - row == a*t*(v-w)**2/2
                assert t*(v*v+w*w)/4 - noise == t*t*(v-w)**2/4
                count += 1
    return count


def rational_tangent():
    """Test the scalar step for a conservative rational lower on pi/4."""
    alpha = Q(31, 40)
    # pi/4 = atan(1/2)+atan(1/3) by angle addition.
    assert sum(x - x**3/3 for x in (Q(1, 2), Q(1, 3))) > alpha
    count = 0
    for b in (Q(1, 4), Q(2, 3), Q(3, 4)):
        k = alpha / (2*(alpha-b))
        j = k/(b*b)
        split = 2*(1-alpha)/alpha
        for u in (Q(0), Q(1, 1000), Q(1, 9), split, Q(1), Q(100)):
            a = b + (1-b)/(1+k*u)
            da = -(1-b)*k/(1+k*u)**2
            dp = a + u*da
            ddp = 2*da/(1+k*u)
            assert a <= max(alpha, 1-u*a/2)
            assert dp/a == 1-(1-b)*k*u/((1+k*u)*(1+b*k*u))
            assert (ddp*a-dp*da)/(a*a) <= j*dp*dp/a
            # Exponential jump transform, including the deterministic drift.
            assert b*j*u + j*(1-b)/k*(1-1/(1+k*u)) == j*u*a
            count += 1
        assert b+(1-b)/(1+k*split)==alpha
        # Cutting the denominator coefficient at the tie is inadmissible.
        bad = b+(1-b)/(1+k*split/2)
        assert bad > max(alpha, 1-split*bad/2)
    return count


def ordered_costs():
    """Householder basis against three ordered energy levels."""
    levels = [Q(0), Q(3), Q(24)]
    vecs = [[Q(i == j)-Q(2, 3) for j in range(3)] for i in range(3)]

    def dot(v, w):
        return sum(x*y for x, y in zip(v, w))

    assert all(dot(v, w) == (i == j) for i, v in enumerate(vecs)
               for j, w in enumerate(vecs))
    costs = [dot(levels, [x*x for x in v]) for v in vecs]
    assert all(sum(costs[:k]) >= sum(levels[:k]) for k in range(1, 4))
    weights = [Q(2), Q(3, 2), Q(1)]
    assert dot(weights, costs) > dot(weights, levels)
    assert dot(weights[::-1], costs) < dot(weights[::-1], levels)
    return len(vecs)


def matmul(left, right):
    return [[sum(x*y for x, y in zip(row, col)) for col in zip(*right)]
            for row in left]


def trace(matrix):
    return sum(row[i] for i, row in enumerate(matrix))


def cyclic_sum(kernel, weights):
    """Explicit sum over complete ordered cycles, independent of matrix products."""
    return sum(prod(kernel[x[i-1]][z]*weights[i][z] for i, z in enumerate(x))
               for x in product(range(len(kernel)), repeat=len(weights)))


def rare_words():
    """Two-state cell analogue, two cells and four rows. No SU(2) identification."""
    p = Q(1, 8)
    c = [[1-p, p], [p, 1-p]]
    v = [[Q(2), Q(1, 2)], [Q(1, 2), Q(2)]]
    cv = [[sum(entry*w for entry, w in zip(row, sign)) for row in c]
          for sign in v]
    cells = list(product(range(2), repeat=2))
    kernel = [[prod(c[i][l] for i, l in zip(x, y)) for y in cells] for x in cells]
    delta = Q(1, 9)
    mix = [prod(v[0][i] for i in x) + delta*prod(v[1][i] for i in x) for x in cells]
    cmix = [sum(entry*w for entry, w in zip(row, mix)) for row in kernel]
    exact = [a/b for a, b in zip(mix, cmix)]
    pure = [[a/b for a, b in zip(sign, cs)] for sign, cs in zip(v, cv)]
    expanded = [sum(prod(d[i] for i in x) for d in pure) for x in cells]
    assert all(a < b for a, b in zip(exact, expanded))
    actual = cyclic_sum(kernel, [exact]*4)
    total = cyclic_sum(kernel, [expanded]*4)
    words = {}
    for signs in product(range(2), repeat=4):
        mat = [[Q(1), Q(0)], [Q(0), Q(1)]]
        for s in signs:
            mat = matmul(mat, [[w*pure[s][i] for w in row] for i, row in enumerate(c)])
        words[signs] = trace(mat)**2
    assert 1 < actual < total == sum(words.values())
    assert words[0, 0, 0, 0] == words[1, 1, 1, 1]
    assert max(w for s, w in words.items() if len(set(s))>1) < words[0, 0, 0, 0]
    # Treating words only by sign counts misses the unlike transitions.
    assert words[0, 1, 0, 1] != words[0, 0, 1, 1]
    return len(words)


def oscillator():
    # q^M=1/16, period factor and limiting single-quantum comparisons.
    q_m = Q(1, 16)
    rate = 4*(1-q_m)/(1+q_m)
    assert 2**rate.numerator > 10**rate.denominator
    # pi < 22/7 using the positive integral x^4(1-x)^4/(1+x^2), 0 to 1.
    assert 2**22 < 10**7
    # The enlarged ordinary budget, using pi/4 < 11/14 < 4/5.
    assert Q(11, 14) < Q(4, 5) and 9**4 < 6**5
    return rate


if __name__ == "__main__":
    print("bridge gradient cases", bridge())
    print("tangent cases", rational_tangent())
    print("ordered basis directions", ordered_costs())
    print("two-cell sign words", rare_words())
    print("limiting oscillator rate in log 2 units", oscillator())
