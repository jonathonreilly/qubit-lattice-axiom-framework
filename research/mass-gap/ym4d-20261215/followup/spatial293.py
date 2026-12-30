"""Exact finite algebra for SI293. No Wilson heat or continuum estimate."""
from fractions import Fraction as F
from itertools import product
from collections import Counter


def qmul(x, y):
    a, b, c, d = x
    w, x1, y1, z = y
    return (a*w-b*x1-c*y1-d*z, a*x1+b*w+c*z-d*y1,
            a*y1+c*w+d*x1-b*z, a*z+d*w+b*y1-c*x1)


def inverse(x):
    return (x[0], -x[1], -x[2], -x[3])


def qproduct(*qs):
    result = (1, 0, 0, 0)
    for q in qs:
        result = qmul(result, q)
    return result


def check_gauges():
    # Uniform signed axes on S^3 integrate degree <= 2 exactly.
    axes = [tuple(s * int(i == j) for i in range(4))
            for j in range(4) for s in (-1, 1)]
    assert qmul(axes[3], axes[5]) != qmul(axes[5], axes[3])
    for direction in (-1, 1):
        actual = Counter()
        marked_open = marked_closed = 0
        for g in product(axes, repeat=3):
            rat = [qmul(inverse(g[i]), g[(i+direction) % 3]) for i in range(3)]
            dressed = [qproduct(axes[3+i], rat[i], axes[5-i]) for i in range(2)]
            actual[tuple(dressed)] += 1
            marked_open += (1+rat[0][0])*(1+rat[1][0])
            marked_closed += (1+rat[0][0])*(1+rat[1][0])*(1+rat[2][0])
        assert actual == Counter({p: len(axes) for p in product(axes, repeat=2)})
        assert F(marked_open, 8**3) == 1
        # Exact SU(2) integral differs when including the closing sheet.
        assert F(marked_closed, 8**3) == 1 + F(1, 16)
    print("SU(2) gauge integral, open and closed", F(marked_open, 512),
          F(marked_closed, 512))


def check_cyclic():
    # Independent contraction by reduced matrix and by pointwise swaps.
    values = ((1, 3, -2), (2, 0, 4))
    norm2 = sum(t*t for row in values for t in row)
    gram = [[sum(a*b for a, b in zip(row, col)) for col in values]
            for row in values]
    def prod(xs):
        a = 1
        for x in xs:
            a *= x
        return a
    for k in (2, 3, 4):
        direct = 0
        reduced = 0
        for x in product(range(2), repeat=k):
            reduced += prod(gram[x[i]][x[i-1]] for i in range(k))
            for y in product(range(3), repeat=k):
                direct += prod(values[x[i]][y[i]] * values[x[i-1]][y[i]]
                               for i in range(k))
        assert direct == reduced and 0 < reduced < norm2**k
        print("cyclic trace", k, F(direct, norm2**k))


def check_pins():
    # Exact two-state positive symmetric transfer. Rows can be arbitrarily rare.
    for p in [F(1, 3), F(1, 10**12)]:
        for m in [8, 32]:
            for a in [F(m-1, m), F(m*m-1, m*m)]:
                B = 8
                def diag(pi, j):
                    return pi + (1-pi) * a**j
                z = 1+a**B
                moment = unweighted = 0
                for pi in (p, 1-p):
                    d = diag(pi, B)
                    power = (diag(pi, B-1)/d)**(B//2)
                    assert power*d <= diag(pi, B//2)
                    moment += power*d/z
                    unweighted += power*pi
                assert moment <= (1+a**(B//2))/z
                assert unweighted != moment
                assert (1+a**(4*m))**2 > (1+a**(8*m))
                if a == F(m-1, m):
                    assert 1+a**(4*m) < F(10, 9)
                else:
                    assert 1+a**(4*m) > F(10, 9)
    print("thermal pin moments and two physical rates differ at both weights")


def check_norm_trade():
    # A map K=|Bell><00| has two product terms. The product supremum
    # is 1 on the right and 1/sqrt(2) on the left, so the two sides differ.
    bell = ((1, 0), (0, 1))
    first = ((1, 0), (0, 0))
    def product_overlap_squared(rows):
        norms = [sum(x*x for x in r) for r in rows]
        assert sum(a*b for a,b in zip(*rows)) == 0
        return F(max(norms), sum(norms))
    p, q = map(product_overlap_squared, (first, bell))
    assert p == 2*q and p != q
    # Omitting the D factor in the product to rank-D bound fails.
    assert 1 > q and 1 <= 2*q
    # Three-term approximation (I+XX+ZZ)/3 to the Bell projector.
    # The equality of the largest singular value to 1/3 follows by
    # squaring the actual residual matrix below.
    ix = list(product(range(2), repeat=2))
    def term(i, j):
        v = F((i==j)*(1+(-1)**sum(i)) + all(a != b for a,b in zip(i,j)), 3)
        return v - F(bell[i[0]][i[1]]*bell[j[0]][j[1]], 2)
    for i in ix:
        for j in ix:
            assert sum(term(i,k)*term(k,j) for k in ix) == F(2*int(i==j)-bell[i[0]][i[1]]*bell[j[0]][j[1]], 18)
    print("asymmetric rank-2 map, rank control, Bell residual", p, q, F(1,3))


def check_low_labels():
    # Haar SU(2) polynomial tilt on the single free link of a rooted forest.
    # v=K=(1+cos(theta)/2)^n, K replaces exp(-H/4) in weighted Cauchy.
    # The character recursion and the independent even moment integral
    # both use exact arithmetic in different bases.
    from math import comb
    n = 24
    a = [F(1)]
    for _ in range(n):
        b = a+[F(0)]
        for j,w in enumerate(a):
            b[j+1] += w/4
            if j:
                b[j-1] += w/4
        a = b

    def haar_power(j):
        return sum(F(comb(j,2*k)*comb(2*k,k), (k+1)*16**k)
                   for k in range(j//2+1))

    integral = haar_power(n)
    norm2 = haar_power(2*n)
    assert a[0] == integral and sum(x*x for x in a) == norm2
    q = 1
    projection = sum(x*x for x in a[:q+1])
    dim = sum((j+1)**2 for j in range(q+1))
    assert projection <= dim*integral**2 < norm2
    # Single-list version uses (j+1)^2, keeping all matrix indices.
    for j, coeff in enumerate(a):
        assert coeff**2 <= (j+1)**2*integral**2
    assert a[1]**2 > 2*integral**2
    assert projection > (q+1)*integral**2   # dropping matrix multiplicities
    print("Haar low-label projection, upper, count-only failure",
          projection/norm2, dim*integral**2/norm2, (q+1)*integral**2/norm2)


def check_compression():
    # R=diag(1,1/2), Q projects onto (3,1)/sqrt(10).
    k = 4
    r = ((F(1), F(0)), (F(0), F(1,2)))
    q = ((F(9,10), F(3,10)), (F(3,10), F(1,10)))
    def mul(a,b):
        return tuple(tuple(sum(a[i][t]*b[t][j] for t in range(2))
                           for j in range(2)) for i in range(2))
    def tr(a):
        return a[0][0]+a[1][1]
    def fourth(a):
        return mul(mul(a,a),mul(a,a))
    z = tr(fourth(r))
    discarded = z-tr(mul(q,fourth(r)))
    kernel = mul(q,mul(r,q))
    compressed = tr(fourth(kernel))
    assert z-k*discarded <= compressed < z-discarded
    assert tr(kernel)**k == compressed
    assert compressed/tr(kernel)**k != compressed
    print("repeated correction necessary, heat, compressed, one cut",
          z, compressed, z-discarded)


def check_words():
    # Gram transfer of three vectors. Coordinate masks are orthogonal.
    # The trace expansion over a mask at every time includes a negative word.
    vs = ((1,0), (1,1), (-1,2))
    labels = range(len(vs))
    r = [[sum(a*b for a,b in zip(x,y)) for y in vs] for x in vs]
    def mul(x,y):
        return [[sum(x[i][t]*y[t][j] for t in labels)
                 for j in labels] for i in labels]
    def tr(x):
        return sum(x[i][i] for i in labels)
    vals = [r[i][j]*r[j][k]*r[k][i]
            for i,j,k in product(labels,repeat=3)]
    z2 = tr(mul(r,r))
    z3 = tr(mul(mul(r,r),r))
    assert min(vals)<0 and sum(vals)==z3<sum(map(abs,vals))
    assert max(map(abs,vals)) <= z2*max(r[i][i] for i in labels)
    print("word sum, absolute sum, least word", z3, sum(map(abs,vals)), min(vals))


if __name__ == "__main__":
    check_gauges()
    check_cyclic()
    check_pins()
    check_norm_trade()
    check_low_labels()
    check_compression()
    check_words()
