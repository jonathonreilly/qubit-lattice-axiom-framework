"""Finite algebraic controls for MW44. No sampling or asymptotic validation."""
from fractions import Fraction as Q


def dot(a, b):
    return sum(x*y for x, y in zip(a, b, strict=True))


def mul(matrix, a):
    return [dot(row, a) for row in matrix]


def add(a, b, t=Q(1)):
    return [x+t*y for x, y in zip(a, b, strict=True)]


def derivative(f, a, v):
    # Exact centered four-node interpolation for the quartic test action.
    g = lambda t: f(add(a, v, Q(t)))
    return (8*(g(1)-g(-1))-g(2)+g(-2))/12


def correction():
    # Two sites, three colors. A symmetric cut propagator commuting with Delta.
    D = [[Q(2*(i == j)-(abs(i-j) == 3)) for j in range(6)] for i in range(6)]
    K = [[Q(3*(i == j)+(abs(i-j) == 3), 7) for j in range(6)] for i in range(6)]
    a = list(map(Q, [2, 7, -3, 5, 4, -1]))
    h = list(map(Q, [1, 0, 0, 0, 0, 0]))
    P = lambda u: u[0]*(u[1]*u[5]-u[2]*u[4])
    F = lambda u: dot(u, u)**2/4
    g = Q(1, 37)
    U = lambda u: dot(u, mul(D, u))/2 + g*P(u) + g*g*F(u)

    def C(u):
        return [Q(0), u[5]/2, -u[4]/2, Q(0), -u[2]/2, u[1]/2]

    y = mul(K, C(a))
    basis = [[Q(i == j) for j in range(6)] for i in range(6)]
    assert sum(mul(K, C(v))[i] for i, v in enumerate(basis)) == 0
    assert dot(a, C(a)) == derivative(P, a, h)
    annulus = dot(add(a, mul(D, mul(K, a)), -1), C(a))
    cubic = derivative(F, a, h)-derivative(P, a, y)
    expected = dot(mul(D, a), h) + g*annulus + g*g*cubic - g**3*derivative(F, a, y)
    assert derivative(U, a, add(h, y, -g)) == expected
    assert derivative(U, a, add(h, y, g)) != expected
    assert annulus and cubic and derivative(P, a, y)
    print("corrected derivative", expected, "annular term", annulus, "wrong sign rejected")


def projected_divergence():
    phi = list(map(Q, [2, 3, -4, 5, 6]))
    h = [y-x for x, y in zip(phi, phi[1:])]
    div = add([Q(0)]+h, h+[Q(0)], -1)
    proj = [x-sum(phi)/len(phi) for x in phi]
    assert sum(div) == 0 and sum(phi) != 0
    assert dot(proj, div) == dot(h, h) == dot(phi, div)
    assert dot(proj, div) != -dot(h, h)
    print("projected covariance", dot(proj, div), "opposite orientation rejected")


def powers():
    M = Q(83, 100)
    for m in [Q(9, 10), Q(201, 200)]:
        R = Q(6, 5)*m
        d = m-M
        losses = [3*d-1+M*Q(501, 1000), 2*d-1+R*Q(501, 1000),
                  d-1+Q(9, 10)*M, 5*d-1, 2*d+3*(m-R)]
        assert max(losses) < 0 and R < 2*m and R < 2
        print("m exponent", str(m), "powers", *(str(x) for x in losses))
    assert 3*d+R*Q(501, 1000)-1 > 0  # charging largest seam everywhere
    assert d+M-1 > 0                  # forgetting harmonic cancellation
    assert 3*d+2*M-2 > 0              # leaving a mass term
    print("three adverse charges rejected")


if __name__ == "__main__":
    correction()
    projected_divergence()
    powers()
