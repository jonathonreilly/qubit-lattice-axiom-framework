"""Finite exact controls for GS135. Standard library only, assertions enabled."""
from fractions import Fraction as Q
from itertools import product
from math import lcm, prod


def transpose(A):
    return tuple(zip(*A))


def matrix_product(A, B):
    Bt = transpose(B)
    return [[sum(x*y for x, y in zip(row, col)) for col in Bt] for row in A]


def identity(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def conditional_step(weights):
    # Carry a single denominator for an entire vector of conditional means.
    sums = [sum(row) for row in weights]
    den = lcm(*sums)
    mul = [den // s for s in sums]
    def apply(vec):
        return [m*sum(x*y for x, y in zip(row, vec)) for row, m in zip(weights, mul)]
    return den, apply


def ring():
    # Length 16. A noisy prefix bit at time zero has likelihoods (2/5,4/5).
    # The other copies of that bit are marginalized. Current gate is spin 0.
    states = list(product(range(2), repeat=8))
    T = [[4, 1], [1, 2]]
    weights = [[(2 + 2*e[0])*prod(T[e[j-1]][o[j-1]]*T[o[j-1]][e[j]]
                                      for j in range(8)) for o in states]
               for e in states]
    de, to_even = conditional_step(weights)
    do, to_odd = conditional_step(transpose(weights))
    w = [sum(row) for row in weights]
    Z = sum(w)
    A = identity(2)
    for _ in range(8):
        A = matrix_product(A, T)
    # Independent antipodal formula. The omitted 1/5 cancels.
    joint = [[(2+2*u)*A[u][x]**2 for x in range(2)] for u in range(2)]
    assert sum(map(sum, joint)) == Z
    for u in (0, 1):
        h = Q(sum(joint[u]), Z)
        px = [Q(sum(row), Z) for row in transpose(joint)]
        f = [Q(y, Z*p) for y, p in zip(joint[u], px)]
        chi = sum(p*(q/h-1)**2 for q, p in zip(f, px))
        tri = sum(p*(q-h)**2/(2*h*(q+h)) for q, p in zip(f, px))
        numerator, den = [int(s[0] == u) for s in states], 1
        diag, left = [], []
        for t in range(19):
            diag.append(Q(sum(r*a for r, a, s in zip(w, numerator, states)
                                 if s[0] == u), den*Z*h*h)-1)
            left.append([Q(sum(r*a for r, a, s in zip(w, numerator, states)
                               if s[4] == x), den*Z*px[x]) for x in (0, 1)])
            if t < 18:
                numerator = to_even(to_odd(numerator))
                den *= do*de
        assert all(x == f for x in left[:4])
        assert left[5] != f                       # overrun the propagation radius
        assert left[0][0] != h                     # a nonzero signed change
        assert all(x >= y >= 0 for x, y in zip(diag, diag[1:]))
        # b=1, L=3. P=x*(4x-1)^2/9 and A=x*(1+...+x^8)/9.
        P = [Q(i, 9) for i in (0, 1, -8, 16)]
        assert sum(P) == 1
        assert sum(abs(a)*r[0] for a, r in zip(P, left)) != f[0]
        norm2 = sum(a*b*diag[i+j] for i, a in enumerate(P)
                    for j, b in enumerate(P))
        ret = sum(diag[2+j+k] for j in range(9) for k in range(9))/81
        # 1/(1-exp(-1)) < 8/5 follows by summing e through degree four.
        assert 0 < 2*tri <= chi <= norm2 <= Q(64,25)*ret
        assert tri <= min(1, Q(32,25)*ret)
        assert diag[1] != (diag[1]+1)*h-1          # omit the return denominator


def compression():
    # Noncommuting rank-one deletions in a symmetric positive contraction.
    F = [[Q(x, 8) for x in row] for row in
         ([2, 1, 1, 0], [0, 3, 0, 1], [1, 0, 2, 1], [1, 0, 0, 2])]
    B = matrix_product(F, transpose(F))
    assert max(map(sum, B)) < 1
    order = [2, 0, 3, 1]
    B = [[B[i][j] for j in order] for i in order]
    def data(B):
        C = identity(len(B))
        diagonal, traces = [], []
        for _ in range(19):
            diagonal.append(C[0][0] if C else Q(0))
            traces.append(sum(row[i] for i, row in enumerate(C)))
            C = matrix_product(C, B)
        return diagonal, traces
    total = [Q(0)]*19
    _, first = data(B)
    for _ in order:
        a, tr = data(B)
        B = [row[1:] for row in B[1:]]
        _, sub = data(B)
        d = [p-q for p, q in zip(tr, sub)]
        assert all(0 <= x <= 1 for x in d)
        # Derivative of the proposed determinant ratio and its exponential.
        for j in range(1, 19):
            assert j*a[j] == sum(d[k]*a[j-k] for k in range(1, j+1))
            total[j] += d[j]
        assert 2*a[2] != sum(k*d[k]*a[2-k] for k in (1,2))  # omit /j
        assert sum(d[1:])**2 <= 2*sum(j*x for j, x in enumerate(d))
    assert first[1:] == total[1:]


def bad_bridge():
    q = 11
    lines = [(1, x, y) for x in range(q) for y in range(q)]
    lines += [(0, 1, y) for y in range(q)] + [(0, 0, 1)]
    A = [[int(sum(i*j for i, j in zip(x, y)) % q == 0) for y in lines]
         for x in lines]
    n = len(A)
    assert n == q*q+q+1
    assert all(sum(row) == q+1 for row in A)
    assert matrix_product(A, A) == [[1+q*(i == j) for j in range(n)]
                                    for i in range(n)]
    d = 4
    den = q*n*(q+1+d)
    R = [[(q-1)*n*(A[i][j]+d*(i == j))+(q+1+d) for j in range(n)]
         for i in range(n)]
    assert all(sum(row) == den for row in R)
    i, j = next((i,j) for i in range(n) for j in range(n)
                if i != j and not A[i][j])
    assert sum(a*b for a, b in zip(A[i], A[j])) == 1
    def max_conditional(A):
        wt = [a*b for a, b in zip(A[i], A[j])]
        return Q(max(wt), sum(wt))
    R2 = matrix_product(R,R)
    R5 = matrix_product(R2, matrix_product(R2,R))
    assert max_conditional(R) > Q(1,2)
    assert max_conditional(R5) < Q(2,n)
    assert max_conditional(R) > 20*max_conditional(R5)


if __name__ == '__main__':
    assert __debug__
    ring()
    compression()
    bad_bridge()
    print('GS135 finite ring, pin compression and projective bridges verified')
