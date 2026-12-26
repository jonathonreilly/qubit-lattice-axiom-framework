"""Finite diagnostics for MC214. Python standard library only."""
from fractions import Fraction as Q
from itertools import product
from math import asin, asinh, cos, exp, factorial, log, pi, sin, sinh


def weights(nodes, x):
    result = []
    for j, a in enumerate(nodes):
        value = Q(1)
        for l, b in enumerate(nodes):
            if l != j:
                value *= Q(x - b, a - b)
        result.append(value)
    return result


def grid():
    # 128 points, N=8, two valid good-line sets each omitting both ends.
    g = [Q(j, 127) for j in range(-127, 128, 2)]
    h = [x for x in g if abs(x) <= Q(15, 16)]
    assert len(h) >= 15 * len(g) // 16
    n = 8
    nodes = h[::15][:n]
    assert min(b-a for a, b in zip(nodes, nodes[1:])) >= Q(1, 8*n)
    coeff = weights(nodes, Q(1))
    assert sum(map(abs, coeff)) < 512 ** n
    for p in range(n):
        assert sum(a*x**p for a, x in zip(coeff, nodes)) == 1
    # f(x,y)=1+(xy/(R a))^8. On |x|<=a, the y disk sup is <=2.
    # A bad corner has both full lines potentially above 2.
    radius, a = 10**22, Q(15, 16)
    rho = Q(1, 10**10)
    assert 512**3*rho < Q(1, 2) and Q(3, radius-1) <= rho*rho
    assert 1+a**(-n) < 2*rho**(-n)
    h1 = sum(c*z**n for z, c in zip(nodes, coeff))
    error = (1-h1*h1) / (radius*a)**n
    assert abs(error) <= rho**n and error
    # Perturbation without the raw cap. A cardinal spike vanishes on
    # every mesh line except the last in each direction.
    spike = lambda z: int(z == g[-1])
    assert sum(spike(z) for z in g) == 1
    assert sum(c*spike(z) for z, c in zip(nodes, coeff)) == 0
    assert spike(g[-1])**2 == 1


def curl():
    # Direct inverse time transform, independently compared to the pole.
    for k in (3, 5, 9):
        p = (0.37, 0.19, 0.25)
        a, b, c = [4*sin(x/2)**2 for x in p]
        w = 2*asinh((a+b+c)**0.5 / 2)
        m = 512
        actual = sum(cos(k*2*pi*i/m)*(a+b) /
                     (4*sin(pi*i/m)**2+a+b+c) for i in range(m))/m
        target = (a+b)*exp(-k*w)/(2*sinh(w))
        assert abs(actual-target) < 1e-14 and target > 0


def jensen():
    # Pad a deficient measure by missing mass at zero, not by rescaling.
    nu = [(Q(1, 2), Q(1, 5)), (Q(7, 8), Q(1, 4))]
    value = lambda k: sum(a*r**(k-2) for r, a in nu)
    for k in range(3, 10):
        for n in range(k+1, 20):
            assert value(n)**(k-2) > value(k)**(n-2)
    # The same exponent bound fails with a signed measure.
    signed = lambda k: Q(1, 2)**(k-2)-Q(1, 100)*Q(7, 8)**(k-2)
    assert signed(12) < signed(3)**10


def sine_pairings():
    # Leading signed exponential coefficient versus recursive Wick pairing.
    a = lambda i, j: 2*i+3*j+1
    def wick(idx):
        if not idx:
            return 1
        return sum(a(idx[0], idx[j])*wick(idx[1:j]+idx[j+1:])
                   for j in range(1, len(idx)))
    for k in (1, 2, 3, 4):
        n = 2*k
        vals = [0]*(k+1)
        for s in product((-1, 1), repeat=n):
            p = sum(a(i,j)*s[i]*s[j] for i in range(n) for j in range(i+1,n))
            for d in range(k+1):
                vals[d] += (-1)**(s.count(-1)+k)*(-p)**d
        assert not any(vals[:k])
        assert vals[k] == (2**n)*factorial(k)*wick(list(range(n)))


def controls():
    # Log bounds for an infinite lattice free scalar at tm. Restrict
    # |p_i|<=1/m below, use G(0)<=delta^-2 and omega>=omega(0) above.
    m = 2**20
    def bounds(t, delta):
        low = 2*asinh(delta/2)
        high = 2*asinh((delta*delta+3/m**2)**0.5/2)
        return (-t*m*high-3*log(pi*m)-log(2*sinh(high)),
                -t*m*low-2*log(delta))
    heavy1 = bounds(1, m**(-0.5))
    heavy2 = bounds(2, m**(-0.5))
    light2 = bounds(2, 1/m)
    # Coefficient exp(-3 sqrt m). Compare positive covariances.
    fail_upper = log(2)+max(heavy2[1], light2[1]-6*m**0.5)
    assert heavy1[0]-fail_upper > 950
    # Coefficient exp(-m^(1/4)). The light field now dominates both lags.
    assert light2[0]-2*m**0.25 > heavy1[1]+800
    # Exponentially small soft overlap reverses dominance after a wait.
    for t, expect_soft in ((1, False), (4*m, True)):
        assert (-2*m-t/4 > -t) == expect_soft


if __name__ == '__main__':
    for check in (grid, curl, jensen, sine_pairings, controls):
        check()
        print(check.__name__, 'ok')
