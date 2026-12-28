"""SP255. Exact sign analogue with a simultaneous flip gauge. Python 3."""
from fractions import Fraction as F
from itertools import product

I = range(4)
tuples = tuple(product(I, repeat=4))


def verify(projected):
    a, b = F(1, 2), F(3, 4)
    def kernel(u, v):
        w = (F(1), a**u, b**v, a**u*b**v)
        if projected:
            w = tuple((w[i] + w[i ^ 3])/2 for i in I)
        return [[w[x ^ y] for y in I] for x in I]
    full = kernel(3, 3)
    lam = sum(full[0])
    f = [[F((-1)**((i & x).bit_count()), 2) for x in I] for i in I]
    r = [sum(full[0][x]*2*f[i][x] for x in I)/lam for i in I]
    assert r[0] == 1 and min(r) >= 0
    z = lambda n: sum(x**n for x in r)
    def arc(l):
        return [[sum(f[i][x]*r[i]**(l-1)*f[i][y] for i in I)/lam
                 for y in I] for x in I]
    arcs = {l: arc(l) for l in (5, 6, 7, 8)}
    asymmetric = False
    for u, v in ((0, 0), (3, 0), (0, 3), (1, 2), (3, 3)):
        A, B = kernel(u, v), kernel(3-u, 3-v)
        def h(l, A, B):
            p = arcs[l]
            return sum(p[x][y]*p[w][q]*A[x][q]*A[w][y]*B[x][y]*B[w][q]
                       for x, y, w, q in tuples)
        # Hilbert-Schmidt product contracting through A twice.
        def dot(i, j, k, l):
            return sum(f[i][x]*f[j][y]*B[x][y]*f[k][w]*f[l][q]*B[w][q] *
                       A[x][w]*A[y][q] for x, y, w, q in tuples)/lam**2
        ss = tt = F(0)
        for i, j in product(I, repeat=2):
            d = dot(i, j, i, j)
            assert d >= 0
            ss += (r[i]*r[j])**7 * dot(i, i, j, j)
            tt += (r[i]*r[j])**7 * d
        assert ss == h(8, A, B) and tt == h(8, B, A)
        asymmetric |= ss != tt
        assert ss <= z(6)*h(5, B, A)
        assert h(7, B, A)**2 <= h(6, B, A)*tt
        if (u, v) == (0, 0):
            assert (ss, tt) == (z(8)**2, z(16))
        if projected and (u, v) == (3, 0):
            assert A[0][0]*B[0][0] != full[0][0]
    assert asymmetric  # reusing the same profile twice would fail


for projected in (False, True):
    verify(projected)
for m in (10, 100, 1000):
    q = 1-F(1, m*m)
    assert q**m >= 1-F(1, m)
    assert 1+q**(2*m) < 2
print("SP255 exact finite checks passed")
