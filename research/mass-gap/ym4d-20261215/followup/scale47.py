"""SW47. Distinct-node Newton and scale checks. No data from Wilson runs."""
from fractions import Fraction as F
from math import prod, log


def evaluate(poly, x):
    return sum(c*x**i for i, c in enumerate(poly))


def homogeneous(nodes, order):
    h = [F(1)]+[F(0)]*order
    for z in nodes:
        for a in range(1, order+1):
            h[a] += z*h[a-1]
    return h


def newton(nodes, k, lag):
    p, base = [F(0)]*k, [F(1)]
    for i in range(min(k, lag+1)):
        c = homogeneous(nodes[:i+1], lag-i)[-1]
        for j, x in enumerate(base):
            p[j] += c*x
        base = [x-nodes[i]*y for x, y in zip([F(0)]+base, base+[F(0)])]
    return p


def check_newton():
    z = [F(1)]+[F(999, 1000)]*7+[F(5, 7)]*5+[F(2, 9)]*11+[F(1, 100)]*3+[F(0)]
    distinct = sorted(set(z)-{F(0)}, reverse=True)
    J = sum(distinct[1:])
    assert J < sum(z)-1
    for k in range(2, 8):
        nodes = distinct+[F(0)]*k
        for lag in (1, 3, 12, 31):
            p = newton(nodes, k, lag)
            geom = prod(sum(x**j for j in range(lag+1)) for x in distinct[1:])
            assert sum(map(abs, p)) <= 2*k*geom*prod(1+x for x in distinct[1:])
            for x in z:
                err = x**lag-evaluate(p, x)
                rem = (homogeneous(nodes[:k]+[x], lag-k)[-1] if lag >= k else F(0))
                assert err == prod(x-a for a in nodes[:k])*rem
                assert abs(err) <= geom*(J/(k-1))**(k-1)
                if x in nodes[:k]:
                    assert err == 0
    # Large exact multiplicities are cheap only in the polynomial interpolation.
    print("Distinct inputs", len(distinct), "positive levels counting multiplicity", len(z)-1)
    print("24 exact polynomials. Ties, missed points, zero padding and budgets passed.")


def scales():
    # Exact rational exponents for the scale choices before floors.
    # Coordinates encode powers of L, D, log L.
    a, d, t = (1, 0, 0), (0, 1, 0), (0, 0, 1)
    add = lambda *v: tuple(sum(s) for s in zip(*v))
    mul = lambda q, v: tuple(q*x for x in v)
    b = mul(F(1, 4), (1, -5, -3))
    r = add(a, mul(-1, d))
    K = mul(F(1, 3), add(mul(2, r), mul(-1, b), mul(-1, a)))
    assert K == add(b, d, t)
    U = add(a, b)
    assert U == add(r, K, mul(-1, t))
    u = add(K, mul(-1, r))
    assert K == mul(-1, add(b, a, mul(2, u)))
    assert add(b, t, mul(-1, K)) == mul(-1, d)
    print("L, D, log L powers of U", *(str(x) for x in U))
    print("Plane clipping, heat loss, union and Newton exponents agree.")
    for L in (10**6, 10**12, 10**24):
        # A synchronized sign with energy e^-L has log splitting L-log T+o(1).
        T = 6*log(L)
        U0 = L**1.25/log(L)**0.75
        assert L < U0 < L**2
        print("L", L, "splitting log / U0", "%.7g" % ((L-log(T))/U0),
              "smaller splitting log / U0", "%.7g" % ((L**2-log(T))/U0))


if __name__ == "__main__":
    check_newton()
    scales()
