"""Algebraic stress tests for SR115, WA115 and PF115. Python 3, exact rationals."""
from fractions import Fraction as Q


def product(a, b):
    return [[sum(x*y for x, y in zip(row, col)) for col in zip(*b)] for row in a]


def trace(a):
    return sum(row[i] for i, row in enumerate(a))


def square_moment():
    # A nonconstant stationary measure. Check the normalizer in SR115 (3).
    p = [Q(1, 4), Q(1, 2), Q(1, 4)]
    T = [[Q(1, 2), Q(1, 2), 0], [Q(1, 4), Q(1, 2), Q(1, 4)], [0, Q(1, 2), Q(1, 2)]]
    powers = [[[Q(i == j) for j in range(3)] for i in range(3)]]
    for _ in range(12):
        powers.append(product(powers[-1], T))
    s, t = 12, 3
    mass = chi = 0
    for i in range(3):
        for j in range(3):
            w = powers[s][i][i]/trace(powers[s])*powers[t][i][j]
            ell = powers[s-t][j][i]/powers[s][i][i]
            mass += w*ell
            chi += w*(ell-1)**2
    assert mass == 1
    assert 0 < chi <= trace(powers[s-2*t])/trace(powers[s])-1
    # Substitution of the unchanged period would incorrectly force chi = 0.
    print("SR115 chi-square", chi)


def trap():
    # Compare the spectral ratio with the full matrix bridge at s=8.
    s, j, n = 8, 2, 8
    b, eps = Q(1, s), Q(1, s**5)
    a = b*b/(1-b)
    def entry(i, k):
        if i < n and k < n:
            return a*(i == k)+(1-b-a)/n
        if i >= n and k >= n:
            return (1-b)*(i == k)
        return b*(i % n == k % n)
    T = [[(1-eps)*entry(i, k)+eps/(2*n) for k in range(2*n)] for i in range(2*n)]
    T2 = product(T, T)
    T6 = product(T2, product(T2, T2))
    T8 = product(T2, T6)
    z, r = (1-eps)*(1-2*b), (1-eps)*(1-b+a)
    d = a/(1-b+a)
    assert trace(T8) == 1+z**s+(n-1)*r**s
    for i, sign, t in ((0, 1, d), (n, -1, 1-d)):
        num = (1+sign*z**j)*(1+sign*z**(s-j))/(4*n)+(1-Q(1, n))*r**s*d*t
        den = (1+z**s)/(2*n)+(1-Q(1, n))*r**s*t
        actual = sum(T2[i][k]*T6[k][i] for k in range(n))/T8[i][i]
        assert actual == num/den < 1
    print("SR115 ordinary and trap bridge ratios agree with the full 16-state powers")


def mul(u, v):
    a, b, c, d = u
    w, x, y, z = v
    return (a*w-b*x-c*y-d*z, a*x+b*w+c*z-d*y, a*y-b*z+c*w+d*x, a*z+b*y-c*x+d*w)


def long_product():
    e = (1, 0, 0, 0)
    a = (0, 1, 0, 0)
    b = (0, 0, 1, 0)
    r = (Q(3, 5), 0, 0, Q(4, 5))
    old = new = bad = power = e
    for mark, u in ((False, a), (True, b), (False, a), (True, a), (True, b)):
        inv = (old[0], -old[1], -old[2], -old[3])
        moved = mul(mul(mul(inv, r), old), u) if mark else u
        new = mul(new, moved)
        bad = mul(bad, mul(r, u) if mark else u)
        old = mul(old, u)
        if mark:
            power = mul(power, r)
        assert new == mul(power, old)
    assert bad != new
    print("WA115 conjugated rotations compose; unconjugated ones fail")


def projected_root():
    T = [[Q(3, 4), Q(1, 4)], [Q(1, 4), Q(3, 4)]]
    B = [[Q(3, 2), 0], [0, Q(1, 2)]]
    P = [[Q(1, 2)]*2 for _ in range(2)]
    U = product(B, T)
    assert trace(product(U, product(U, P))) == Q(9, 8)
    assert trace(product(U, product(P, product(U, P)))) == 1
    print("PF115 shared root 9/8; extra projection 1")


if __name__ == "__main__":
    square_moment()
    trap()
    long_product()
    projected_root()
