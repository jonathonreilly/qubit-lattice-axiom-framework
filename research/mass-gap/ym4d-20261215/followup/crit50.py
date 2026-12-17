"""Finite CR50 controls. Exact rationals, with rounded display only."""
from fractions import Fraction as F
from itertools import product
from math import prod


def eye(n):
    return [[F(i == j) for j in range(n)] for i in range(n)]


def add(*terms):
    return [[sum(c * aij for (c, _), aij in zip(terms, col))
             for col in zip(*rows)] for rows in zip(*(m for _, m in terms))]


def mul(a, b):
    return [[sum(x * y for x, y in zip(row, col)) for col in zip(*b)]
            for row in a]


def power(a, n):
    y = eye(len(a))
    while n:
        if n & 1:
            y = mul(y, a)
        n //= 2
        if n:
            a = mul(a, a)
    return y


def inv(a):
    n = len(a)
    aug = [row + ident for row, ident in zip(a, eye(n))]
    for i in range(n):
        # All leading principal pivots are positive in these examples.
        piv = aug[i][i]
        assert piv > 0
        aug[i] = [x / piv for x in aug[i]]
        for j in range(n):
            if i != j:
                u = aug[j][i]
                aug[j] = [x - u*y for x, y in zip(aug[j], aug[i])]
    assert [row[:n] for row in aug] == eye(n)
    return [row[n:] for row in aug]


def trace(a):
    return sum(row[i] for i, row in enumerate(a))


def density(a, pi):
    return [[x / p for x, p in zip(row, pi)] for row in a]


def cond(pi, labels):
    return [[p * (x == y) / sum(u for u, z in zip(pi, labels) if z == x)
             for p, y in zip(pi, labels)] for x in labels]


def hom(nodes, deg):
    a = [F(1)] + [F(0)]*deg
    for z in nodes:
        for i in range(1, deg+1):
            a[i] += z*a[i-1]
    return a[-1]


def interpolation_and_roots():
    pi = [F(i, 12) for i in (1, 2, 3, 6)]
    n = len(pi)
    i4 = eye(n)
    p, a, b = [cond(pi, labels) for labels in ('0000', '0011', '0101')]
    assert mul(a, b) == mul(b, a) == p
    s = add((F(3, 4), i4), (F(3, 20), a), (F(1, 20), b), (F(1, 20), p))
    t = mul(s, s)
    heat = trace(t)
    assert heat > 2
    r = 2/heat
    g = mul(add((1-r, s)), inv(add((1, i4), (-r, t))))
    assert all(sum(row) == 1 for row in g)
    # Obtain the basis and the eigenvalues from the two conditional expectations.
    projs = [p, add((1, a), (-1, p)), add((1, b), (-1, p)),
             add((1, i4), (-1, a), (-1, b), (1, p))]
    eig = [trace(mul(s, c)) for c in projs]
    assert all(mul(s, c) == add((l, c)) for c, l in zip(projs, eig))
    g2 = add(*[((1-r)*l/(1-r*l*l), c) for l, c in zip(eig, projs)])
    assert g == g2
    nodes = [l*l for l in eig]
    k, q = 3, 17
    pol = add((0, i4))
    basis = i4
    for i in range(k):
        pol = add((1, pol), (hom(nodes[:i+1], q-i), basis))
        basis = mul(basis, add((1, t), (-nodes[i], i4)))
    err = add((1, power(t, q)), (-1, pol))
    rem = hom(nodes, q-k) * prod(nodes[-1]-z for z in nodes[:k])
    assert err == add((rem, projs[-1])) and rem != 0
    assert mul(s, err) == add((eig[-1]*rem, projs[-1]))
    h = 4
    partial = add(*[((1-r)*r**i, mul(s, power(t, i))) for i in range(h)])
    assert add((1, partial), (r**h, mul(g, power(t, h)))) == g
    S, G, A = (density(op, pi) for op in (s, g, partial))
    total = [F(0)]*9
    for x, y, u, v in product(range(n), repeat=4):
        base = pi[x]*pi[y]*pi[u]*pi[v]
        den = S[x][y]*S[u][v]
        j1, j2 = base*den, base*den**2/heat**2
        w = G[x][v]*G[u][y]/den
        wc = A[x][v]*A[u][y]/den
        weight = heat**2/den
        score = max(F(0), 1-w)
        values = (j1, j2, j1*w, j1*wc, j2*weight, j2*weight**2,
                  j1*score, j2*weight*score, j2*score)
        total = [x+y for x, y in zip(total, values)]
    assert total[:6] == [1, 1, 1, (1-r**h)**2, 1, heat**2]
    assert total[6] == total[7] and total[6] != total[8]
    assert total[6] > 0  # equal root pairs make the unnormalized loss zero
    print('interpolation remainder', rem)
    print('root weight second moment', total[5])
    print('stationary vs omitted weight', *(f'{float(x):.8f}' for x in total[6::2]))


def orbit_words(length, m, prefix=(), top=0, mult=1):
    """Uniform rare-label relabellings. Zero names the distinguished state."""
    if len(prefix) == length:
        yield prefix, mult
        return
    for i in range(top+1):
        yield from orbit_words(length, m, prefix+(i,), top, mult)
    if top < m:
        yield from orbit_words(length, m, prefix+(top+1,), top+1, mult*(m-top))


def gapped(L):
    lam, m, rare = F(1, L), 2*L*L, F(1, 2**(L*L))
    mass = lambda i: rare/m if i else 1-rare
    heat = 1+m*lam**2
    r = 2/heat
    price = 2*((1+m*lam**4)/heat**2 - (1+m*lam**6)/heat**3)

    def s(i, j):
        return 1+lam*((i == j)/mass(i)-1)

    def k(i, j):
        return 1/(1-r) + (lam/(1-r*lam**2))*((i == j)/mass(i)-1)

    m1 = m2 = loss1 = loss2 = F(0)
    count = 0
    for word, mult in orbit_words(4, m):
        count += mult
        x, y, u, v = word
        weight = mult * prod(mass(i) for i in word)
        den = s(x, y)*s(u, v)
        j1 = weight*den
        j2 = weight*den**2/heat**2
        loss = max(F(0), 1-2*k(x, v)*k(u, y)/den)
        assert 2*k(x, y)**2 >= s(x, y)**2
        m1 += j1
        m2 += j2
        loss1 += j1*loss
        loss2 += j2*loss
    assert count == (1+m)**4 and m1 == m2 == 1
    if L >= 4:
        assert loss1 < price < loss2
    print(f'gapped L={L:2d} thermal stationary price',
          *(f'{float(x):.9f}' for x in (loss2, loss1, price)))


def corridor():
    d0, d, j = 10, 2, 2
    eps = F(1, 2**24)
    depth = [min(i, d0-i) for i in range(d0+1)]
    m = [F(1, 2**u) for u in depth]
    pi = [x/sum(m) for x in m]
    states = range(len(pi))
    walk = [[F(1, 4 if depth[y] < depth[x] else 8) if abs(x-y) == 1 else F(0)
             for y in states] for x in states]
    for x in states:
        walk[x][x] = 1 - sum(walk[x])
        assert walk[x][x] >= F(1, 2)
    assert all(pi[x]*walk[x][y] == pi[y]*walk[y][x]
               for x, y in product(states, repeat=2))
    step = add((1-eps, walk), (eps, [pi]*len(pi)))
    t = power(step, j)
    td = density(t, pi)
    assert td[0][-1] == 1-(1-eps)**j <= j*eps
    minentry = min(map(min, density(power(step, d0), pi)))
    assert minentry >= F(1, 16**d0)
    early = power(step, d)
    long = power(step, d+j)
    left, right = (0, 1), (d0-1, d0)
    f = [sum(early[x][i] for i in left) for x in states]
    loss = sum(pi[i]*long[i][k] for i, k in product(left, right))
    slab = sum(pi[x]*f[x]*t[x][k] for x, k in product(states, right))
    assert loss == slab and slab <= (d+j)*eps
    change = sum(pi[x]*long[x][y] for x, y in product(states, repeat=2)
                 if 20*abs(x-y) >= 9*d0)
    assert loss <= change <= (d+j)*eps
    u = F(1, 1024)
    bad = sum(pi[x]*pi[y] for x, y in product(states, repeat=2)
              if td[x][y]**2 <= u*u*td[x][x]*td[y][y])
    indep = sum(pi[i]*pi[k] for i, k in product(left, right))
    assert indep <= bad + slab/u and indep > slab/u
    print('corridor endpoint density, normalized overlap tail', td[0][-1], bad)
    print('corridor independent vs lagged', f'{float(indep):.8f}', f'{float(slab):.8g}')


def selected_mask():
    # Both recorded coordinates equal the same sign on each slice.
    pairs = [(x, y, 9 if x == y else 1) for x, y in product((-1, 1), repeat=2)]
    cov = lambda a: F(sum(x*y*w for x, y, w in a), sum(w for _, _, w in a))
    before = cov(pairs)
    after = cov([(x, y, w) for x, y, w in pairs if x != y])
    assert before > 0 > after
    assert (2*after)**2 > 4*abs(after)*after
    print('cross covariance before and after selecting erasure', before, after)


if __name__ == '__main__':
    interpolation_and_roots()
    for size in (2, 4, 8, 16, 32):
        gapped(size)
    corridor()
    selected_mask()
