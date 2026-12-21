"""CL140 finite rational tests. Uses no sampling and no Wilson oracle."""
from fractions import Fraction as Q
from itertools import product


def mm(a, b):
    return [[sum(x*y for x, y in zip(row, col)) for col in zip(*b)]
            for row in a]


def power(a, k):
    out = [[Q(i == j) for j in range(len(a))] for i in range(len(a))]
    while k:
        if k % 2:
            out = mm(out, a)
        a = mm(a, a)
        k //= 2
    return out


def trace(a):
    return sum(row[i] for i, row in enumerate(a))


def reset(a, x):
    return [[Q(i == j)*x + (1-x)*p for j, p in enumerate([1-a, a])]
            for i in (0, 1)]


def tube():
    a, l, charged = Q(1, 17), Q(3, 4), Q(15, 16)
    M = 16
    rows = list(product(range(2), repeat=2))
    U, V = reset(a, l), reset(Q(1, 2), charged)
    P = [[U[x][y]*V[i][j] for y, j in rows] for x, i in rows]
    projection = [[Q(x == y, 2) for y, j in rows] for x, i in rows]
    pi = [(a if x else 1-a)/2 for x, _ in rows]

    def gap(t):
        return mm(projection, power(P, t))

    def Z(t):
        return trace(gap(t))

    assert Z(M) == 1+l**M
    assert trace(power(P, M)) > Z(M)
    # A three-step marked strip reveals its two interior rows in order.
    letters = list(product(range(4), repeat=2))
    q, small, big, different, wrong, same = [], [], [], [], [], []
    for b, c in letters:
        # Direct tilted circle integration, pinning the actual transition.
        first = P[b][c]
        small.append(first*gap(M-1)[c][b]/Z(M))
        big.append(first*gap(M-1)[c][b]*first*gap(M-1)[c][b]/Z(2*M))
        different.append(first*gap(M-1)[c][b]*first*gap(M+3)[c][b]/Z(2*M+4))
        # Reversed second report asks for (c,b) in the original orientation.
        wrong.append(first*gap(M-1)[c][c]*P[c][b]*gap(M-1)[b][b]/Z(2*M))
        q.append(pi[b]*first)
        same.append(pi[b]*first*gap(M-1)[c][b]*first)
    assert sum(q) == sum(small) == 1
    # Separately contract genuine asymmetric insertions.
    for i, (b, c) in enumerate(letters):
        S = [[P[x][b]*P[b][c]*P[c][y] for y in range(4)] for x in range(4)]
        K = mm(S, gap(M-3))
        assert trace(K) == Z(M)*small[i]
        assert trace(mm(K, K)) == Z(2*M)*big[i]
    assert sum(wrong) != sum(big)
    for g in (range(16), range(3), [0], [7], [1, 2, 14], [15]):
        D = sum(small[i]**2 for i in g)
        C = sum(big[i] for i in g)
        assert 1 >= C >= D >= sum(small[i] for i in g)**2/len(g)
        assert D/C == Z(2*M)/Z(M)**2
        assert sum(small[i] for i in g) != D  # reusing the same draw
        Dp = sum(q[i]*small[i] for i in g)
        Cp = sum(same[i] for i in g)
        assert Cp == Z(M)*Dp
        assert Cp >= sum(q[i] for i in g)**3/len(g)
        assert D/(C+D) == Z(2*M)/(Z(M)**2+Z(2*M))
        assert Dp/(Cp+Dp) == 1/(1+Z(M))
        assert D/C + 2*(1-C)*(D/C)**2 <= 3
        # Finite cap, tested by the actual restart recursion.
        threshold = Q(14489, 42378)
        value = threshold
        for n in range(1, 8):
            value = D/2+(1-(C+D)/2)*value
            assert value-threshold == ((D/(C+D)-threshold)
                                       *(1-(1-(C+D)/2)**n))
        other = sum(small[i]*P[b][c]*gap(M+3)[c][b]/Z(M+4)
                    for i in g for b, c in [letters[i]])
        assert other/sum(different[i] for i in g) == Z(2*M+4)/(Z(M)*Z(M+4))
    # A pair of antipodal ordered letters has law A_ij A_ji / Z(M).
    # Keep a small asymmetric submatrix for direct four-cycle checks.
    mid = gap(M//2-1)
    chosen = letters[0:8] + [letters[9], letters[15]]
    A = [[mid[j][u]*P[u][v] for u, v in chosen] for i, j in chosen]
    orbit_test(A, Z(M), Z(2*M))
    print("projected equal/unequal periods, finite cap, asymmetric and stationary tests passed")


def orbit_test(a, z, z2):
    k = len(a)
    u = [[a[i][j]*a[j][i]/z for j in range(k)] for i in range(k)]
    expected_cost = Q(0)
    lower = Q(0)
    crossed = Q(0)
    for i, j, s, t in product(range(k), repeat=4):
        left, right = u[i][s]*u[j][t], u[i][t]*u[j][s]
        fwd = a[i][s]*a[s][j]*a[j][t]*a[t][i]/z**2
        back = a[s][i]*a[j][s]*a[t][j]*a[i][t]/z**2
        # Square the radical in the two comparisons for this orbit.
        assert fwd*back == left*right
        assert (fwd+back)**2 >= 4*left*right
        crossed += (fwd+back)/2
        if s == t:
            lower += left
        elif s < t:
            tot = left+right
            u1, u2 = u[i][s]+u[i][t], u[j][s]+u[j][t]
            accept = tot/(u1*u2)
            assert 0 < accept <= 1
            expected_cost += tot*(1/u1+1/u2)/accept
            q = left/tot
            term = tot*4*q*(1-q)
            assert term**2 <= 4*left*right
            lower += term
    assert 0 < lower <= crossed == trace(power(a, 4))/z**2 <= z2/z**2
    assert expected_cost <= 2*k*(k-1)
    tau = 1-Q(1, 400000)
    for p in (Q(2, 5), Q(1, 2), Q(4, 5)):
        mixed = p**2*(15*lower-tau)-7*tau*2*p*(1-p)
        upper = p**2*(15*z2/z**2-tau*(1+14*(1-p)/p))
        assert mixed <= upper
    print("finite four-cycle comparison, assignment costs and orientation weights passed")


def controls():
    for z, ratio, goal in [(Q(67, 100), 32, Q(14489, 42378)),
                           (Q(1, 4), 9, Q(17, 42))]:
        assert z**ratio <= Q(1, 4)**9
        tau = (1+z*z)/(1+z)**2
        assert tau/(1+tau) == goal
        for m in (16, 32, 64):
            a = Q(1, 2**m)
            for lam, passes in [(1-Q(1, m*m), False), (1-Q(2, m), True)]:
                x = lam**m
                D = ((1-a+a*x)/(1+x))**2
                C = (1-a+a*x)**2/(1+x*x)
                assert (D/(C+D) > goal) == passes
                assert D/C == (1+x*x)/(1+x)**2
                assert D/C < 1  # hiding the bit would make the ratio one
                for r in (2, 31, 65536):
                    assert (D/r)/(C/r) == D/C
                    assert 2/(D/r+C/r) == r*2/(D+C)
    print("EC140 powers, rare gapped/gapless and linear draw controls passed")


if __name__ == "__main__":
    tube()
    controls()
