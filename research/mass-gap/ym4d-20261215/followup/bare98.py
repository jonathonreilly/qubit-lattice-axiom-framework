"""BR98. Exact sphere integrals and a noncommuting compression."""
from fractions import Fraction as F
from math import factorial


def moment(a, b):
    # Coordinates x0 and i*x1 of the Haar unit quaternion.
    if a % 2 or b % 2:
        return F(0)
    u, v = a//2, b//2
    return F((-1)**v * factorial(a) * factorial(b),
             4**(u+v) * factorial(u) * factorial(v) * factorial(1+u+v))


def shifted(z, bound):
    # Compute character polynomials by Cayley-Hamilton on a determinant-one matrix.
    prev, poly = {}, {(0, 0): F(1)}
    trace = {(1, 0): z+1/z, (0, 1): z-1/z}
    for n in range(bound+1):
        actual = sum(p*q*(-1)**b*moment(i+a, j+b)
                     for (i, j), p in poly.items() for (a, b), q in poly.items())
        predicted = sum(z**(2*(n-2*j)) for j in range(n+1))/(n+1)
        assert actual == predicted and 4*actual >= z**n
        if n:
            assert actual != (n+1)*predicted
        nxt = {key: -p for key, p in prev.items()}
        for (i, j), p in poly.items():
            for (a, b), q in trace.items():
                key = i+a, j+b
                nxt[key] = nxt.get(key, F(0)) + p*q
        prev, poly = poly, nxt
    print("SU(2) Haar norms through degree", bound, "at shift factor", z)


def mm(a, b):
    cols = list(zip(*b))
    return [[sum(x*y for x, y in zip(row, col)) for col in cols] for row in a]


def trpower(a, n):
    t = a
    while n > 1:
        assert n % 2 == 0
        t = mm(t, t)
        n //= 2
    return sum(row[i] for i, row in enumerate(t))


def compression(b):
    d = F(1, 2**50)
    r = (F(1), F(1, 3), d/8, d/16)
    a = [[x*int(i == j) for j in range(4)] for i, x in enumerate(r)]
    p = [[F(0)]*4 for _ in r]
    for i, z in enumerate((d/8, d/5)):
        c, s = (1-z*z)/(1+z*z), 2*z/(1+z*z)
        p[i][i], p[i+2][i+2] = c*c, s*s
        p[i+2][i] = p[i][i+2] = c*s
    assert mm(p, p) == p and mm(p, a) != mm(a, p)
    pa = mm(p, a)
    assert sum((x-y)**2 for row, row2 in zip(a, pa)
               for x, y in zip(row, row2)) < d*d
    compressed = mm(pa, p)
    top, next_ = (compressed[i][i]+compressed[i+2][i+2] for i in (0, 1))
    assert 1-d < top < 1 and 0 < next_ < top
    raw = trpower(compressed, b)
    assert raw == top**b+next_**b
    excess = trpower(a, b)-1
    earlier = sum(x**(b-1) for x in r[1:])
    assert excess-b*d*earlier <= raw-top**b <= excess
    normalized = raw/top**b-1
    assert 1-b*d*earlier/excess <= normalized/excess <= (1-d)**(-b)
    assert raw-1 < 0 < normalized  # omitted renormalization fails
    assert 0 < excess < F(1, 10**60)
    print("period", b, "excited heat below 10^-60,")
    print("relative bounds hold, old normalization rejected")


if __name__ == "__main__":
    for factor in (F(1), F(5, 4)):
        shifted(factor, 10)
    compression(128)
