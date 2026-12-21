"""MR140 exact arithmetic. No samples or conjectural heat bounds."""
from fractions import Fraction as Q
from itertools import product


def identity(n):
    return [[Q(i == j) for j in range(n)] for i in range(n)]


def transpose(a):
    return list(map(list, zip(*a)))


def mul(a, b):
    return [[sum(x*y for x, y in zip(row, col)) for col in zip(*b)]
            for row in a]


def power(a, n):
    z = identity(len(a))
    while n:
        if n % 2:
            z = mul(z, a)
        a = mul(a, a)
        n //= 2
    return z


def trace(a):
    return sum(row[i] for i, row in enumerate(a))


def kron(a, b):
    return [[x*y for x in ra for y in rb] for ra in a for rb in b]


def reset(p, l):
    return [[l*Q(i == j)+(1-l)*x for j, x in enumerate((1-p, p))]
            for i in (0, 1)]


def cut(a, g):
    return [[a[i][j] for j in g] for i in g]


def norm2(a, pi):
    return sum(pi[i]/pi[j]*a[i][j]**2 for i in range(len(pi))
               for j in range(len(pi)))


def test_cycles():
    # Transfer on a neutral bit times a charged bit. The flat projection
    # kills precisely the sign-odd directions. A nonuniform stationary
    # measure tests use of the Perron normalization in the open formulas.
    a, l, z = Q(1, 17), Q(3, 4), Q(15, 16)
    pi = [(1-a)/2, (1-a)/2, a/2, a/2]
    p = kron(reset(a, l), reset(Q(1, 2), z))
    f = kron(identity(2), reset(Q(1, 2), 0))
    assert mul(f, f) == f and mul(f, p) == mul(p, f)
    m, d = 16, 3
    heat = trace(mul(power(p, m), f))
    assert heat == 1+l**m
    assert trace(power(p, m)) == heat*(1+z**m) > heat
    # A letter is the ordered pair of strictly internal states in a
    # length-three path. These strips have asymmetric rank-one inserts.
    letters = list(product(range(4), repeat=2))
    w = [pi[x]*p[x][y] for x, y in letters]
    assert sum(w) == 1
    g = [i for i, (x, y) in enumerate(letters) if x + 2*y < 7]
    keep = set(letters[i] for i in g)
    kept = [[p[x][y]*Q((x, y) in keep) for y in range(4)]
            for x in range(4)]
    sg = mul(mul(p, kept), p)
    for k in [1, 2, 4]:
        gap = m//k-d
        # Direct path integration with the middle transition restricted.
        K = mul(power(p, gap), f)
        good = trace(power(mul(sg, K), k))
        assert 0 < good < heat
        # Separate stationary pair of strips. Start b' after the gap.
        middle = mul(mul(p, K), p)
        A = [[middle[y][u]*p[u][v] for u, v in letters]
             for x, y in letters]
        assert all(sum(row) == 1 for row in A)
        assert mul([w], A) == [w]
        assert trace(power(A, k)) == heat
        assert trace(power(cut(A, g), k)) == good
        if k == 2:
            assert sum(w[i]*A[i][j]**2/w[j] for i in range(16)
                       for j in range(16)) > heat
            J = mul(power(p, d), K)
            Jg = mul(sg, K)
            b = [[J[i][j]-Jg[i][j] for j in range(4)] for i in range(4)]
            assert norm2(b, pi) <= trace(mul(b, J)) <= heat-good
            centered = sum((A[i][j]-w[j])*(A[j][i]-w[i])
                           for i in g for j in g)
            pr = sum(w[i]*A[i][j] for i in g for j in g)
            assert good == centered+2*pr-sum(w[i] for i in g)**2
        if k == 1:
            # Simulate reversal by relabeling the two internal row states.
            rev = [letters.index((y, x)) for x, y in letters]
            assert all(w[rev[i]] == w[i] for i in range(16))
            assert any(A[i][i] < w[i] for i in range(16))
            sym = [sum(A[r][s] for r in (i, rev[i])
                       for s in (i, rev[i]))/4-w[i] for i in range(16)]
            assert all(x >= 0 and x >= A[i][i]-w[i]
                       for i, x in enumerate(sym))
            assert good-sum(w[i] for i in g) <= sum(sym[i] for i in g)
            assert l**m <= sum(sym) <= (l**m+l**gap)/2
            assert sum(sym) == l**(gap+2)*(1+l)/2
            # Hiding the neutral bit leaves a nonseparating single letter.
            assert trace([[Q(1)]]) != heat
    print("exact projected cycles k=1,2,4, asymmetric repeats and truncation passed")


def rare_and_hidden():
    for m in (16, 32, 64):
        a = Q(1, 2**m)
        slow, fast = 1-Q(1, m*m), 1-Q(2, m)
        # The center-row label separates odd and even paths around it.
        slow_return = power(reset(a, slow), m)[1][1]
        assert slow_return == a+(1-a)*slow**m
        assert slow_return/(1+slow**m) > Q(12, 25)
        assert slow**m > Q(1, 4) > fast**m
        assert 1+(1-slow**m)*(-a) < 1+Q(1, 4) < 1+slow**m
        assert (1+fast**m)*(1+slow**m) > 1+Q(1, 4)
        # At this mass the bit contributes nothing to any test that only
        # checks retention of the common letter. Earlier waits can expose it.
        assert a*slow**(m*m) > (1-a)*fast**(m*m)
    assert Q(1, 4)-Q(5, 4)/200 == Q(39, 160)
    print("gapped, gapless, hidden slow, normalized wait and rare-tail controls passed")


if __name__ == "__main__":
    test_cycles()
    rare_and_hidden()
