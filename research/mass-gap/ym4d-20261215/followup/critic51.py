"""Finite algebra for CV51. Python 3, no simulation, standard library only."""
from fractions import Fraction as F
from itertools import product
from math import log


def matmul(A, B):
    return [[sum(x*y for x, y in zip(row, col)) for col in zip(*B)] for row in A]


def power(A, n):
    B = [[F(1), F(0)], [F(0), F(1)]]
    for _ in range(n):
        B = matmul(B, A)
    return B


def weight(path, W):
    p = F(1)
    for x, y in zip(path, path[1:]):
        p *= W[x][y]
    return p


def check():
    R = [[F(7, 8), F(1, 8)], [F(1, 4), F(3, 4)]]
    pi = [F(2, 3), F(1, 3)]
    n, M, q = 6, 5, 3
    Z = lambda i: sum(power(R, i)[j][j] for j in (0, 1))
    d2 = [power(R, 2*n)[j][j]/pi[j] for j in (0, 1)]
    assert d2[0] != d2[1]
    assert pi[0]*R[0][1] == pi[1]*R[1][0]
    sigma = [[F(0) for _ in range(2)] for _ in range(2)]
    total = F(0)
    marked = F(0)
    for path in product((0, 1), repeat=2*n):
        mass = weight(path + path[:1], R)
        total += mass
        arc = list(zip(path[:M], path[1:M+1]))
        if sum(x != y for x, y in arc) == q:
            marked += mass
            for i, j in arc:
                sigma[i][j] += mass/(2*M)
                sigma[j][i] += mass/(2*M)
    assert total == Z(2*n)
    sigma = [[x/marked for x in row] for row in sigma]
    rho = list(map(sum, sigma))
    W = [[x/r for x in row] for row, r in zip(sigma, rho)]
    prob = marked/total
    p = sigma[0][1]+sigma[1][0]
    assert sigma[0][1] == sigma[1][0] and p == F(q, M)
    assert all(rho[i] <= pi[i]*d2[i]/(prob*Z(2*n)) for i in (0, 1))
    entropy = sum(float(sigma[i][j])*log(W[i][j]/R[i][j])
                  for i, j in product((0, 1), repeat=2))
    assert M*entropy < -log(prob)+log(Z(n))
    print("circle event", prob, "hit fraction", p, "auxiliary row", rho[0])
    print("transition charge and allowance (rounded)",
          round(M*entropy, 7), round(-log(prob)+log(Z(n)), 7))

    # The high blocks flip the bit. Two successive high-to-high times
    # after an initial hit are geometric with opposite starting states.
    a, b = W[0][1], W[1][0]
    mean_length = 1 + 1/a + 1/b
    assert mean_length == 1 + 2/p
    # Across a waiting time there is variation 4 if the hits are
    # consecutive, otherwise 2. Compare to the stationary edge sum.
    odd = even = cross = folded = F(0)
    for i, j, k in product((0, 1), repeat=3):
        mass = sigma[i][j]*W[j][k]
        x, y = j-i, k-j
        odd += mass*(x-y)**2
        even += mass*(abs(x)-abs(y))**2
        cross += mass*x*y
        folded += mass*abs(x*y)
    assert 2*odd/p == 4+2*(a+b)
    assert cross < 0 < folded and even < 2*p <= odd
    print("mean length and odd variation at third hit", mean_length, 2*odd/p)
    print("folded variation below required lower bound", 2*even/p, "<", 4)

    def hit_path(t):
        hits = [x != y for x, y in zip(t, t[1:])]
        if not hits[0] or not hits[-1] or sum(hits) != 3:
            return F(0)
        return rho[t[0]]*weight(t, W)/p

    paths = 0
    for steps in range(3, 10):
        for t in product((0, 1), repeat=steps+1):
            mass = hit_path(t)
            if mass:
                paths += 1
                assert mass == hit_path(t[::-1])
                # Independently sum geometric-wait path probabilities.
                r = next(j for j in range(1, steps) if t[j] != t[j+1])
                s = steps-1-r
                x, y = t[:2]
                assert mass == W[y][y]**(r-1)*W[y][x]*W[x][x]**(s-1)*W[x][y]/2
    # Omitting the last hit in the stopping record breaks reversal.
    def dropped(t):
        return hit_path(t+(1-t[-1],))
    t = (0, 1, 0, 0)
    assert dropped(t) > 0 and dropped(t[::-1]) == 0
    print("reversal comparisons", paths, "missing-last-hit control", dropped(t), 0)


if __name__ == "__main__":
    check()
