"""CR294. Exact finite AR checks using only the Python standard library."""
from fractions import Fraction as F
from math import isqrt


def eye(n):
    return [[F(i == j) for j in range(n)] for i in range(n)]


def transpose(a):
    return list(map(list, zip(*a)))


def product(a, b):
    return [[sum(x*y for x, y in zip(row, col))
             for col in transpose(b)] for row in a]


def plus(a, b, c=1):
    return [[x+c*y for x, y in zip(row, other)] for row, other in zip(a, b)]


def scale(c, a):
    return [[c*x for x in row] for row in a]


def inverse(a):
    n = len(a)
    b = [row[:] + unit for row, unit in zip(a, eye(n))]
    for j in range(n):
        pivot = b[j][j]
        assert pivot
        b[j] = [x/pivot for x in b[j]]
        for i in range(n):
            if i != j:
                b[i] = [x-b[i][j]*y for x, y in zip(b[i], b[j])]
    return [row[n:] for row in b]


def positive(a):
    assert a == transpose(a)
    while a:
        if a[0][0] <= 0:
            return False
        a = [[a[i][j]-a[i][0]*a[0][j]/a[0][0]
              for j in range(1, len(a))] for i in range(1, len(a))]
    return True


def power(a, k):
    out = eye(len(a))
    while k:
        if k % 2:
            out = product(out, a)
        k //= 2
        if k:
            a = product(a, a)
    return out


def finite(M, rho, tau, ext):
    # Direct left and right observation covariance. No recursion used here.
    h, delta = 1-rho, 1-rho*rho
    rows, obs = range(M), range(-ext, M+ext)
    I = eye(M)

    def kernel(i, j):
        return rho**abs(i-j)/delta

    K = [[kernel(i, j) for j in rows] for i in rows]
    H = [[kernel(i, j)+tau*(i == j) for j in obs] for i in obs]
    C = [[kernel(i, j) for j in obs] for i in rows]
    E = [[tau*F(i == j) for j in obs] for i in rows]
    invH = inverse(H)
    pred = product(product(C, invH), transpose(C))
    Sigma = plus(K, pred, -1)
    assert Sigma == plus(scale(tau, I), product(product(E, invH), transpose(E)), -1)
    Q = inverse(K)
    J = [[F(i == j and i in (0, M-1)) for j in rows] for i in rows]
    D = [[F((2-(i in (0, M-1))) if i == j else -(abs(i-j) == 1))
          for j in rows] for i in rows]
    assert Q == plus(plus(scale(h*h, I), D, rho), J, rho*h)
    g = F(0)
    for _ in range(ext):
        g = rho*rho*(g+1/tau)/(1+g+1/tau)
    assert g*g*tau <= 1
    short = inverse(plus(Q, I, 1/tau))
    assert Sigma == inverse(plus(plus(Q, I, 1/tau), J, g))
    # Omitting the two end messages fails whenever the record extends.
    assert (Sigma == short) == (ext == 0)
    assert positive(plus(Sigma, short, -F(1, 17)))
    assert positive(plus(Sigma, K, -min(tau*(h*h+h/M), 1/tau)/100))
    assert positive(plus(Sigma, I, -min(tau*(h*h+h/M), 1/tau)*tau/100))
    # The direct projected test uses the coefficient map Q times pred.
    A = product(Q, pred)
    for k in (1, 2, 5, 11):
        loss = 1-delta*product(K, power(A, k))[0][0]
        right = delta*k*tau*inverse(plus(I, Q, (k+1)*tau))[0][0]
        resolvent = 1-delta*product(K, inverse(plus(I, plus(I, A, -1), k)))[0][0]
        assert 0 < right/17 <= resolvent <= loss <= 1
        if not ext:
            assert resolvent == right
        L = min(M, isqrt(int(k*tau-1))+1)
        assert loss <= 8*h*L+4*k*delta*tau/L
        if ext == 0 and k == 1 and M > 2:
            # The one-step endpoint loss need not equal a spectral edge.
            assert loss > sum(map(sum, Sigma))/sum(map(sum, K))


def check_counts():
    # Explicit, divergent auxiliary widths. M=m and rho=1-1/m
    # give physical row energy tending to one without evaluating a log.
    for ell in (16, 64, 256, 1024):
        m = ell**4
        k = m*m//ell**2
        L = m//ell
        h = F(1, m)
        upper = 8*h*L+4*k*h*(2-h)/L
        assert upper <= F(16, ell)
        # Compare k times the expression on the right of (1).
        rate = lambda t, x: min(t*(x*x+x/m), F(1, t))
        assert k*rate(1, h) == F(2, ell**2)
        assert k*rate(ell**2, h) == 2
        assert m*m*rate(1, h) == 2
        slow = F(1, m*m)
        assert m*m*rate(1, slow) < F(2, m)
        # Omitting h/M predicts the wrong onset for the slow field.
        assert m**3*rate(1, slow) >= 1
        assert m**3*slow**2 == F(1, m)


if __name__ == '__main__':
    count = 0
    for M in (2, 4, 6):
        for rho in (F(1, 2), F(7, 8), F(63, 64)):
            for tau in (F(1), F(M), F(M**2)):
                for ext in (0, 1, 3):
                    finite(M, rho, tau, ext)
                    count += 1
    check_counts()
    print(count, 'exact regressions, four lengths each. Boundary and count controls passed.')
