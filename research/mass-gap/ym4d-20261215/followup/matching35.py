"""Exact small controls for MC35. No Wilson sampling or spectral extrapolation."""
from fractions import Fraction as Q
from itertools import product


def transpose(a):
    return tuple(zip(*a))


def multiply(*arrays):
    acc = arrays[0]
    for a in arrays[1:]:
        acc = tuple(tuple(sum(x*y for x, y in zip(row, col))
                          for col in transpose(a)) for row in acc)
    return acc


def trace(a):
    return sum(row[i] for i, row in enumerate(a))


def diagonal(*d):
    return tuple(tuple(x if i == j else Q(0) for j in range(len(d)))
                 for i, x in enumerate(d))


def test_two_legs():
    # Work in the transfer eigenbasis, including a zero eigenvalue.
    eig = (Q(1), Q(2, 3), Q(0))
    def power(k):
        return diagonal(*(x**k for x in eig))

    a = tuple(tuple(Q(x, 12) for x in row)
              for row in ((5, -2, 1), (3, 4, 1), (2, 0, 0)))
    b = transpose(a)
    n, w, s = 32, 3, 5
    h = (n-2*w-2*s)//2
    z = trace(power(n))
    v = multiply(a, power(h))
    target = trace(multiply(transpose(a), power(s), a, power(n-2*w-s))) / z
    both = sum(v[i][j]**2 * (eig[i]*eig[j])**s
               for i, j in product(range(3), repeat=2)) / z
    assert target == both
    wrong = sum(v[i][j]**2 * eig[i]**s
                for i, j in product(range(3), repeat=2)) / z
    assert wrong != target
    gram = trace(multiply(transpose(v), b, power(h))) / z
    short = trace(multiply(transpose(a), b, power(n-2*w-2*s)))
    assert gram == short / z and gram != short / trace(power(n-2*s))
    assert a[0][0]**2 < trace(multiply(transpose(a), a, power(n-2*w)))
    print("both-leg correlation", target, "omitting right leg", wrong)


def test_boundary():
    # Mixture of two stationary +/- chains, with frozen label z.
    p = Q(3, 5)
    for b in (1, 6, 12):
        mean_square = second = remainder = Q(0)
        for weight, mean, r in ((p, Q(-1, 2), Q(1, 3)),
                                (1-p, Q(1, 3), Q(2, 3))):
            # Explicit transition over b steps from each fixed boundary bit.
            for x in (-1, 1):
                px = (1+x*mean)/2
                p_plus = (1+mean)/2*(1-r**b) + (x == 1)*r**b
                mean_square += weight * px * (2*p_plus-1)**2
            second += weight * mean**2
            remainder += weight * (1-mean**2) * r**(2*b)
        assert mean_square == second + remainder
        assert second > (p*Q(-1, 2)+(1-p)*Q(1, 3))**2
    print("phase second moment", second, "positive remainder at b=12", remainder)


def test_exchange():
    # Discrete paired momenta with rational decay, both Wick contractions.
    modes = ((Q(1, 3), Q(1, 2), -1), (Q(2, 3), Q(1, 3), 1))
    direct = Q(0)
    for s, t in product((0, 1), repeat=2):
        c = sum(p*r**(s+t) for p, r, _ in modes)
        d = sum(p*z*r**(s+t) for p, r, z in modes)
        direct += (-1)**(s+t)*(c*c+d*d)
    terms = [(p*q*(1-r*u)**2, z*y)
             for (p, r, z), (q, u, y) in product(modes, repeat=2)]
    assert direct == sum(x*(1+sgn) for x, sgn in terms) > 0
    assert direct != sum(x for x, _ in terms)
    print("filtered Wick sum", direct, "without exchange", sum(x for x, _ in terms))


if __name__ == "__main__":
    test_two_legs()
    test_boundary()
    test_exchange()
