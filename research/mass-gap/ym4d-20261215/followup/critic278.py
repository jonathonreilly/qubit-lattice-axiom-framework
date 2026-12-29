"""Exact finite interference and rare-component controls for CR278. Python 3."""
from fractions import Fraction as F
from itertools import product
from math import isqrt

SCALE = 1 << 150


def root(x, upper=False):
    assert x >= 0
    k = isqrt((x.numerator * SCALE**2) // x.denominator)
    return F(k + int(upper), SCALE)


def tr(a):
    return list(zip(*a))


def mm(a, b):
    return [[sum(x*y for x, y in zip(row, col)) for col in tr(b)] for row in a]


def power(a, n):
    r = [[F(i == j) for i in range(len(a))] for j in range(len(a))]
    for _ in range(n):
        r = mm(r, a)
    return r


def diagonal(a):
    return [a[i][i] for i in range(len(a))]


def heat(a, n):
    return sum(diagonal(power(a, n)))


def trial(k, j, r):
    assert all(min(row) > 0 and sum(row) == 1 for row in list(k) + tr(k))
    assert j % 2 == 0 and r >= 1 and 4*(2*r+1) <= j
    R, Q = mm(k, tr(k)), mm(tr(k), k)
    Z = heat(R, j)
    p = [x/Z for x in diagonal(power(Q, j))]
    f = [x/Z for x in diagonal(power(R, j))]
    A, L = mm(power(R, r), k), mm(power(R, j-r-1), k)
    I = range(len(k))
    joint = [[A[i][z]*L[i][z]/Z for z in I] for i in I]
    assert list(map(sum, joint)) == f and list(map(sum, tr(joint))) == p
    U = [[sum(joint[i][z]*joint[i][w]/f[i] for i in I)/p[z]
          for w in I] for z in I]
    assert all(sum(row) == 1 for row in U)
    H = power(Q, j//2)
    density = [[H[i][l]**2/(Z*p[i]*p[l]) for l in I] for i in I]
    assert all(sum(p[l]*density[i][l] for l in I) == 1 for i in I)

    def conditional(z, test):
        return sum(U[z][i]*U[z][l]*test[i][l] for i, l in product(I, repeat=2))

    def bound(upper):
        h = [[root(x, upper) for x in row] for row in density]
        return sum(p[z]*root(conditional(z, h), upper) for z in I)**4

    lo, hi = bound(False), bound(True)
    old = sum(p[z]*conditional(z, density) for z in I)
    rhs = (heat(R, j-2*r-1)*heat(R, j//2+2*r+1))**2/Z**3
    assert Z <= lo <= hi <= min(old, rhs)
    # Coupling both arms to the identical redraw changes the old mean.
    assert old < sum(p[z]*density[z][z] for z in I)
    return hi, old, Z


def bit(t, b, j, r):
    # Use stationary reference b, so the half-step kernel on values is
    # the Markov transition t I + (1-t) 1 pi. The transfer ratio is t^2.
    p = [1-b, b]
    I = range(2)
    T = [[t*(i == l)+(1-t)*p[l] for l in I] for i in I]
    Z = heat(T, 2*j)
    q = [x/Z for x in diagonal(power(T, 2*j))]

    def conditional(s):
        A, B = power(T, s), power(T, 2*j-s)
        return [[A[i][l]*B[l][i]/(Z*q[i]) for l in I] for i in I]

    W, P = conditional(j), conditional(2*r+1)
    U = mm(P, P)
    h2 = [[W[i][l]/q[l] for l in I] for i in I]
    final = mm(mm(U, h2), tr(U))
    old = sum(q[i]*final[i][i] for i in I)
    chi = sum(q[i]*q[l]*(final[i][l]-1)**2 for i, l in product(I, repeat=2))
    c = lambda s: 1-b*(1-b)*(1-t**s)*(1-t**(2*j-s))/(Z*q[0]*q[1])
    nu = c(j)*c(2*r+1)**4
    assert old == 1+nu and chi == nu**2
    h = [[root(x, True) for x in row] for row in h2]
    Tread = mm(mm(U, h), tr(U))
    Jup = sum(q[i]*root(Tread[i][i], True) for i in I)
    assert old > F(10, 9) and chi > F(1, 20)
    assert Jup**4 < F(10, 9) and Z < F(10, 9)


def massless():
    # pi < 22/7 and upward-rounded square roots. Use the exponential
    # Taylor polynomial plus a geometric upper for its omitted tail.
    total = F(0)
    for n in range(1, 7):
        count = sum(sum(v*v for v in i) == n for i in product(range(-2, 3), repeat=3))
        x = F(22, 7)*root(F(n), True)
        value = term = F(1)
        for k in range(1, 33):
            term *= x/k
            value += term
        value += term*x/33/(1-x/34)
        total += count/value
    assert total > F(475, 1000)
    assert total**2/2 > F(1, 9)


if __name__ == "__main__":
    K = [[F(x, 40) for x in row] for row in ((37, 1, 2), (2, 35, 3), (1, 4, 35))]
    assert mm(K, tr(K)) != mm(tr(K), K)
    for j, r in ((12, 1), (16, 1), (20, 2), (28, 3)):
        trial(K, j, r)
    for j, r in ((12, 1), (16, 1), (20, 2), (28, 3)):
        bit(F(4, 5), F(4, 5)**(4*j), j, r)
    massless()
    print("CR278 finite inequalities and adverse controls verified")
