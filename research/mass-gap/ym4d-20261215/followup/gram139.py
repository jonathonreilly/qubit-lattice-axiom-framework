"""WG139. Exact identities and perturbations. No Wilson simulations."""
from fractions import Fraction as F
from itertools import combinations, product


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def transpose(a):
    return list(zip(*a))


def mul(a, b):
    return [[dot(x, y) for y in transpose(b)] for x in a]


def add(a, b):
    return [[x + y for x, y in zip(u, v)] for u, v in zip(a, b)]


def apply(a, v):
    return [dot(x, v) for x in a]


def solve(a, b):
    """Exact elimination with zero null coordinates. Also returns rank."""
    rows = [list(map(F, x)) + [F(y)] for x, y in zip(a, b)]
    pivots = []
    for j in range(len(a[0])):
        t = len(pivots)
        r = next((i for i in range(t, len(rows)) if rows[i][j]), None)
        if r is None:
            continue
        rows[t], rows[r] = rows[r], rows[t]
        rows[t] = [v / rows[t][j] for v in rows[t]]
        for i in range(len(rows)):
            if i != t and rows[i][j]:
                rows[i] = [x - rows[i][j]*y for x, y in zip(rows[i], rows[t])]
        pivots.append(j)
    assert not any(x[-1] for x in rows[len(pivots):])
    u = [F()] * len(a[0])
    for i, j in enumerate(pivots):
        u[j] = rows[i][-1]
    assert apply(a, u) == list(b)
    return u, len(pivots)


def seam():
    # Two 2x2x2 open boxes. x=1 to x=2 is the seam.
    shape = (4, 2, 2)
    vertices = list(product(*map(range, shape)))
    edges = [(x, j) for x in vertices for j in range(3) if x[j]+1 < shape[j]]

    def step(x, j):
        return tuple(a + int(i == j) for i, a in enumerate(x))

    d = [[int(y == step(x, j))-int(y == x) for y in vertices] for x, j in edges]
    curl = []
    for x in vertices:
        for i, j in combinations(range(3), 2):
            if (x, i) not in edges or (x, j) not in edges:
                continue
            p = [0]*len(edges)
            for e, s in [((x, i), 1), ((step(x, i), j), 1),
                         ((step(x, j), i), -1), ((x, j), -1)]:
                p[edges.index(e)] = s
            curl.append(p)
    assert not any(any(row) for row in mul(curl, d))
    lap = add(mul(transpose(curl), curl), mul(d, transpose(d)))
    # Independent expression as Dirichlet in the long direction, Neumann across.
    for ii, (x, i) in enumerate(edges):
        for jj, (y, j) in enumerate(edges):
            diag = 2 + sum((x[k] > 0)+(x[k]+1 < shape[k]) for k in range(3) if k != i)
            val = (diag if x == y else -int(sum(abs(a-b) for a,b in zip(x,y)) == 1))
            assert lap[ii][jj] == val * (i == j)
    zero = ((1,0,0), 0)

    def in_tree(e):
        (x,y,z), i = e
        return (x != 1 if i == 0 else x % 2 == 0 and (i == 1 or y == 0))

    def residual(anchor):
        free = [j for j,e in enumerate(edges) if not in_tree(e) and (not anchor or e != zero)]
        c = [[p[j] for j in free] for p in curl]
        return len(free)-solve(c, [0]*len(c))[1]
    assert residual(True) == 0
    assert residual(False) == 1  # Relative potential between the two boxes.
    # The rectangle (0,0,0) to (2,1,0) includes both the fixed crossing and a free one.
    z = [x+y for x,y in zip(curl[0], curl[next(i for i,p in enumerate(curl)
                          if p[edges.index(zero)] == 1 and p[edges.index(((1,1,0),0))] == -1)])]
    assert not any(apply(transpose(d), z))
    assert sum(bool(u) and not in_tree(e) and e != zero for e,u in zip(edges,z)) == 1
    g, rank = solve(lap, z)
    assert rank == len(edges) and not any(apply(transpose(d), g))
    assert apply(transpose(curl), apply(curl, g)) == z
    assert dot(g,z) == dot(apply(curl,g), apply(curl,g)) > 0


def frames():
    # Finite translation model. a has unit norm. K is a Gram matrix.
    n = 5
    a = [F(1,3), F(2,3), F(2,3), F(), F()]
    assert dot(a, a) == 1
    basis = [[1, i-2] for i in range(n)]
    k = mul(basis, transpose(basis))
    c = [[int(i == j)-int(i+1 == j) for j in range(n+1)] for i in range(n)]
    direct = [[k[i][j]*sum(a[t]*a[(t+j-i)%n] for t in range(n))
               for j in range(n)] for i in range(n)]
    avg = [[F(0)]*n for _ in range(n+1)]
    for o in range(n):
        b = [[k[i][j]*a[(i-o)%n]*a[(j-o)%n] for j in range(n)] for i in range(n)]
        avg = add(avg, mul(transpose(c), b))
    assert avg == mul(transpose(c), direct)
    # One common change of frames is a positive congruence on edges.
    gram = mul(avg,c)
    for x in product((-1,1), repeat=n+1):
        assert dot(x,apply(gram,x)) >= 0
    # Choosing the two frames independently by entry can lose positivity.
    bad = [[1,1,1],[1,1,-1],[1,-1,1]]
    x = (-1,1,1)
    assert dot(x,apply(bad,x)) == -3
    # A taper applied after differencing fails on this kernel.
    gradient = transpose(c)
    assert mul(gradient, direct) != [[dot(gradient[i], [k[l][j] for l in range(n)])
             * sum(a[t]*a[(t+j-i)%n] for t in range(n)) for j in range(n)] for i in range(n+1)]


def projected():
    # Two values of the free coordinate, eight signs. Projection in the sign acts first.
    b = [[2+i, 5+(3*i)%5] for i in range(8)]
    a = [[2, -1], [-1, 3]]
    avg = lambda f: [sum(row[j] for row in f)*F(1,8) for j in range(2)]
    y = avg(b)
    assert apply(a,y) == avg([apply(a,x) for x in b])
    assert 8*dot(apply(a,y),apply(a,y)) < sum(dot(apply(a,x),apply(a,x)) for x in b)
    assert [v*v for v in y] != avg([[v*v for v in row] for row in b])
    # Eight nonnegative amplitudes give a factor up to eight in the norm ratio.
    needle = [[1,0]] + [[0,0]]*7
    assert sum(dot(x,x) for x in needle) == 8*8*dot(avg(needle),avg(needle))
    # Common sample versus two independent samples of a fair random sign.
    assert sum(t*t for t in (-1,1)) == 2
    assert sum(t*u for t,u in product((-1,1),repeat=2)) == 0


def powers():
    # Powers of h and log h relative to target h^-3 log h.
    # R ranges from h^1.5 (log h)^0.5 to 2 h^2, beta >= h^11 (log h)^5.
    assert (3-4*F(3,2), 1+2-4*F(1,2)) == (-3,1)
    assert 3+2*2-11 < -3
    assert (3+5-11, 1+5-5) == (-3,1)
    assert 3+6-11 > -3  # Paying the seam estimate on every face fails.
    assert 4+5-11 > -3  # Likewise the old coercivity power.
    assert 1+3*F(5,11) == F(26,11)
    assert F(3,11)>F(1,4)


if __name__ == "__main__":
    seam()
    frames()
    projected()
    powers()
    print("WG139 exact checks passed: seam, Green inverse, common frames, projection, powers")

