"""CR291 checks: rational finite controls. No Wilson samples or claimed gap test."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
from math import comb, factorial, prod


def haar_characters():
    # Coefficients of exp(b cos u), integrating sin u sin((l+1)u).
    # Cosine moments from expanding (z + 1/z)^n, Bessel from its power series.
    def fourier(n, j):
        if n < j or (n-j) % 2:
            return 0
        return Q(comb(n, (n-j)//2), 2**n * factorial(n))

    def bessel(n, j):
        if n < j or (n-j) % 2:
            return 0
        k = (n-j)//2
        return Q(1, 2**n * factorial(k) * factorial(j+k))

    for l in range(10):
        for n in range(18):
            actual = (fourier(n, l)-fourier(n, l+2))/Q(l+1)
            target = 2*bessel(n+1, l+1)
            assert actual == target
            if n == l and l:
                assert fourier(n, l)-fourier(n, l+2) != target


signs = (1, -1)
width = 4
rows = list(product(signs, repeat=width))
t, delta, d = Q(1, 2), Q(99999, 100000), Q(1, 4)


def raw(a, b, x, y):
    return (1 if a == 1 else d)*(1 if b == 1 else d)*prod(
        (1+a*delta*u)*(1+t*u*v)*(1+b*delta*v)/4 for u, v in zip(x, y))


def normalized(weights):
    z = sum(weights.values())
    return {k: v/z for k, v in weights.items()}


joint = normalized({(a, b, x, y): raw(a, b, x, y)
                    for a, b, x, y in product(signs, signs, rows, rows)})
pair = defaultdict(Q)
table = defaultdict(Q)
for (a, b, x, y), w in joint.items():
    pair[x, y] += w
    table[a, b] += w


def conditional(law, key, val):
    numerator, mass = defaultdict(Q), defaultdict(Q)
    for omega, weight in law.items():
        k = key(*omega)
        numerator[k] += weight*val(*omega)
        mass[k] += weight
    return {k: numerator[k]/mass[k] for k in mass}


def transfer(f):
    return conditional(pair, lambda x, y: x, lambda x, y: f[y])


def mean(f):
    return sum(w*f[x] for (x, y), w in pair.items())


def norm(f):
    return mean({x: v*v for x, v in f.items()})


def record(x, y, mask):
    return tuple(v if (mask >> i) & 1 else u
                 for i, (u, v) in enumerate(zip(x, y)))


def prediction(f, mask, law=pair):
    return conditional(law, lambda x, y: record(x, y, mask), lambda x, y: f[x])


def pull(g, mask, right=False, law=pair):
    return conditional(law, lambda x, y: y if right else x,
                       lambda x, y: g[record(x, y, mask)])


def move(g, start, finish):
    return conditional(pair, lambda x, y: record(x, y, finish),
                       lambda x, y: g[record(x, y, start)])


def scalar(f, g, mask):
    return sum(w*f[z]*g[z] for (x, y), w in pair.items()
               for z in [record(x, y, mask)])


def centered(f):
    mu = mean(f)
    return {x: v-mu for x, v in f.items()}


def signs_and_leakage(f):
    r = 1-sum(table[a, -a]/(table[a, -a]+table[a, a]) for a in signs)
    p = ((1-delta**2*t)/(1+delta**2*t))**width/d
    assert table[1, -1]/table[1, 1] == d*d*p
    assert table[-1, -1]/table[1, 1] == d*d
    assert r == 1-p/(1+p)-d*d*p/(1+d*d*p)
    assert r != 1-2*p/(1+p) and p < Q(1, 2)
    by_sign = conditional(joint, lambda a, b, x, y: a, lambda a, b, x, y: f[x])
    both = conditional(joint, lambda a, b, x, y: (a, b), lambda a, b, x, y: f[x])
    V = sum(w*(f[x]-by_sign[a])**2 for (a, b, x, y), w in joint.items())
    Z2 = sum(w*(both[a, b]-by_sign[a])**2 for (a, b), w in table.items())
    assert sum(w*by_sign[a]*by_sign[b] for (a, b), w in table.items()) == r*(norm(f)-V)
    chi = []
    for a in signs:
        densities = {}
        for b in signs:
            marg = defaultdict(Q)
            for (l, j, x, y), w in joint.items():
                if (l, j) == (a, b):
                    marg[x] += w/table[a, b]
            densities[b] = marg
            for x in rows:
                assert marg[x] == prod((1+a*delta*u)*(1+b*delta*t*u)
                                       / (2*(1+a*b*delta**2*t)) for u in x)
        chi.append(sum((densities[-a][x]-densities[a][x])**2/densities[a][x]
                       for x in rows))
    assert 0 < Z2 <= 2*p*max(chi)*V
    cross = sum(w*(both[a, b]-by_sign[a])*by_sign[b] for (a, b), w in table.items())
    assert cross**2 <= (1-r**2)*(norm(f)-V)*Z2
    assert 0 < abs(cross)
    # An antisymmetric direction carried by the two latent labels.
    h = conditional(joint, lambda a, b, x, y: x, lambda a, b, x, y: (a-b)//2)
    assert norm(h) < p*sum(table[a, -a] for a in signs)


def predictor_and_sweep(f):
    next_f = transfer(f)
    for mask in range(1 << width):
        g = prediction(f, mask)
        x_read, y_read = pull(g, mask), pull(g, mask, right=True)
        assert y_read == next_f
        D = 2*scalar(g, g, mask)-norm(x_read)-norm(y_read)
        residual = norm({x: f[x]-x_read[x] for x in rows})
        assert D == norm(f)-norm(next_f)-residual
        assert 0 <= norm(x_read)-norm(transfer(x_read)) <= 2*D
    # Alter the density on the two hidden coordinates of cut 0011.
    mask = 3
    bad = normalized({(x, y): w*(1+Q(x[0]*y[2], 3)) for (x, y), w in pair.items()})
    opposite = pull(prediction(f, mask, bad), mask, right=True, law=bad)
    assert opposite != conditional(bad, lambda x, y: y, lambda x, y: f[x])
    g = prediction(f, mask)
    updated = g
    for _ in range(2):
        for i in range(width):
            neighbor = mask ^ (1 << i)
            updated = move(move(updated, mask, neighbor), neighbor, mask)
    loss = scalar(g, g, mask)-scalar(g, updated, mask)
    aggregate = move(move(g, mask, 15), 15, mask)
    assert scalar(g, aggregate, mask) == norm(next_f)
    assert 0 < loss < scalar(g, g, mask)-scalar(g, aggregate, mask)
    assert 0 < loss < norm(f)-norm(transfer(transfer(f)))


def witness_switch():
    # Enumerate two junctions, allowing either side at each transition.
    for bits in product(signs, repeat=4):
        for side in product((0, 1), repeat=3):
            left, right = bits[:2], bits[2:]
            if left[side[1]] != right[side[1]]:
                continue
            endpoint = (left[side[0]]-right[side[2]])**2
            cost = sum((readout[i]-readout[j])**2
                       for readout, i, j in zip((left, right), side, side[1:]))
            assert endpoint <= cost
    # A forced switch with perfectly consistent decoders on each side.
    left, right, side = (1, -1), (1, -1), (0, 1, 1)
    assert left[side[1]] == right[side[1]] and left[side[0]] != right[side[2]]


def wilson_geometry():
    for side in range(4, 11):
        def edge(x, a, b, j):
            return (x % side, a % side, b % side, j)

        def chosen(repair_seam):
            return {edge(x, 2*i, 2*j, 3) if repair_seam and side % 2 and x == side-1
                    else edge(x, 2*i, 2*j+(x % 2), 2)
                    for x in range(side) for i in range(side//2) for j in range(side//2)}

        def at_most_one(free):
            for x, a, b in product(range(side), repeat=3):
                f23 = {edge(x, a, b, 2), edge(x, a, b+1, 2),
                       edge(x, a, b, 3), edge(x, a+1, b, 3)}
                if len(f23 & free) > 1:
                    return False
                for j in (2, 3):
                    if {edge(x, a, b, j), edge(x+1, a, b, j)} <= free:
                        return False
            return True

        assert at_most_one(chosen(True))
        assert at_most_one(chosen(False)) == (side % 2 == 0)
        assert len(chosen(True)) == side*(side//2)**2


def harmonic_bounds():
    # Rigorous intervals from positive Bessel series. Beyond k=80 the
    # successive-term ratio is bounded by the first ratio in that tail.
    def bessel_interval(j, z):
        term = (z/2)**j / factorial(j)
        total = term
        for k in range(1, 81):
            term *= Q(z*z, 4*k*(j+k))
            total += term
        ratio = Q(z*z, 4*81*(j+81))
        assert 0 < ratio < 1
        return total, total+term*ratio/(1-ratio)

    def bounds(j, z):
        small, large = bessel_interval(j, z)
        left, right = bessel_interval(j+1, z)
        return left/large, right/small

    for j in range(1, 9):
        for z in (Q(1, 2), Q(5, 2), Q(7)):
            low, high = bounds(j, z)
            lower, upper = bounds(j, 6*z)
            assert 1/(1+2*(j+1)/z) <= low <= high < lower <= upper
            assert upper <= 1/(1+(j+Q(1, 2))/(6*z))
            assert upper**16 <= low
            assert 16*(j+Q(1, 2)) >= 12*(j+1)
    assert 15*(1+Q(1, 2)) < 12*(1+1)
    assert Q(79, 32*64) > Q(1, 32)


if __name__ == "__main__":
    haar_characters()
    base = centered({x: Q(int(x[0] == -1)) for x in rows})
    late = transfer(transfer(base))
    assert norm(late) > norm(base)/2
    signs_and_leakage(late)
    predictor_and_sweep(late)
    witness_switch()
    wilson_geometry()
    harmonic_bounds()
    print("CR291: character coefficients, sign leakage, cut identities, finite returns, Wilson geometry and harmonic bounds verified.")
