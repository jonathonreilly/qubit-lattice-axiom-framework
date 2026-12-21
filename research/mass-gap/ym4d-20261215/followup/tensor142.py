"""TP142 exact finite checks. No Wilson simulation, no continuum inference."""
from fractions import Fraction as Q
from itertools import product, combinations
from math import prod, comb


def matrix(n, m, f):
    return [[f(i, j) for j in range(m)] for i in range(n)]


def eye(n):
    return matrix(n, n, lambda i, j: int(i == j))


def adj(a):
    return [list(r) for r in zip(*a)]


def mul(*args):
    a = args[0]
    for b in args[1:]:
        assert len(a[0]) == len(b)
        a = [[sum(x*y for x, y in zip(r, c)) for c in zip(*b)] for r in a]
    return a


def kron(a, b):
    return [[x*y for x in u for y in v] for u in a for v in b]


def add(a, b, c=1):
    return [[x+c*y for x, y in zip(r, t)] for r, t in zip(a, b)]


def scale(x, a):
    return [[x*y for y in row] for row in a]


def tr(a):
    return sum(r[i] for i, r in enumerate(a))


def ptr(a, h, n):
    return matrix(n, n, lambda i, j: sum(a[k*n+i][k*n+j] for k in range(h)))


def det(a):
    if not a:
        return 1
    return sum((-1)**j * x * det([r[:j]+r[j+1:] for r in a[1:]])
               for j, x in enumerate(a[0]))


def psd(a):
    assert a == adj(a)
    return all(det([[a[i][j] for j in ix] for i in ix]) >= 0
               for d in range(1, len(a)+1) for ix in combinations(range(len(a)), d))


def padding():
    # Rank-one map with orthogonal input labels. The price in (4) is sharp.
    for q in (Q(0), Q(1, 7), Q(1, 2), Q(1)):
        a = [[1, 0, 0, 1]] + [[0]*4 for _ in range(3)]
        p = kron([[1, 0], [0, q]], eye(2))
        c = mul(a, p)
        m = ptr(mul(adj(a), a), 2, 2)
        assert m == eye(2)
        u = mul(adj(c), c)
        assert mul(u, u) == scale(1+q*q, u)
        assert psd(add(scale(1+q*q, eye(4)), u, -1))
        if q:
            assert not psd(add(eye(4), u, -1))
    print("physical padding has sharp squared price 1 + q^2")


def gluing():
    # A two-state reversible transfer, a nonsymmetric two-option insertion.
    R = [[Q(3, 4), Q(1, 4)], [Q(1, 4), Q(3, 4)]]
    I = eye(2)
    P = kron(R, I)
    M = {(a, b): [[1+2*a, b-a], [1+a+b, 2*b-1]]
         for a, b in product(range(2), repeat=2)}
    U = [[0]*2 for _ in range(2)]
    for (a, b), m in M.items():
        U = add(U, m, R[a][b]/2)
    D = {k: add(m, U, -1) for k, m in M.items()}
    B = matrix(4, 4, lambda i, j: R[i//2][j//2]*D[i//2, j//2][i%2][j%2])
    A = mul(P, B, P)
    C = mul(A, P)
    partial = ptr(mul(adj(A), A), 2, 2)
    expected = matrix(2, 2, lambda i, j: 0)
    bad = wrong_order = original = reflected = expected
    z = 0
    for x in product(range(2), repeat=6):
        w = prod(R[x[k]][x[(k+1) % 6]] for k in range(6))
        z += w
        f = D[x[4], x[5]]
        g = D[x[2], x[1]]
        expected = add(expected, mul(adj(g), f), w)
        bad = add(bad, mul(g, f), w)
        wrong_order = add(wrong_order, mul(f, adj(g)), w)
        original = add(original, f, w)
        reflected = add(reflected, adj(g), w)
    assert z == tr(mul(*([R]*6)))
    assert partial == expected
    assert partial != bad and partial != wrong_order and scale(1/z, expected) != partial
    assert scale(1/z, mul(reflected, original)) != partial
    rhs = scale(tr(mul(R, R)), kron(I, partial))
    assert psd(add(rhs, mul(adj(C), C), -1))
    # Test the matrix-valued inequality on nonsymmetric, non-product maps too.
    for seed in range(1, 15):
        H = matrix(4, 4, lambda i, j: (i*i+seed*j*j+3*i*j+5*seed) % 13-6)
        Y = mul(H, P)
        m = ptr(mul(adj(H), H), 2, 2)
        assert psd(add(scale(tr(mul(R, R)), kron(I, m)), mul(adj(Y), Y), -1))
    print("six-arc trace", z, "partial diagonal", partial[0][0], partial[1][1])


def activation():
    # Occupied sites may have arbitrarily rare upper states.
    for r in (1, 29, 10**10):
        p = Q(1, 1+r*r)
        h = [-Q(1, r), Q(r)]
        law = [1-p, p]
        x = Q(3, 5)
        transition = [[x*(a == b)+(1-x)*law[b] for b in range(2)] for a in range(2)]
        assert sum(law[a]*h[a] for a in range(2)) == 0
        assert sum(law[a]*h[a]**2 for a in range(2)) == 1
        c = sum(law[a]*transition[a][b]*h[a]*h[b]
                for a, b in product(range(2), repeat=2))
        assert c == x
        for n, d in ((2, 2), (3, 3), (4, 1)):
            diagonal = sum(prod(c if b else 1 for b in word)
                           for word in product(range(d+1), repeat=n))
            actual_heat = tr(transition)**(d*n)
            assert diagonal == (1+d*c)**n <= actual_heat
            assert (diagonal == actual_heat) == (d == 1)
            assert diagonal == sum(comb(n, j)*(d*c)**j for j in range(n+1))
        # One common random variable copied into two options breaks the frame bound.
        assert not psd(add(eye(2), [[1, 1], [1, 1]], -1))
        flip_avg = scale(Q(1, 2), [[1, 1], [1, 1]])
        charged = [[Q(7, 8), Q(1, 8)], [Q(1, 8), Q(7, 8)]]
        big = kron(transition, charged)
        assert tr(mul(kron(eye(2), flip_avg), big)) == tr(transition)
        assert tr(big) > tr(transition)
    print("activated return survives rare mass", p, "and the independent charged projection")


def controls():
    # Exact angular filter comparison, even closing shift, and the heat exponents.
    assert Q(3, 4)*Q(5, 4)/(1-Q(3, 8))**2 > Q(3, 2)**2
    assert (-1)**(64//2) == 1 and (-1)**(66//2) == -1
    assert Q(7, 3*108) + Q(12, 108**2) == Q(11, 486) < Q(1, 44)
    a = Q(16, 5)
    assert 3*(11-a)/11 == Q(117, 55)
    assert 3*(11-Q(1, 2)-a)/11 == Q(219, 110)
    assert Q(3*(11-9), 11) == Q(6, 11)
    # One light normalized neutral mode. Compare with an explicitly massive mode.
    m = 128
    s = m**12
    v = m*16
    slow = (1 - Q(1, m*(s//m)**2))**v
    massive = (1 - Q(1, m))**v
    assert slow > Q(99, 100) and massive < Q(1, 108)
    for x in (slow, massive):
        purity = (1+x*x)/(1+x)**2
        assert 1/(1+x)**2 <= purity <= 1/(1+x)
    # At physical period T, every listed nonzero massless mode has T|p| < 1.
    for k in (10, 15, 20):
        side, T = 2**k, 4*k
        r = side//(12*T)
        assert r > 0 and 3*(2*Q(22, 7)*r*T/side)**2 < 1
        assert (2*r+1)**3-1 >= Q(side, 12*T)**3
    print("angular, growth, neutral slow/massive and massless-mode controls passed")


if __name__ == "__main__":
    padding()
    gluing()
    activation()
    controls()
