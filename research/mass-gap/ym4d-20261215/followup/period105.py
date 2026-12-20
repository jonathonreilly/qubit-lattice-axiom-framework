"""PS105 finite controls. Exact rationals except the final displayed decimals."""
from fractions import Fraction as Q
from itertools import product


def geometry(n, b):
    k, q = divmod(n, b)
    cuts = [0]
    for i in range(k):
        cuts.append(cuts[-1] + b + (i < q))
    assert cuts[-1] == n and min(y-x for x, y in zip(cuts, cuts[1:])) >= 4
    walls = [{(x+a) % n for x in cuts[:-1]} for a in range(4)]
    assert len(set().union(*walls)) == sum(map(len, walls))
    counts = [0] * 4
    for x in product(range(n), repeat=3):
        for mu in range(4):
            placements = sum(any(x[d] in w for d in range(3) if d != mu)
                             for w in walls)
            assert placements <= 2+(mu == 3)
            # Each missing placement frees both endpoint copies at least once.
            counts[mu] = max(counts[mu], placements)
    return counts


def pair_test(p, r, N, m):
    # Stationary binary line, P=r Id+(1-r) Pi. Exact strip length one.
    bits = (0, 1)
    pairs = list(product(bits, repeat=2))
    nu = (1-p, p)
    pi = {(x, y): nu[x]*(r*(x == y)+(1-r)*nu[y]) for x, y in pairs}
    assert sum(pi.values()) == 1
    # OF104 split with eta=log(2), actual cross ratio, counting reference.
    c = pi[0, 1]*pi[1, 0]/(2*pi[0, 0]*pi[1, 1])
    assert 0 < c < 1
    th = {z: c*nu[z[0]]*nu[z[1]]/pi[z] for z in pairs}
    assert max(th.values()) <= Q(1, 2)
    identity = {z: {w: int(z == w) for w in pairs} for z in pairs}
    kernels = []
    for end in bits:
        data = {z: {None: th[z], z[end]: 1-th[z]} for z in pairs}
        weighted = {a: {z: pi[z]*data[z].get(a, 0) for z in pairs}
                    for a in [None, 0, 1]}
        for mu in weighted.values():
            assert mu[0, 0]*mu[1, 1] == mu[0, 1]*mu[1, 0]
        K = {z: {w: sum(t*weighted[a][w]/sum(weighted[a].values())
                         for a, t in data[z].items()) for w in pairs} for z in pairs}
        assert all(sum(K[z].values()) == 1 for z in pairs)
        assert all(pi[z]*K[z][w] == pi[w]*K[w][z] for z in pairs for w in pairs)
        kernels.append(K)

    assert m % 8 == 0
    schedule = (kernels + [identity]*4 + kernels)*(m//8)
    h = {z: p+(z[0]-p)*r**((N+1)//2) for z in pairs}
    # I=first row one, I'=row N one. F=P^ceil(N/2) I.
    phi = (1-p)*(1-r**N)
    d = sum(pi[z]*h[z]*(h[z]-sum(K[z][w]*h[w] for w in pairs))
            for K in schedule for z in pairs)
    assert sum(pi[z]*(z[0]-h[z])**2 for z in pairs) <= p*phi
    assert 0 <= d <= m*p*phi/N

    # Track the maximum along paths, not the sum of the marginal probabilities.
    law = {(z, z, Q(0)): pi[z] for z in pairs}
    for K in schedule:
        out = {}
        for (start, z, peak), prob in law.items():
            for w, t in K[z].items():
                if t:
                    key = (start, w, max(peak, (h[start]-h[w])**2))
                    out[key] = out.get(key, Q(0)) + prob*t
        law = out
    assert sum(law.values()) == 1
    last = sum(q*(h[z]-h[w])**2 for (z, w, _), q in law.items())
    peak = sum(q*u for (_, _, u), q in law.items())
    assert 0 < last <= 4*d and last <= peak <= 40*d
    loss = sum(q for (z, w, _), q in law.items() if z[0] and not w[0])/p
    # L² estimate (6) without radicals, using (1+x)^2 <= 2(1+x²).
    assert 0 < loss <= 4*(1+Q(m, N))*phi
    return float(phi), float(loss), float(peak/d)


if __name__ == "__main__":
    for n, b in [(16, 4), (19, 4), (29, 5)]:
        print("wall maxima", n, b, geometry(n, b))
    for p, r in [(Q(1, 4), Q(5, 6)), (Q(1, 10**9), 1-Q(1, 10**7))]:
        print("p, (phi, conditional last loss, max squared / sum d)",
              p, pair_test(p, r, N=17, m=16))
    # Direct alternating endpoint conditionals without flags give r^m.
    for j in (32, 256, 2048):
        print("steps, fixed and vanishing energy controls", j,
              float((1-Q(1, j))**j), float((1-Q(1, j*j))**j))

