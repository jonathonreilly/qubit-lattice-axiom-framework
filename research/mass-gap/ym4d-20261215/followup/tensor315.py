"""TT315. Rational finite tests only. No empirical Wilson input."""
from fractions import Fraction as Q
from itertools import product
from math import isqrt


def multiply(a, b):
    return [[sum(x*y for x, y in zip(row, col)) for col in zip(*b)] for row in a]


def trace(a):
    return sum(row[i] for i, row in enumerate(a))


def test(raw):
    a = [[Q(x) for x in row] for row in raw]
    a2 = multiply(a, a)
    a4 = multiply(a2, a2)
    a6 = multiply(a2, a4)
    a8 = multiply(a4, a4)
    norm = trace(a2)
    p = trace(a4)/norm**2
    q = trace(a6)/norm**3
    actual = trace(a8)/trace(a4)**2
    labels = list(product(range(len(a)), repeat=2))
    d = [a[i][j]**2/norm for i,j in labels]
    ids = range(len(labels))
    w = [[a[i][l]*a[k][j]/(a[i][j]*a[k][l]) for k,l in labels] for i,j in labels]
    f = [[min(Q(1), x) for x in row] for row in w]
    u = [[2*x/(1+x*x) for x in row] for row in w]
    def mean(values):
        return sum(x*y for x, y in zip(d, values))
    def avg(table):
        return mean([mean(row) for row in table])
    assert avg(f) <= avg(w) == avg(u) == p
    assert mean([mean(row)**2 for row in w]) == q
    assert mean([mean(row)**2 for row in u]) <= 4*q
    t2 = [[f[i][j]*sum(d[k]*f[j][k]*f[k][i] for k in ids) for j in ids] for i in ids]
    t = avg(t2)
    assert t <= q and t**2 <= q**2 <= actual*p**3
    # Exact joint means of two triangles at overlaps one and two.
    assert mean([mean(row)**2 for row in t2]) <= t*p
    assert avg([[x*x for x in row] for row in t2]) <= p*p
    return p, t*t/p**3, actual


def rare(n, second):
    # Exact action of the raw matrix on functions constant on each group.
    l = n**6
    ds = [Q(1,n**3), Q(1,n), Q(1,n) if second else Q(1,n**3)]
    sizes = [l, 1, 1]
    eps = Q(1,n**16)
    a = [[eps*sizes[j]+(ds[i] if i == j else 0) for j in range(3)] for i in range(3)]
    a2 = multiply(a,a)
    a4 = multiply(a2,a2)
    a8 = multiply(a4,a4)
    def tr(mat, j):
        return trace(mat)+(l-1)*ds[0]**j
    norm = tr(a2,2)
    p = tr(a4,4)/norm**2
    lower = sum((d+eps)**6 for d in ds[1:])/norm**3
    upper = tr(a8,8)/tr(a4,4)**2
    assert lower**2/p**3 <= upper
    assert 16*p < Q(1,10)
    if second:
        assert upper < Q(51,100)
    else:
        assert lower**2/p**3 > Q(9,10)


def massless():
    # Same aspect as SD311, direct upper on exp via (1-x/k)^(-k)
    # represented by repeated squaring with rational downward rounding.
    scale = 10**10
    q = {}
    for n in range(1,28):
        radius = isqrt(n*scale**2)+1
        x = Q(22*radius,7*scale)
        w = int(scale*(1-x/2**20))
        for _ in range(20):
            w = (w*w)//scale
        q[n] = Q(w,scale)
    weights = [q[sum(t*t for t in z)] for z in product(range(-3,4),repeat=3) if any(z)]
    s = sum(weights)
    u = (s*s+sum(x*x for x in weights))/2+s**4/24
    assert u > Q(126,1000)
    # exp(6)>1000/3 by its Taylor polynomial up to order 10.
    a = r = Q(1)
    for k in range(1,11):
        a *= Q(6,k)
        r += a
    assert r > Q(1000,3)
    assert (1+Q(3,1000)*u)/(1+u)**2 < Q(79,100)


if __name__ == "__main__":
    test([[5,1,2],[1,4,1],[2,1,3]])
    assert test([[1,1],[1,1]]) == (1,1,1)
    slow = test([[999,1],[1,999]])
    fast = test([[101,99],[99,101]])
    assert slow[2] < Q(51,100) and fast[1] > Q(79,100)
    # Countercheck. Independent trial redraws pass on the slow control.
    assert (1-slow[0])**16 < Q(7,20)
    ordinary = test([[11,9],[9,11]])
    assert ordinary[1] < Q(3,4) and ordinary[2] > Q(999,1000)
    rare(16, True)
    rare(16, False)
    massless()
    print("TT315 passed: pair and triangle laws, overlaps, hidden levels, massless bound")

