"""Finite exact checks for CR214. Binary transfer control, not Wilson data."""
from fractions import Fraction as F
from itertools import product


def multiply(a, b):
    bt = list(zip(*b))
    return [[sum(x*y for x, y in zip(row, col)) for col in bt] for row in a]


def power(a, n):
    out = [[F(i == j) for j in range(len(a))] for i in range(len(a))]
    for _ in range(n):
        out = multiply(out, a)
    return out


def check():
    # Spatial wall sign s and private sign t. The row weight couples them.
    h, gap = 4, 2
    rho, tau, g = F(3, 4), F(1, 4), F(2, 5)
    signs = (-1, 1)
    states = list(product(signs, repeat=2))
    ix = {x: i for i, x in enumerate(states)}
    raw = [[(1+rho*s*u)*(1+tau*t*v)*(1+g*u*v)
            for u, v in states] for s, t in states]
    z = [sum(row) for row in raw]
    p = [[x/q for x in row] for q, row in zip(z, raw)]
    weights = [(1+g*s*t)*q for (s, t), q in zip(states, z)]
    pi = [w/sum(weights) for w in weights]
    assert all(pi[i]*p[i][j] == pi[j]*p[j][i] for i in range(4) for j in range(4))
    walls = list(product(signs, repeat=h+1))
    edge, means, left, right = {}, {}, {}, {}
    ratio_cap = ((1+tau**h)/(1-tau**h))**2
    for a in walls:
        # Direct open-path sum at fixed wall, integrating all hidden states.
        mat = [[F(0)]*4 for _ in range(4)]
        for ts in product(signs, repeat=h+1):
            path = [ix[x] for x in zip(a, ts)]
            w = pi[path[0]]
            for i, j in zip(path, path[1:]):
                w *= p[i][j]
            mat[path[0]][path[-1]] += w
        edge[a] = mat
        means[a] = sum(map(sum, mat))
        left[a] = [sum(row)/means[a] for row in mat]
        right[a] = [sum(col)/means[a] for col in zip(*mat)]
        x, y = [ix[(a[0], t)] for t in signs]
        u, v = [ix[(a[-1], t)] for t in signs]
        q, qprime = mat[x][u]*mat[y][v], mat[x][v]*mat[y][u]
        assert 1/ratio_cap <= q/qprime <= ratio_cap
    assert sum(means.values()) == 1
    # Independent sign-increment calculation at fixed initial and free final order.
    a = (1, -1, 1, 1, -1)
    x, y = [ix[(a[0], t)] for t in signs]
    u, v = [ix[(a[-1], t)] for t in signs]
    mat = edge[a]
    q, qprime = mat[x][u]*mat[y][v], mat[x][v]*mat[y][u]
    signed, total = F(0), F(0)
    for rows in product(list(product(signs, repeat=2)), repeat=h-1):
        for end in (signs, signs[::-1]):
            i, j = x, y
            weight, theta = pi[i]*pi[j], F(1)
            for s, (t, v0) in zip(a[1:], rows+(end,)):
                k, l = ix[(s, t)], ix[(s, v0)]
                straight, cross = p[i][k]*p[j][l], p[i][l]*p[j][k]
                weight *= straight
                theta *= (straight-cross)/(straight+cross)
                i, j = k, l
            total += weight
            # Use a fixed reference endpoint order, not the sampled one.
            signed += weight*theta*(1 if end == signs else -1)
    assert (signed, total) == (q-qprime, q+qprime)
    assert signed != -signed  # reversing just one terminal sign fails
    # Joint wall law through the intervening transfer.
    bridge = power(p, gap)
    d = 2*h+gap
    truth = [[pi[i]*t for t in row] for i, row in enumerate(power(p, d))]
    resampled = [[F(0)]*4 for _ in range(4)]
    kh = F(-1)
    for a in walls:
        prediction = [sum(r*v for r, v in zip(right[a], col))
                      for col in zip(*bridge)]
        for b in walls:
            w = means[a]*means[b]*sum(prediction[i]*left[b][i]/pi[i] for i in range(4))
            kh += w*w/(means[a]*means[b])
            for i in range(4):
                for j in range(4):
                    resampled[i][j] += w*left[a][i]*right[b][j]
    assert [sum(row) for row in resampled] == pi
    assert [sum(col) for col in zip(*resampled)] == pi
    assert resampled != truth
    assert all(1/ratio_cap**2 <= resampled[i][j]/truth[i][j] <= ratio_cap**2
               for i in range(4) for j in range(4))
    def centered(joint):
        return sum(joint[i][j]**2/(pi[i]*pi[j]) for i in range(4) for j in range(4))-1
    rh, xh = centered(resampled), centered(truth)
    gh = centered([[pi[i]*x for x in row] for i, row in enumerate(bridge)])
    assert 0 < rh <= kh <= gh
    assert 1+xh <= ratio_cap**4*(1+kh)
    # Centering cannot delete a rare hidden direction, even when TV tends to zero.
    eps, lam = F(1, 10**9), F(999999, 1000000)
    m = (1-eps, eps)
    j = [[m[i]*(lam**d*(i == k)+(1-lam**d)*m[k]) for k in range(2)] for i in range(2)]
    tv = sum(abs(j[i][k]-m[i]*m[k]) for i in range(2) for k in range(2))/2
    chi = sum(j[i][k]**2/(m[i]*m[k]) for i in range(2) for k in range(2))-1
    assert tv == 2*eps*(1-eps)*lam**d and chi == lam**(2*d)
    assert tv < F(1, 10**8) and chi > F(99, 100)
    print('Exact open bridge, signs, sparse observations and rare-state controls passed.')


if __name__ == '__main__':
    check()
