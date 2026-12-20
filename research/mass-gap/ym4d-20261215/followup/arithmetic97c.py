"""AT97c. Deterministic finite checks. No Wilson sampler or asymptotic test."""
from fractions import Fraction as F
from itertools import product
from math import comb, log


def four_rows(r):
    # Two-state PSD transfer. Half-circle K=R^3 has nonconstant eigenvalue r^3.
    K = [[(1 + (1 if i == j else -1) * r**3) / 2 for i in range(2)]
         for j in range(2)]
    P, Q, U = [], [], []
    for a, b, c, d in product(range(2), repeat=4):
        old = K[a][b] * K[c][d]
        new = K[b][c] * K[d][a]
        P.append(old * old)
        Q.append(new * new)
        U.append(old * new)
    affinity = sum(U) / sum(P)
    assert sum(P) == sum(Q) == (1 + r**6)**2
    assert sum(U) == 1 + r**12
    P, Q, U = [[z / sum(w) for z in w] for w in (P, Q, U)]
    assert all((affinity*u)**2 == p*q for p, q, u in zip(P, Q, U))
    assert sum(u*u/p for p, u in zip(P, U)) == 1 / affinity**2
    assert abs(sum(float(u)*log(u/p) for u, p in zip(U, P))
               + log(affinity)) < 2e-13
    assert sum((affinity*u)**2 / p for p, u in zip(P, U)) != 1 / affinity**2
    return U, P, affinity


def centered_pair(f, q):
    # Four independent bits integrated exactly. A copied pair is a different test.
    expected = F(0)
    copy = F(0)
    for x, y, a, b in product(range(2), repeat=4):
        mass = ((1-f, f)[x] * (1-q, q)[y] *
                (1-f, f)[a] * (1-q, q)[b])
        expected += mass * (x-y) * (a-b)
        copy += mass * (x-y)**2
    assert expected == (f-q)**2
    assert copy == expected + f*(1-f) + q*(1-q)
    return expected, copy


def check_tree(U, P, h=9):
    # Use P-mass coordinates with the continuous tie breaker. This particular
    # tree uses balanced internal cuts, separately from the random-pivot tests.
    assert sum(U) == sum(P) == 1
    def cdf(t):
        out = F(0)
        for u, p in zip(U, P):
            if t <= p:
                return out + t*u/p
            out += u
            t -= p
        raise AssertionError("outside word")

    S = F(0)
    divergence = 0.0
    for j in range(h):
        count = 2**j
        masses = [cdf(F(i, 2*count)) for i in range(2*count+1)]
        leaves = [b-a for a, b in zip(masses[:-1], masses[1:])]
        for l, r in zip(leaves[::2], leaves[1::2]):
            f = l / (l+r)
            q = F(1, 2)
            mean, copied = centered_pair(f, q)
            assert copied > mean
            S += (l+r)*mean
            divergence += float(l)*log(f/q) + float(r)*log((1-f)/(1-q))
        direct = sum(float(x)*log(x*2*count) for x in leaves)
        assert abs(direct-divergence) < 2e-12
        assert float(2*S)-1e-13 <= direct <= float(4*S)+1e-13
    return float(S), divergence


def median_checks():
    for k in (3, 7, 15, 31, 63):
        a = (k+1)//2
        # Density of median is q^(a-1)(1-q)^(a-1)/Beta(a,a).
        def integral(j, end):
            return sum((-1)**b * comb(a-1, b) * end**(a+b+j)/(a+b+j)
                       for b in range(a))
        normalization = integral(0, F(1))
        inverse = integral(-1, F(1))/normalization
        assert 2*inverse <= 6
        variance = integral(2, F(1))/normalization - F(1, 4)
        assert variance == F(1, 4*(k+2)) < F(1, 16)
        tail = integral(0, F(1, 4))/normalization
        exact = sum(F(comb(k, i)*3**(k-i), 4**k) for i in range(a, k+1))
        assert tail == exact and tail**2 <= F(3, 4)**k
    assert centered_pair(F(1, 2), F(1, 2)) == (0, F(1, 2))
    # Redrawing the split between factors loses the whole signed contrast.
    signed = [F(1, 4), F(-1, 4)]
    assert sum(x*x for x in signed)/2 > (sum(signed)/2)**2 == 0


if __name__ == "__main__":
    median_checks()
    for r in (F(1, 2), F(4, 5), F(999, 1000)):
        U, P, affinity = four_rows(r)
        S, leaf_kl = check_tree(U, P)
        assert 0 < leaf_kl <= -log(affinity) + 1e-12
        print("r", r, "S %.9g leaf %.9g full %.9g" % (S, leaf_kl, -log(affinity)))
    print("Exact normalization, independent indicators, beta moments and planted faults passed.")


def restricted():
    # A nonuniform three-state half-transfer with a rare omitted row.
    vec = [F(1), F(2), F(1, 100)]
    K = [[vec[i]*vec[j] + (F(1, 3) if i == j < 2 else 0)
          for j in range(3)] for i in range(3)]
    diagonal = [sum(t*t for t in row) for row in K]
    p = sum(diagonal[:2])/sum(diagonal)
    total = kept = F(0)
    for a,b,c,d in product(range(3), repeat=4):
        mass = K[a][b] * K[b][c] * K[c][d] * K[d][a]
        total += mass
        if a < 2 and c < 2:
            kept += mass
    c = kept / total
    assert p > F(99, 100) and c > F(98, 100)
    A = kept / sum(diagonal[:2])**2
    assert A == total / sum(diagonal)**2 * c / p**2
    assert A != total / sum(diagonal)**2
    pair = sum(sum(x*y for x,y in zip(K[a], K[b]))**2
               for a,b in product(range(2), repeat=2)) / sum(diagonal[:2])**2
    assert pair == A
    marginal = [sum(K[a][i]**2 for a in range(2))/sum(diagonal[:2])
                for i in range(3)]
    mean = sum(sum(float(K[a][i])*float(marginal[i])**0.5
                   for i in range(3))**2 for a in range(2))/float(sum(diagonal[:2]))
    assert mean**2 < float(A) < mean
    print("Restricted pair and nontrivial normalizer passed.")


if __name__ == "__main__":
    restricted()
