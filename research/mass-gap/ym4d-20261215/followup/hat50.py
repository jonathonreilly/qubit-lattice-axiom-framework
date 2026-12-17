"""HAT50 finite arithmetic and geometry checks. Python 3, standard library."""
from fractions import Fraction as F
from itertools import product


def weights(x, b):
    return (b - x, x)


def tensor(v, a, b):
    return (weights(v[0], b)[a[0]] * weights(v[1], b)[a[1]]
            * weights(v[2], b)[a[2]])


def weight_checks():
    corners = list(product((0, 1), repeat=3))
    count = 0
    for b in range(2, 8):
        for v in product(range(b + 1), repeat=3):
            assert sum(tensor(v, a, b) for a in corners) == b**3
            for axis in range(3):
                if v[axis] == b:
                    continue
                w = tuple(x + (j == axis) for j, x in enumerate(v))
                for a in corners:
                    other = [j for j in range(3) if j != axis]
                    j, k = other
                    sign = 1 if a[axis] else -1
                    target = sign * weights(v[j], b)[a[j]] * weights(v[k], b)[a[k]]
                    assert tensor(w, a, b) - tensor(v, a, b) == target
                count += 1
    # Cubic smoothstep on a single edge has a larger central step.
    cubic = lambda t: 3*t*t - 2*t*t*t
    step = cubic(F(1, 2)) - cubic(F(1, 4))
    assert step == F(11, 32) and step > F(1, 4)
    print("Linear edge identities", count, "cubic control", step, "> 1/4")


def grid_checks():
    count = 0
    for n in range(16, 193):
        for r in range(1, n//8 + 1):
            m = r * (n//r)
            y = [j*n//m for j in range(m + 1)]
            assert y[-1] == n and m >= 8*r
            assert all(b-a in (1, 2) for a, b in zip(y, y[1:]))
            assert all(y[j+r]-y[j] <= 2*r <= n//4 for j in range(0, m, r))
            count += 1
    print("Rounded grids", count)


def constants():
    p = F(5, 2)
    assert 32**5 * (1+32*p/(3-p))**2 <= 2**42
    assert 5*p + 21 + (p-1) <= 36 and 36*2/p + 1 <= 32
    assert 8*2*2*4 <= 2**7
    assert 12**3 < 64**2
    assert 64*64*3 <= 2**14 and 64*64*9*8 <= 2**19
    assert 2**36 * (2**19 + 2**8) <= 2**56
    assert 2**36 * 2**14 <= 2**56
    assert 18 + 12 + 2**16 * (2**10 + 12) <= 2**30
    assert 2**16 * 2**7 <= 2**30
    assert p - F(56, 224) == F(9, 4)
    assert p - F(56, 112) == 2  # Losing the strict power makes the sum critical.
    print("Power", p - F(56, 224), "smaller dilation control", p - F(56, 112))


def sums():
    # Divide the higher-moment inequality by r_i^2. The contraction is
    # 2^(-56). The square-root error left by the terminal term is 2^(-28).
    b = 2**224
    q = F(2**56, 2**112)
    assert q == F(1, 2**56)
    count = 0
    for k in (0, 1, 3, 8, 32):
        for s0 in (1, 3, b, b**2 + 1):
            def t(i):
                return F(1, min(b**i, s0))
            m = F(1)
            for i in reversed(range(k)):
                m = q*m + t(i)
                assert m <= q**(k-i) + t(i)/(1-q)
            assert sum(F(1, 2**(28*j)) for j in range(k+1)) <= F(2**28, 2**28-1)
            count += 1
    print("Rescaled recurrence tests", count)


if __name__ == "__main__":
    weight_checks()
    grid_checks()
    constants()
    sums()
