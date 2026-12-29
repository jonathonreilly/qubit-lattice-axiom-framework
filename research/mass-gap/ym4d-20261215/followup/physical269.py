"""Exact finite algebra and adverse controls for PS269. Run with Python 3."""
from fractions import Fraction as F
from itertools import combinations, product


def require(ok, label):
    if not ok:
        raise AssertionError(label)


def rank(rows):
    # Rational elimination, sparse rows. A nonzero pivot has exact norm one
    # after division in the pivot coordinate.
    basis = {}
    for source in rows:
        r = {i: F(v) for i, v in source.items() if v}
        while r:
            p = min(r)
            a = r[p]
            if p not in basis:
                basis[p] = {i: v / a for i, v in r.items()}
                break
            for i, v in basis[p].items():
                r[i] = r.get(i, F(0)) - a * v
                if not r[i]:
                    del r[i]
    return len(basis)


def step(x, i):
    return tuple(c + (i == j) for j, c in enumerate(x))


def curl_test(b):
    # Geometry of CC247 in a closed b-cell. Transverse boundary links freeze.
    directions = range(4)
    points = list(product(range(b + 1), repeat=4))
    links = [(x, i) for x in points for i in directions
             if x[i] < b and all(0 < x[j] < b for j in directions if j != i)]
    edges = {link: i for i, link in enumerate(links)}
    faces = []
    for x in points:
        for i, j in combinations(directions, 2):
            if x[i] == b or x[j] == b:
                continue
            boundary = {(x, i): 1, (step(x, i), j): 1,
                        (step(x, j), i): -1, (x, j): -1}
            row = {edges[k]: v for k, v in boundary.items() if k in edges}
            if row:
                faces.append(row)
    full = rank(faces)
    expected = 4 * b * (b - 1)**3 - (b - 1)**4
    require(full == expected, "relative curl rank")
    # A second grid cuts one interior plane in each direction.
    c = b // 2
    frozen = {e for (x, i), e in edges.items()
              if any(x[j] == c for j in directions if j != i)}
    remain = rank(({e: v for e, v in row.items() if e not in frozen}
                   for row in faces))
    # On this cut the active links are those of 16 rectangular cells.
    def rectangle(lengths):
        def multiply(values):
            p = 1
            for a in values:
                p *= a
            return p
        return (sum(lengths[i] * multiply(lengths[j]-1 for j in directions if i != j)
                    for i in directions) - multiply(a-1 for a in lengths))
    independent = sum(rectangle(L) for L in product((c, b-c), repeat=4))
    require(remain == independent, "cut curl rank")
    require(0 < full - remain <= len(frozen), "lost-column upper")
    require(independent != full, "a missing second grid must fail")
    return full, remain, len(frozen)


def dot(x, y):
    return sum(u*v for u, v in zip(x, y))


def split_test(b):
    # Projection which averages adjacent pairs straddling cell boundaries.
    # K is 3/2 times its entrywise square. Every row sum is 3/4.
    n = 2*b
    partner = lambda i: (i+1 if i % 2 else i-1) % n
    def K(x):
        return [F(3, 8) * (u + x[partner(i)]) for i, u in enumerate(x)]
    v = [1]*b + [0]*b
    kv = K(v)
    err = [a - F(3, 4)*z for a, z in zip(kv, v)]
    require(dot(err, err)/dot(v, v) == F(9, 16*b), "boundary order")
    # A residual with zero sum per cell can still have nonzero covariance.
    d = [1, -1] + [0]*(n-2)
    require(dot(v, d) == 0 and dot(kv, d) != 0, "false exact independence")
    original = [a+z for a, z in zip(v, d)]
    diff = dot(original, K(original)) - dot(v, kv) - dot(d, K(d))
    require(diff == 2 * dot(kv, d) != 0, "fresh noise is an approximation")
    # A matrix with cross-cell mass of order b defeats the boundary gain.
    far = [F(3, 8)*(x+v[(j+b) % n]) for j, x in enumerate(v)]
    err_far = [a-F(3, 4)*z for a, z in zip(far, v)]
    require(dot(err_far, err_far)/b == F(9, 32) > dot(err, err)/b,
            "macroscopic jumps cannot be counted as a boundary")


def margins(D):
    threshold = F(3, 7)*D
    gamma = F(99, 100)*threshold
    gap = (D-gamma)/2 - 2*gamma/3
    a = gamma/3 + gap/8
    h = 2*gamma/3 + gap/2
    epsilon = gap/100
    costs = [gamma - (3-epsilon)*a, (gamma+(1+epsilon)*a)/2-h,
             gamma - (1-epsilon)*a-h, 2*h+gamma-D]
    require(all(z < 0 for z in costs), "strict smoothing margins")
    require((D-threshold)/2 == 2*threshold/3, "endpoint must lose slack")


def controls():
    # The latent fair sign has weight 1/sqrt(N) in each of N cells.
    for root in (3, 10, 31):
        n = root**2
        coefficient = F(1, root)
        require(coefficient**2 == F(1, n), "single-cell excess")
        require(n*coefficient**2 == 1, "coherent sign recovery")
        require(n*coefficient**4 != 1, "independent sign substitution")
    # Powers of the actual two-state stochastic transition on the sign.
    m = 23
    for j in (1, 2, m):
        keep = F(m*j, m*j+1)
        x, y = F(1), F(-1)
        for _ in range(m):
            redraw = (x+y)/2
            x, y = (keep*x + (1-keep)*redraw, keep*y + (1-keep)*redraw)
        require(1-F(1, j) <= x <= F(j, j+1) and y == -x,
                "positive and collapsing physical rates")
    # In the dyadic band argument D^4 = 1/epsilon, with bound D^-1.
    for D in (2, 8, 64):
        eps = F(1, D**4)
        require(D**2 * (F(1, D**4)+eps) == F(2, D**2), "band scaling")
        require(D**2 * (F(1, D**2)+eps) > F(2, D**2),
                "using a two-dimensional grid would not suffice")


if __name__ == "__main__":
    for side in (3, 4):
        print("curl side, full rank, cut rank, frozen links", side, *curl_test(side))
    for side in (4, 8, 32):
        split_test(side)
    for power in (F(1, 200), F(1, 320)):
        margins(power)
    controls()
    print("PS269 exact finite controls passed")
