"""Exact noisy pair diagnostics and conditional variational test for FM130."""
from fractions import Fraction as Q
from itertools import product
from math import comb, isclose, log, sqrt


def close(x, y):
    assert isclose(x, y, rel_tol=1e-10, abs_tol=2e-13), (x, y)


def flips(k, d):
    return Q(15**(k-d), 16**k)


def distance(x, y):
    return (x ^ y).bit_count()


def run(n, s):
    # First payload readings. Integrate out the flag and every repeat.
    alphabet = range(2**n)
    pi = Q(1, s+1)
    chan = [[flips(n, distance(x, z)) for z in alphabet] for x in alphabet]
    F = {}
    for x, y in product(alphabet, repeat=2):
        same = sum(chan[x][z]*chan[y][z] for z in alphabet)/2**n
        F[x, y] = (1-pi)*chan[x][0]*chan[y][0] + pi*same
    M = {x: sum(F[x, j] for j in alphabet) for x in alphabet}
    assert sum(M.values()) == 1
    D = {(x, y): M[x]*M[y] for x, y in F}
    A = [x for x in alphabet if 2*n <= 5*x.bit_count() <= 3*n]
    far = sum(F[x, y] for x, y in F if 4*distance(x, y) > n)
    assert far == sum(comb(n, k)*Q(30, 256)**k*Q(226, 256)**(n-k)
                      for k in range(n+1) if 4*k > n)
    # A coupled noise defect makes every mismatch zero.
    assert far > 0
    in_A = sum(M[x] for x in A)
    expected = sum(comb(n, j)*((1-pi)*flips(n, j)+pi/2**n)
                   for j in range(n+1) if 2*n <= 5*j <= 3*n)
    assert in_A == expected
    near = sum(D[x, y] for x in A for y in alphabet if 4*distance(x, y) <= n)
    fair = Q(sum(comb(n, j) for j in range(n//4+1)), 2**n)
    alt = Q(0)
    for x in A:
        k = x.bit_count()
        vacuum = sum(comb(k, i)*comb(n-k, j)*flips(n, k-i+j)
                     for i in range(k+1) for j in range(n-k+1) if 4*(i+j) <= n)
        alt += M[x]*((1-pi)*vacuum + pi*fair)
    assert alt == near
    assert near != sum(F[x, y] for x in A for y in alphabet
                       if 4*distance(x, y) <= n)

    roots = {k: sqrt(F[k]*D[k]) for k in F}
    rows = {x: sum(roots[x, y] for y in alphabet) for x in alphabet}
    free = {k: w/sum(roots.values()) for k, w in roots.items()}
    fixed = {(x, y): w*float(M[x])/rows[x] for (x, y), w in roots.items()}

    def cost(T):
        return sum(t*(log(t/float(F[k]))+log(t/float(D[k])))
                   for k, t in T.items())

    for x in alphabet:
        close(sum(fixed[x, y] for y in alphabet), float(M[x]))
    close(cost(fixed), -2*sum(float(M[x])*log(rows[x]/float(M[x]))
                              for x in alphabet))
    close(cost(free), -2*log(sum(roots.values())))
    assert cost(fixed) > cost(free)+1e-7
    vacuum_pair = {(x, y): float(chan[x][0]*chan[y][0]) for x, y in F}
    assert cost(vacuum_pair) <= -3*log(1-float(pi))+1e-12


if __name__ == "__main__":
    assert __debug__
    for case in [(4, 2), (5, 3)]:
        run(*case)
    print("FM130: two exact noisy payloads, mismatch and selection laws, "
          "fixed and free marginal costs passed.")
