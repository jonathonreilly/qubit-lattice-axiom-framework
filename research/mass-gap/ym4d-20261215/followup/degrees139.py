"""WD139. Symbolic finite controls only. No Wilson asymptotics are inferred."""

from fractions import Fraction as F
from itertools import product
from math import comb, prod


def multiply(a, b):
    c = [F(0)] * (len(a) + len(b) - 1)
    for j, x in enumerate(a):
        for k, y in enumerate(b):
            c[j + k] += x * y
    return c


def radial(k, order):
    # Evaluate h_k((1+t)x) with h_k(x)=1, then apply (4).
    power = [F(1)]
    result = [F(0)] * (2 * order + 1)
    factor = F(1)
    for j in range(order + 1):
        for r, v in enumerate(power):
            result[r] += factor * v
        factor *= F(k + 2 * j, 2 * j + 2)
        power = multiply(power, [0, -2, -1])
    return multiply(result, [comb(k, i) for i in range(k + 1)])


def normal_moment(n):
    return 0 if n % 2 else prod(range(1, n, 2))


def circular_moment(n, variance_ratio):
    # Independent real normals of respective variances 1 and variance_ratio.
    return sum(comb(n, j) * (-variance_ratio) ** (j // 2)
               * normal_moment(n - j) * normal_moment(j)
               for j in range(0, n + 1, 2))


def check_extension():
    for k in range(1, 10):
        for order in range(1, 9):
            a = radial(k, order)
            assert a[:order + 1] == [1] + [0] * order
            assert a[order + 1] != 0
            assert radial(k, order - 1)[order] != 0
    assert circular_moment(0, 1) == 1
    assert all(circular_moment(n, 1) == 0 for n in range(1, 33))
    assert circular_moment(2, F(3, 2)) != 0
    # Stereographic substitution followed by radial normalization on S^3.
    for u in product((F(-1, 2), F(0), F(2, 3)), repeat=3):
        r = sum(x*x for x in u)
        y = [(1-r)/(1+r)] + [2*x/(1+r) for x in u]
        assert sum(t*t for t in y) == 1
        assert tuple(t/(1+y[0]) for t in y[1:]) == u


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def project(a, basis):
    return [sum(F(dot(a, b)*b[j], dot(b, b)) for b in basis)
            for j in range(len(a))]


def check_shell():
    x = [-3, -1, 1, 3]
    basis = [[1]*4, x]
    assert dot(*basis) == 0
    f = [F(7), F(-9), F(2), F(1, 3)]
    # An exterior-dependent square root q in the trial subspace.
    for b in (F(1), F(-1), F(1, 2)):
        q = [4+b*t for t in x]
        w = [v*v for v in q]
        h = project([v*y for v, y in zip(q, f)], basis)
        p = [u/v for u, v in zip(h, q)]
        assert dot(w, p) == dot(w, f)
        assert dot(w, [z*z for z in p]) <= dot(w, [z*z for z in f])
        assert dot(w, h) != dot(w, f)  # Dropped exterior factor.
        # A square root outside the projection range exercises (2).
        q2 = [t*t+1 for t in x]
        inp = [v*y for v, y in zip(q2, f)]
        err = [v-y for v, y in zip(q2, project(q2, basis))]
        diff = dot(q2, inp)-dot(q2, project(inp, basis))
        assert diff != 0
        assert diff == dot(err, inp)
        assert diff**2 <= dot(inp, inp)*dot(err, err)


def check_degrees():
    # Compare the diagonal product cost with a total-degree bound.
    for beta in (2, 5, 13):
        for multi in product(range(5), repeat=4):
            d = sum(multi)
            cost = prod((2*(1+F(n, beta)))**n for n in multi)
            assert cost <= (2*(1+F(d, beta)))**d
    # With a fixed nonempty support of k coordinates, sum the degree
    # weights within that support only. No choice of the k links is paid.
    for k in range(1, 5):
        sums = [sum(1 for ns in product(range(1, d+1), repeat=k)
                    if sum(ns) == d) for d in range(k, 10)]
        assert sum(F(count, 2**d) for d, count in enumerate(sums, k)) <= 1
        assert sums == [comb(d-1, k-1) for d in range(k, 10)]


def check_contact():
    # All exterior links identity. The signed reading becomes
    # -3x + b(1-x^2) under exp(bx) with b=6 beta and x a Haar S^3 coordinate.
    # Haar moments from the semicircle density, via the beta integral.
    def moment(j):
        if j % 2:
            return 0
        k = j // 2
        return F(comb(2*k, k), (k+1)*4**k)

    assert moment(1) == 0 and moment(2) > 0
    for j in range(1, 40):
        # j! times the Taylor coefficient of the unnormalized integral
        incidence = j * (moment(j-1) - moment(j+1))
        assert incidence - 3*moment(j+1) == 0
        if j % 2:
            assert incidence - 2*moment(j+1) != 0  # Wrong sphere dimension


def check_delay():
    for j in (1, 2, 11, 79):
        for p in (F(1, 31), F(1, 2), F(1, 2**80)):
            r, s = F(1, 2), F(15, 16)
            gram = (1-p)*r**(2*j) + p*s**(2*j)
            assert gram >= ((1-p)*r+p*s)**(2*j)
            # Best constant subtraction removes only the vacuum weight.
            for a in (F(-1), F(0), F(1, 7)):
                assert gram+a*a >= gram
    for m in (4, 32, 512, 4096):
        slow = 1 - F(1, m*m)
        assert slow**m >= 1-F(1, m)
        assert slow**(2*m+1) / slow**(2*m) == slow
    assert (F(15, 16) / F(1, 2))**(2*79) > 2**80


if __name__ == "__main__":
    check_extension()
    check_shell()
    check_degrees()
    check_contact()
    check_delay()
    print("WD139 exact controls: shell projection, radial jets, Gaussian correction, "
          "degree weights, delayed and hidden directions")

