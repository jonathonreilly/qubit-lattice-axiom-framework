"""Finite rational diagnostics for RT218.  Run python3 -I tensor218.py."""
from fractions import Fraction as Q
from itertools import permutations, product


def matmul(a, b):
    return [[sum(x * y for x, y in zip(row, col))
             for col in zip(*b)] for row in a]


def apply(a, v):
    return [sum(x * y for x, y in zip(row, v)) for row in a]


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def transpose(a):
    return list(zip(*a))


def tensor(a, b):
    return [[x * y for x in r for y in t] for r in a for t in b]


def intertwining():
    # A symmetric positive Markov kernel and a real non-self-adjoint B.
    p = [[Q(3, 4), Q(1, 4)], [Q(1, 4), Q(3, 4)]]
    inv = [[Q(3, 2), -Q(1, 2)], [-Q(1, 2), Q(3, 2)]]
    ident = [[1, 0], [0, 1]]
    f = [[1, 0], [0, 0]]
    b = matmul(matmul(p, f), inv)
    assert b != transpose(b) and matmul(b, p) == matmul(p, f)
    T, T_inv = tensor(p, p), tensor(inv, inv)
    left, right = tensor(b, ident), tensor(ident, b)
    omega = [Q(1, 2)] * 4
    first = dot(apply(left, omega), apply(T_inv, apply(right, omega)))
    second = dot(apply(transpose(right), omega),
                 apply(T, apply(transpose(left), omega)))
    assert first == second
    # The disjointness condition has teeth at the identical site.
    assert dot(apply(left, omega), apply(T_inv, apply(left, omega))) != dot(
        apply(transpose(left), omega), apply(T, apply(transpose(left), omega)))


def refresh(n, r):
    return [[(1 - r)/n + (r if i == j else 0) for j in range(n)]
            for i in range(n)]


def orbit_cut():
    # A free translation action on two orbits, with correlated refresh flags.
    n = 4
    size = 2*n
    a = tensor(refresh(2, Q(1, 3)), refresh(n, Q(3, 4)))
    c = tensor(refresh(2, Q(1)), refresh(n, Q(0)))
    p = [[(3*x+y)/4 for x, y in zip(r, t)] for r, t in zip(a, c)]
    b, B = 2, 10
    T = [refresh(size, Q(1))]
    for _ in range(B+b):
        T.append(matmul(T[-1], p))

    def shift(i, g):
        return i - i % n + (i+g) % n

    def pair(g, i, j):
        return T[b][i][j] * T[B][j][shift(i, g)]

    def projected(t):
        return sum(T[t][j][shift(j, g)] for j in range(size)
                   for g in range(n))/n

    joint = [[sum(pair(g, i, j) for g in range(n))/n
              for j in range(size)] for i in range(size)]
    z = sum(map(sum, joint))
    assert z == projected(B+b) != projected(B)
    # Uniformly choosing the closing shift and then normalizing is wrong.
    masses = [sum(pair(g, i, j) for i in range(size) for j in range(size))
              for g in range(n)]
    wrong = sum(pair(g, 0, 0)/masses[g] for g in range(n))/n
    assert wrong != joint[0][0]/z
    cuts = []
    for k in range(1, n):
        # Every possible preimage of a half-open semicircle on each orbit.
        for offsets in product(range(n), repeat=2):
            A = [i for i in range(size)
                 if (k*i+offsets[i//n]) % n < n//2]
            assert len(A) == size//2
            stat = sum(T[b][i][j]/size for i in A
                       for j in range(size) if j not in A)
            cut = sum(joint[i][j]/z for i in A
                      for j in range(size) if j not in A)
            assert abs(stat-cut) <= 2*(projected(B)-1)
            cuts.append(cut)
    eta = min(cuts) - 2*(projected(B)-1)
    # From tensor refresh eigenvalues, centered neutral ratio 1/2,
    # leading charged ratio 9/16 and mixed ratio 3/16.
    assert 0 < 4*(1-Q(1, 2)**b)*eta**2 <= 1-Q(9, 16)**b
    assert eta > 0


def slab_permutation():
    # Two two-bit slabs and a two-bit remainder. The remainder is deliberately
    # inhomogeneous, and closure can split both residual pairs.
    m = [[3, 1, 2, 0], [1, 5, 1, 2], [0, 1, 3, 2], [2, 0, 1, 4]]
    n = [[2, 1, 0, 3], [1, 8, 2, 2], [3, 1, 3, 1], [1, 1, 1, 6]]
    A, E = matmul(m, transpose(m)), matmul(n, transpose(n))
    A2 = matmul(A, A)
    bound = sum(A2[i][i] for i in range(4))*sum(E[i][i] for i in range(4))

    def permute(x, u, perm):
        digits = (x//2, x % 2, u//2, u % 2)
        i, j, k, l = [digits[r] for r in perm]
        return 2*i+j, 2*k+l

    strict = False
    for perm in permutations(range(4)):
        direct = 0
        for x, y, u in product(range(4), repeat=3):
            z, v = permute(x, u, perm)
            direct += A[x][y]*A[y][z]*E[u][v]
        reduced = 0
        for x, u in product(range(4), repeat=2):
            z, v = permute(x, u, perm)
            reduced += A2[x][z]*E[u][v]
        assert direct == reduced <= bound
        strict |= reduced < bound
    assert strict


if __name__ == '__main__':
    intertwining()
    orbit_cut()
    slab_permutation()
    print('RT218 rational disjointness, closing, cut and partial contraction tests passed')
