"""RP47. Exact normalization tests and scale diagnostics, without sampling."""
from fractions import Fraction as F
from math import log

I = ((F(1), F(0)), (F(0), F(1)))
R = ((F(4, 5), F(1, 5)), (F(1, 5), F(4, 5)))


def transpose(a):
    return tuple(zip(*a))


def mul(a, *factors):
    for b in factors:
        a = tuple(tuple(sum(x*y for x, y in zip(row, col)) for col in transpose(b))
                  for row in a)
    return a


def power(k):
    assert k >= 0
    return mul(I, *([R]*k))


def tr(a):
    return a[0][0]+a[1][1]


def stat(a):
    return sum(map(sum, a))/2


def proj(i):
    return tuple(tuple(F(a == b == i) for a in range(2)) for b in range(2))


def reflected():
    n, j = 48, 4
    # True width-j path event. Two oriented transitions have unequal kernels.
    events = [mul(proj(i), R, proj(1-i), power(j-1)) for i in (0, 1)]
    for K in events:
        assert K != transpose(K) and stat(K) == F(1, 10)
        # Stationary to circle, then 4-fold reflection. Avoid fractional powers.
        assert stat(K)**2 <= tr(mul(K, power(2*n-j)))
        V = mul(K, power(n//2-j))
        VV = mul(transpose(V), V)
        four = tr(mul(VV, VV))
        assert tr(mul(power(n//2), V))**4 <= tr(power(2*n//3))**3 * four
        assert four <= tr(mul(K, power(2*n-j)))
        assert four != tr(mul(V, V, V, V))
    # Three disjoint padded strips, one reserved trace gap and no independence.
    ks = [events[0], events[1], events[0]]
    weight = tr(mul(I, *(mul(k, power(3*j)) for k in ks)))
    assert weight/tr(power(n)) != stat(ks[0])**3
    bound2 = tr(power(j))**2
    for k in ks:
        W = mul(power(j), k, power(j))
        norm2 = tr(mul(transpose(W), W))
        assert norm2 <= tr(mul(k, power(5*j)))
        bound2 *= norm2
    assert weight**2 <= bound2
    print("Stationary square, fourth-power enlargement, three-strip bound passed")
    print("Dropping adjoints or using independent strips rejected")


def price():
    # Symmetric partition function with a nonzero residual Perron correction.
    n, j = 32, 2
    p = 6*j
    u, v, w = F(3, 4), F(2, 3), F(4, 5)

    def top(a):
        return u**a*(1+v**a)

    def heat(t, a):
        return (1+v**t)**a * (1+w**(t*a))

    for b in (n, 2*n):
        assert heat(b, p)*top(p)**b == heat(p, b)*top(b)**p
    lhs = heat(p, 2*n) * heat(n, p)**2 / heat(2*n, p)
    rhs = heat(p, n)**2
    correction = (top(n)**2/top(2*n))**p
    assert lhs == rhs*correction and lhs > rhs
    assert heat(j, 2*n)**(n-j) <= heat(j, n)**(2*n)
    assert correction**(n-j) <= heat(j, n)**(2*p)
    print("Raw crossing, exact thermal cancellation and enlargement passed")
    print("Omitting the residual top correction rejected")


def scales():
    # Asymptotic coefficients only. No numerical Wilson input.
    for gamma in [F(0), F(3, 25), F(1, 8), F(13, 100)]:
        product = 1-8*gamma
        separate = 1-16*gamma
        if gamma == F(3, 25):
            assert product > 0 > separate
        print("log heat exponent", gamma, "plane margin", product, "uncombined", separate)
    for L in (10**4, 10**8):
        # Negative log of the short-lag splitting up to an exponentially small error.
        T = 3*log(L)
        a = L**0.75-log(T)
        assert a > L**0.5 and a < L
        print("L", L, "splitting log / sqrt(L), / L", "%.6g" % (a/L**0.5),
              "%.6g" % (a/L))


if __name__ == "__main__":
    reflected()
    price()
    scales()
