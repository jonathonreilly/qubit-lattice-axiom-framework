"""BN215. Exact quaternion and two-sign diagnostics. No Wilson measurements."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product, combinations
from math import prod


def mul(x, y):
    a, b, c, d = x
    e, f, g, h = y
    return (a*e-b*f-c*g-d*h, a*f+b*e+c*h-d*g,
            a*g-b*h+c*e+d*f, a*h+b*g-c*f+d*e)


def inv(x):
    return x[:1] + tuple(-v for v in x[1:])


def chord2(x, y):
    return sum((u-v)**2 for u, v in zip(x, y))


def face(x, y):
    a, b = (F(3, 5), F(4, 5), 0, 0), (0, 0, F(5, 13), F(12, 13))
    return mul(mul(x, a), inv(mul(b, y)))[0]


def quaternions():
    points = [(1, 0, 0, 0), (0, 1, 0, 0), (F(4, 5), 0, F(3, 5), 0),
              (F(12, 13), F(5, 13), 0, 0)]
    assert all(mul(x, inv(x)) == points[0] for x in points)
    nonzero = False
    for x, u, y, v in product(points, repeat=4):
        b = face(x, y)-face(u, y)-face(x, v)+face(u, v)
        assert b*b <= chord2(x, u)*chord2(y, v)
        nonzero |= b != 0
    assert nonzero


def mat(I, J, f):
    return {(i, j): f(i, j) for i in I for j in J}


def times(M, N, I, J, K):
    return mat(I, K, lambda i, k: sum(M[i, j]*N[j, k] for j in J))


def det(M, I, J):
    if not I:
        return 1
    return sum((-1)**a*M[I[0], j]*det(M, I[1:], J[:a]+J[a+1:])
               for a, j in enumerate(J))


def psd(M, I):
    assert all(M[i, j] == M[j, i] for i in I for j in I)
    return all(det(M, J, J) >= 0 for k in range(1, len(I)+1)
               for J in combinations(I, k))


def signs():
    # A four-row Gibbs circle. The first sign is the bin. Given all bins
    # the hidden signs have only a weak nearest-neighbor interaction.
    S = tuple(product((-1, 1), repeat=2))
    strength = F(1, 25)
    alpha = 2*strength
    bond = mat(S, S, lambda x, y:
               (1+F(3, 4)*x[0]*y[0])*(1+strength*x[1]*y[1]))
    raw = {}
    for path in product(S, repeat=4):
        raw[path] = prod(bond[x, y]*(1+F(1, 4)*x[0]*x[1])
                         for x, y in zip(path, path[1:]+path[:1]))
    Z = sum(raw.values())
    row, step, bins, joint, outside = [defaultdict(F) for _ in range(5)]
    for path, weight in raw.items():
        p = weight/Z
        b = tuple(x[0] for x in path)
        x, y = path[:2]
        row[x] += p
        step[x, y] += p
        bins[b] += p
        joint[x, b] += p
        outside[b, path[1:], x[1]] += p
    # Given bins the hidden row bit is binary, so a single conditional
    # variance ratio gives its full squared maximal correlation.
    for b, mass in bins.items():
        avg = sum(x[1]*joint[x, b] for x in S)/mass
        variance = 1-avg*avg
        explained = F(0)
        for tail in product(S, repeat=3):
            p, q = outside[b, tail, 1], outside[b, tail, -1]
            if p+q:
                explained += (p+q)*((p-q)/(p+q)-avg)**2/mass
        assert 0 < explained <= alpha**2*variance
    P = mat(S, S, lambda x, y: step[x, y]/row[x])
    assert psd(step, S)
    B = tuple(bins)
    A = mat(S, B, lambda x, b: joint[x, b]/row[x])
    adj = mat(B, S, lambda b, x: joint[x, b]/bins[b])
    G = times(A, adj, S, B, S)
    powers = [mat(S, S, lambda x, y: F(x == y))]
    for _ in range(6):
        powers.append(times(powers[-1], P, S, S, S))
    for j in (1, 2):
        margin = mat(S, S, lambda x, y: row[x]*(
            (1-alpha**j)*G[x, y]-powers[j][x, y]+alpha**j*(x == y)))
        assert psd(margin, S)
    # Defect: erase even the strongly coupled sign. Posterior comparison fails.
    lost = mat(S, S, lambda x, y: row[x]*(
        (1-alpha)*row[y]-P[x, y]+alpha*(x == y)))
    assert not psd(lost, S)
    traces = [sum(M[x, x] for x in S) for M in powers]
    for t in (2, 3, 4):
        T = times(times(adj, powers[t], B, S, S), A, B, S, B)
        assert all(sum(T[b, c] for c in B) == 1 for b in B)
        assert all(bins[b]*T[b, c] == bins[c]*T[c, b] for b, c in T)
        diff = traces[t]-sum(T[b, b] for b in B)
        assert 0 <= diff <= min((traces[t]-traces[t+j])/(1-alpha**j)
                                for j in (1, 2))
        # Even-time ordered comparison tested in exact quadratic-form order.
        if t % 2 == 0:
            root = powers[t//2]
            compressed = times(times(root, G, S, S, S), root, S, S, S)
            assert sum(compressed[x, x] for x in S) == sum(T[b, b] for b in B)
            error = mat(S, S, lambda x, y: row[x]*(powers[t][x, y]-compressed[x, y]))
            ceiling = mat(S, S, lambda x, y:
                row[x]*(x == y)/((t+1)*(1-alpha))-error[x, y])
            assert psd(error, S) and psd(ceiling, S)


if __name__ == '__main__':
    quaternions()
    signs()
    print('BN215 exact mixed differences, posterior, pair heat and erasure control passed')
