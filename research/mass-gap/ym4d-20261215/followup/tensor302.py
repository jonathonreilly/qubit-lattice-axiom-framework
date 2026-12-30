"""TH302. Exact finite controls, run with python3 tensor302.py."""
from fractions import Fraction as F
from itertools import product


def matmul(a, b):
    return [[sum(x*y for x, y in zip(row, col)) for col in zip(*b)] for row in a]


def trace_power(a, q):
    p = a
    for _ in range(1, q):
        p = matmul(p, a)
    return sum(row[i] for i, row in enumerate(p))


def independent_columns(cols):
    basis = {}
    for v in cols:
        v = list(v)
        for k, w in basis.items():
            v = [x - v[k]*y for x, y in zip(v, w)]
        k = next((j for j, x in enumerate(v) if x), None)
        if k is not None:
            basis[k] = [x/v[k] for x in v]
    return list(zip(*basis.values()))


def inverse(a):
    n = len(a)
    p = [row + [F(i == j) for j in range(n)] for i, row in enumerate(a)]
    for i in range(n):
        assert p[i][i] > 0  # positive definite Gram
        p[i] = [x/p[i][i] for x in p[i]]
        for j in range(n):
            if j != i:
                p[j] = [x-p[j][i]*y for x, y in zip(p[j], p[i])]
    return [row[n:] for row in p]


def compressed(cols, a, q):
    w = independent_columns(cols)
    wt = list(zip(*w))
    gram = matmul(wt, w)
    shifted = matmul(wt, [[x*y for x in row] for y, row in zip(a, w)])
    return trace_power(matmul(inverse(gram), shifted), q)


def test_pins():
    # T is the tensor product of two fair refresh signs (1/2 and 1/4).
    # Its physical eigenbasis is the normalized Walsh matrix, B=2.
    h = [[1, 1, 1, 1], [1, 1, -1, -1], [1, -1, 1, -1], [1, -1, -1, 1]]
    t = [F(1, 2**j) for j in range(4)]
    a = [x*x for x in t]
    z = sum(a)
    q = 4
    heat = sum(x**q for x in a)
    delta = F(1, 4)
    d = 4
    for r in (1, 2, 3):
        means = [F(0)]*4
        for pins in product(range(4), repeat=r):
            # Diagonal thermal masses are uniform. Compute S directly.
            s = [[t[i]*t[j]*sum(h[k][i]*h[k][j] for k in pins)/r
                  for j in range(4)] for i in range(4)]
            e = [sum((s[i][j]/a[j] - (i == j))**2 for i in range(4))
                 for j in range(4)]
            means = [x+y/F(4**r) for x, y in zip(means, e)]
            # Gram support also works for exact repeated columns.
            cols = [[h[k][j]*t[j]*a[j]**m for j in range(4)]
                    for k in pins for m in range(d+1)]
            read = compressed(cols, a, q)
            assert read == heat
            assert read >= (1-delta/q)**q*(heat-5*sum(x**q*y for x,y in zip(a,e)))
        assert means == [(z/x-1)/r for x in a]
        assert sum(x**q*y for x,y in zip(a,means)) == (z*sum(x**(q-1) for x in a)-heat)/r
        assert (sum(x**(q-1) for x in a))**(q-1) <= z*heat**(q-2)
    # Repeating one pin fails the iid second moment at r=3.
    assert z-1 > (z-1)/3


def test_filter():
    # U_{2d}(sqrt x) recurrence requires no square roots.
    for x in (F(i, 32) for i in range(65)):
        prev, cur = F(1), 4*x-1
        for d in range(1, 15):
            if x <= 1:
                assert (1-x)*cur**2 <= 1
            else:
                assert cur >= 2*d+1
            prev, cur = cur, (4*x-2)*cur-prev
    q, delta = 4, F(1, 4)
    tiny = F(1, 100)
    assert (tiny*(1-delta/q))**q >= (1-delta)*tiny**q
    assert max(F(0), tiny-delta/q)**q == 0  # additive shift fails


def test_obstruction():
    # Four Walsh labels with one vacuum and three equal excitations.
    a = [F(1), F(1,4), F(1,4), F(1,4)]
    v = [F(1), F(1,2), F(1,2), F(1,2)]
    for d in (1, 3, 12):
        cols = [[x*y**m for x,y in zip(v,a)] for m in range(d+1)]
        assert compressed(cols, a, 4) == 1+F(1,4)**4 < sum(x**4 for x in a)
    # z = 1 + n^(q-1) and K=n^q, so the true heat is exactly two.
    for q in (2, 3, 6, 16):
        n = 64
        k, x = n**q, F(1,n)
        z = 1+k*x
        assert (z-1)**q == k**(q-1)
        assert 1+k*x**q == 2
        assert 1+z*x**q < 2*F(3,4)**2  # linear list at delta=1/4 fails
    for m in (4, 16, 64):
        assert (1-F(1,m))**m < F(1,2)
        assert (1-F(1,m*m))**m >= 1-F(1,m)
    assert F(1)**128 == 1


if __name__ == "__main__":
    test_pins()
    test_filter()
    test_obstruction()
    print("TH302 exact pin moments, Gram support, filter and controls passed")
