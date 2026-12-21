"""MP142. Exact finite identities and controls, no continuum or Wilson test."""
from fractions import Fraction as F
from itertools import product
from math import comb, prod


def tr(A):
    return sum(row[i] for i, row in enumerate(A))


def adj(A):
    return list(zip(*A))


def mul(A, B):
    return [[sum(x*y for x, y in zip(row, col)) for col in adj(B)] for row in A]


def power(A, n):
    B = [[F(i == j) for i in range(len(A))] for j in range(len(A))]
    for _ in range(n):
        B = mul(A, B)
    return B


def diag(d):
    return [[x if i == j else F(0) for j in range(len(d))] for i, x in enumerate(d)]


def matrix_tests():
    # (5), including a noncommuting exterior and asymmetric insertion.
    r = [F(1), F(4, 5), F(2, 3)]
    R = diag(r)
    A = [[F(1), 2, 4], [-1, 3, 2], [2, -3, 2]]
    s, w = 40, 3
    K = mul(adj(A), A)
    for keep in product((0, 1), repeat=len(r)):
        P = diag(keep)
        lhs = tr(mul(mul(P, power(R, s-2*w)), K))**2
        rhs = tr(mul(P, power(R, s)))*tr(mul(power(R, s-4*w), power(K, 2)))
        assert lhs <= rhs
    # Integer placement identity and (15) with arbitrary signs in W.
    M = [[F(2), -3, 1], [-3, 1, 2], [1, 2, -2]]
    for k in (2, 4, 6, 8):
        s, w = 10*k, 4
        cell = mul(mul(power(R, 3), M), power(R, 3))
        assert tr(power(cell, k)) == tr(power(mul(M, power(R, 6)), k))
        z = tr(power(R, s))
        lhs = tr(mul(M, power(R, s-w)))**k
        assert lhs == tr(mul(cell, power(R, s-10)))**k
        assert lhs <= tr(power(cell, k))*z**(k-1)
    # Without self-adjointness, even the sign of the second moment can fail.
    skew = [[1, 3], [-3, 1]]
    assert tr(power(skew, 2))*2 < tr(skew)**2
    # Odd power does not bound the magnitude of a negative singleton.
    assert tr(power([[-1]], 3)) < abs(tr([[-1]]))**3


def differences():
    # Both orientations of the transition energy must be included.
    rs = [F(1), F(7, 8), F(1, 2)]
    K = [[1, -7, 3], [-2, 1, 4], [3, 5, -1]]
    def c(t):
        return sum(K[j][i]**2 * a**(24-t)*b**t
                   for i, a in enumerate(rs) for j, b in enumerate(rs))
    def diff(t, h):
        return c(t)-2*c(t+h)+c(t+2*h)
    for t in range(2, 10):
        for h in range(1, 5):
            pieces = [K[j][i]**2*a**(24-t)*b**t*(1-(b/a)**h)**2
                      for i, a in enumerate(rs) for j, b in enumerate(rs)]
            assert sum(pieces) == diff(t, h) > 0
            assert sum(pieces[0:3]) < sum(pieces)
            assert diff(t, h)**2 <= diff(t-1, h)*diff(t+1, h)
            assert diff(t, h) <= diff(t, h+1)
    # Cross-terms die when offsets separate, leaving this diagonal factor.
    shift = [1, -2, 1]
    mult = {k: sum(x*y for i, x in enumerate(shift)
                   for j, y in enumerate(shift) if j-i == k) for k in range(-2, 3)}
    assert list(mult.values()) == [1, -4, 6, -4, 1]
    assert sum(mult.values()) == 0 and mult[0]**3 == 216
    assert sum(shift[i]*shift[j] for i in range(3) for j in range(3)) == 0
    # The cyclic fourth difference kills the constant, retains positive modes.
    gram = [[mult.get((j-i+4) % 9 - 4, 0) for j in range(9)] for i in range(9)]
    spread = [[shift[(j-i) % 9] if (j-i) % 9 < 3 else 0 for j in range(9)]
              for i in range(9)]
    assert gram == mul(spread, adj(spread))
    assert all(sum(row) == 0 for row in gram)
    assert all(row[i] > 0 for i, row in enumerate(gram))


def counts():
    # Deleted transverse bins cost O(k^2/n). Test one axis.
    for n in (7, 10, 12):
        k = 3
        bad = sum(any((pos[i]-pos[j]) % n in (0, 1, n-1)
                      for i in range(k) for j in range(i))
                  for pos in product(range(n), repeat=k))
        assert 0 < bad <= 3*comb(k, 2)*n**(k-1)
    for D in (1, 20, 400):
        C, E = F(2), F(149, 100)
        k = 2*(int(D/(3-C*E))+1)
        assert 2*D + C*k*E < 3*k
        assert 2*D + C*k*F(3, 2) >= 3*k
    # Fock trace controls with exact splittings; C=1, physical time log L.
    for L in (8, 16, 32, 64):
        # At most L^3 modes of mass at least four.
        q = F(1, L**4)
        assert (1-q)**(L**3) >= 1-F(1, L)  # Bernoulli
        # Hidden static sign passes polynomial budget but fails the late test.
        assert 2/(1-F(1, L)) <= L
        assert (1-F(1, L**2))**L >= 1-F(1, L)
    # Any shell of d bosons of Boltzmann weight >= 1/2.
    for d in (6, 30, 90):
        finite_even = sum(comb(d, j) for j in range(0, d+1, 2))
        assert finite_even == 2**(d-1)
        even_fock = (F(2)**d + F(2, 3)**d)/2
        assert even_fock >= 2**(d-1)


def waits():
    for j in (4, 8, 16):
        eps = F(1, 2**(4*j))
        r = 1-F(1, 2**j)
        def f(n):
            return F(1, 2)**n + eps*r**n
        assert f(1)/f(0) < F(51, 100)
        assert f(8*j+1)/f(8*j) > F(9, 10)
        assert f(2)**2 <= f(1)*f(3)
    # Mixture of distinguishable static means, each phase itself factorizes.
    w = [F(1, 1024), F(1023, 1024)]
    means = [-1, 1]
    mean = sum(p*x for p, x in zip(w, means))
    assert sum(p*x*x for p, x in zip(w, means)) - mean**2 == 4*prod(w) > 0
    # Missing full support hides a bad phase from every mixture test.
    assert sum(p*x*x for p, x in zip((1, 0), (0, 1))) == 0


if __name__ == "__main__":
    matrix_tests()
    differences()
    counts()
    waits()
    print("MP142 exact controls passed: traces, signs, offsets, ranks, Bose counts and waits.")
