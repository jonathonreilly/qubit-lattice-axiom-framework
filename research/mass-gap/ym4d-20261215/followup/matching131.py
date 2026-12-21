"""ER131. Exact finite path, pruning, and invisible-state controls."""
from fractions import Fraction as F
from itertools import product


def apply(P, f, B):
    return [sum((P[i][j] * f[j] for j in B), F(0)) if i in B else F(0)
            for i in range(len(P))]


def pair(pi, v, w):
    return sum(a*b*c for a, b, c in zip(pi, v, w))


def mark(pi, B):
    return [F(i in B) for i in range(len(pi))]


def total(pi, B):
    return sum(pi[i] for i in B)


def refresh_star(weights, rates):
    # Noncentral leaves return to the hub on losing their label.
    pi = [1-sum(weights), *weights]
    P = [[F(0) for _ in pi] for _ in pi]
    for i, r in enumerate(rates, 1):
        P[i][i], P[i][0] = r, 1-r
        P[0][i] = pi[i]*(1-r)/pi[0]
    P[0][0] = 1-sum(P[0])
    assert all(sum(row) == 1 and min(row) >= 0 for row in P)
    assert all(pi[i]*P[i][j] == pi[j]*P[j][i]
               for i, j in product(range(len(pi)), repeat=2))
    # Schur complement of positive diagonal leaf block after symmetrizing.
    assert P[0][0] >= sum(P[0][i]*P[i][0]/P[i][i]
                          for i in range(1, len(pi)))
    return pi, P


def path_mass(pi, P, A, n):
    x = mark(pi, A)
    v = x
    for _ in range(n):
        v = apply(P, v, A)
    return pair(pi, x, v)


def barrier(pi, P, A, lam, N):
    v = mark(pi, A)
    f = [F(0) for _ in pi]
    for _ in range(N):
        f = [x+y for x, y in zip(f, v)]
        v = [x/lam for x in apply(P, v, A)]
    Z = {i for i in A if v[i] > 1}
    B = A-Z
    Kf = apply(P, f, A)
    assert all(Kf[i] == lam*(f[i]-1+v[i]) for i in A)
    assert total(pi, Z) <= path_mass(pi, P, A, N)/lam**N
    assert all(apply(P, f, B)[i] <= lam*f[i] for i in B)
    for n in range(1, 9):
        retained = path_mass(pi, P, B, n)
        assert retained <= total(pi, B)*lam**n
        assert 0 <= path_mass(pi, P, A, n)-retained <= (n+1)*total(pi, Z)
    return Z


def hidden():
    r, h, lam = F(1, 2), F(999, 1000), F(3, 4)
    for M in (32, 512, 4096):
        p, b = F(1, M), F(1, M**3)
        pi, P = refresh_star([p, b], [r, h])
        A = {1, 2}
        assert barrier(pi, P, A, lam, 12) == {2}
        # Deliberately skip erasure. The full late norm exceeds the claim.
        witness = mark(pi, {2})
        assert pair(pi, witness, apply(P, witness, A)) > lam*b
        for n in (1, 2, 7, 80):
            z = path_mass(pi, P, A, n)/(p+b)
            assert z == (p*r**n+b*h**n)/(p+b)
            assert 0 < z-r**n <= b/(p+b)
        assert path_mass(pi, P, A, 81)/path_mass(pi, P, A, 80) > lam
    # Positive edge for a single bit, zero infimum over light species.
    for j in (1, 2, 8, 64):
        pi, P = refresh_star([F(1, 100)], [F(j, j+1)])
        assert path_mass(pi, P, {1}, 8)/pi[1] == F(j, j+1)**8
    assert F(64, 65) > F(99, 101)


def pruning():
    r, alpha, l = F(1, 2**36), F(1, 1024), F(1, 2)
    U, V = 64*r/(alpha**2*l), r*alpha*l/16
    p = r**3
    pi, P = refresh_star([p, p*r**3, p*r**3], [r, F(1, 2), V/2])
    A = {1, 2, 3}
    q = [F(0), F(7, 8), F(1), F(3, 4)]
    sq = apply(P, q, set(range(4)))
    assert pair(pi, sq, sq) <= 4*total(pi, A)*r*r
    assert pair(pi, q, sq) >= l*total(pi, A)*r
    H = {i for i in A if apply(P, mark(pi, A), A)[i] <= U}
    assert H == {1, 3}
    mid = path_mass(pi, P, H, 1)
    assert path_mass(pi, P, A, 1)-mid <= l*total(pi, A)*r/8
    while True:
        keep = {i for i in H if apply(P, mark(pi, H), H)[i] >= V}
        if keep == H:
            break
        H = keep
    assert H == {1}
    assert mid-path_mass(pi, P, H, 1) <= 2*V*total(pi, A)
    v = q
    for k in range(1, 65):
        v = apply(P, v, H)
        z = pair(pi, q, v)
        assert alpha**2*total(pi, H)*V**k <= z <= total(pi, H)*U**k
        assert z == pi[1]*q[1]**2*r**k


def irregular():
    # A nonconstant weight can work even if the maximal row sum fails.
    pi = [F(1, 3)]*3
    P = [[F(1, 2), F(1, 4), F(1, 4)],
         [F(1, 4), F(3, 4), F(0)],
         [F(1, 4), F(0), F(3, 4)]]
    A, lam = {0, 1}, F(15, 16)
    assert max(apply(P, mark(pi, A), A)) > lam
    assert barrier(pi, P, A, lam, 32) == set()


if __name__ == "__main__":
    hidden()
    pruning()
    irregular()
    print("ER131 exact barrier, hidden and light states, pruning and paths pass")
