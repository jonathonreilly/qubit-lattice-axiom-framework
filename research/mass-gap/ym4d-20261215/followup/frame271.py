"""RF271. Exact controls for finite contractions, shared masks and Haar averaging.
Run python3 frame271.py. No Wilson-limit assertion.
"""
from fractions import Fraction as Q
from itertools import product
from math import comb


def matrices():
    # Hilbert space (scalar + real vector)^2. Two invariant rays.
    basis = list(product(range(4), repeat=2))
    p, q, t = Q(2, 5), Q(1, 5), Q(1, 9)
    assert p + 3*q == 1 and p*q > t*t

    def density(i, j):
        if i[0] != i[1] or j[0] != j[1]:
            return Q()
        if i[0] == 0 and j[0] == 0:
            return p
        if i[0] and j[0]:
            return q
        return t

    def run(x, y):
        assert x*x + y*y == 1
        g = [[1, 0, 0, 0], [0, x, -y, 0], [0, y, x, 0], [0, 0, 0, 1]]

        def rotate(i, j, slot):
            return g[i[slot]][j[slot]] * (i[1-slot] == j[1-slot])

        def swap(i, j, slot):
            a, b = list(i), list(j)
            a[slot], b[slot] = b[slot], a[slot]
            return tuple(a), tuple(b)

        # Literal S_A (U(g) tensor I) S_A or S_A (U(g) tensor I) S_B.
        def measured(right):
            out = Q()
            for i, j in product(basis, repeat=2):
                a, b = swap(i, j, right)
                for l in basis:
                    w = g[l[0]][a[0]] * g[l[1]][a[1]]
                    if w:
                        c, d = swap(l, b, 0)
                        out += density(i, c) * density(j, d) * w
            return out

        D = sum(density(i, j)*rotate(j, i, 0) for i, j in product(basis, repeat=2))
        entries = [(i, j, density(i, j)) for i, j in product(basis, repeat=2)
                   if density(i, j)]
        T = sum(w*v*rotate(j, a, 0)*rotate(i, b, 0)
                for i, j, w in entries for a, b, v in entries)
        assert measured(0) == D*D and measured(1) == T
        return D*D, T

    _, P = run(1, 0)
    assert P == p*p + 9*q*q + 6*t*t and P != (p*p+9*q*q)
    D, T = run(Q(3, 5), Q(4, 5))
    assert D != T and T != P*D
    return P


def mean_power(n):
    # Mean of ((1+2 cos(2 theta))/3)^(2n) by SU(2) Haar.
    # Constant Fourier term minus the coefficient of the first positive mode.
    def coefficient(m):
        return sum(comb(2*n, 2*i+m)*comb(2*i+m, i)
                   for i in range((2*n-m)//2+1))
    return Q(coefficient(0)-coefficient(1), 3**(2*n))


def check_haar():
    assert mean_power(1) == Q(1, 9)
    for v in (1, 3, 7, 16):
        for k in (2, 4, 8, 16):
            joint = mean_power(v*k)
            assert joint > mean_power(v)**k
            ratio = mean_power(v*(k+1))/joint
            assert 0 <= 1-ratio <= Q(2, k)
            # A separate slow sign has the same angular profile.
            for rM in (Q(1, 100), Q(99, 100), Q(1)):
                factor = (1+rM*rM)/(1+rM)**2
                assert factor*ratio <= factor
                if rM >= Q(99, 100):
                    assert factor*ratio < Q(41, 50)
                elif k == 16:
                    assert factor*(1-Q(2, k)) > Q(41, 50)
                    assert factor*ratio > Q(41, 50)


def check_amplification():
    for h in range(1, 9):
        for x in (Q(3, 5), Q(-7, 25), Q(-1), Q(1)):
            # x = cos(2 theta), Chebyshev evaluates cos(2d theta).
            pol = [1, x]
            for _ in range(2, h+1):
                pol.append(2*x*pol[-1]-pol[-2])
            avg = sum(comb(h, i)*comb(h, j)*pol[abs(i-j)]
                      for i, j in product(range(h+1), repeat=2))/Q(4**h)
            assert avg == ((1+x)/2)**h
            if x != 1:
                assert avg != pol[0]  # reusing identical masks loses the test


if __name__ == "__main__":
    print("two-copy purity", matrices())
    check_amplification()
    check_haar()
    print("independent mask rotations and common Haar projection compared")
