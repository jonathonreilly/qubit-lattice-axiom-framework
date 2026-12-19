"""OA63. Exact finite combinatorial and algebraic diagnostics, Python 3."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import acosh, comb, exp, log, sqrt

# Two-state algebra, not a truncation argument for SU(2).
states = range(2)
pairs = list(product(states, repeat=2))
eye = (1, 0, 0, 1)
disk = (7, 3, 3, 5)
cut = (1, 0, 0, 0)


def mult(a, b):
    return tuple(sum(a[2*i+k] * b[2*k+j] for k in states) for i, j in pairs)


def direct(k, removed):
    m = disk
    for i in range(1, k):
        m = mult(mult(m, cut if i in removed else eye), disk)
    return m


def power(k):
    return direct(k, set())


def normalized(m):
    return tuple(Q(m[2*i+j], (i+1)*(j+1)*m[0]) for i, j in pairs)


def endpoints(i, r):
    a, b = normalized(power(i)), normalized(power(r))
    return tuple(a[2*x]*b[y] for x, y in pairs)


def terms(k, mode):
    if mode == "direct":
        for flags in product(states, repeat=k-1):
            removed = {i+1 for i, b in enumerate(flags) if b}
            yield direct(k, removed), (-1)**len(removed)
        return
    yield normalized(power(k)), 1
    if mode == "difference":
        yield endpoints(k-1, k-1), -1
        for i in range(1, k-1):
            yield endpoints(i, k-i-1), 1
            yield endpoints(i, k-i), -1
            yield endpoints(k-1, k-i-1), -1
            yield endpoints(k-1, k-i), 1
    else:
        for i in range(1, k):
            yield endpoints(i, k-i), -1
            if i < k-1 and mode != "omit_adjacent":
                yield endpoints(i, k-i-1), 1


def density(left, right, matrices, perm):
    z = zz = 0
    for a, b in pairs:
        v = left[a]*right[b]
        for m in matrices:
            v *= m[2*a+b]
        z += v
    for a, b, c, d in product(states, repeat=4):
        v = left[a]*right[b]*left[c]*right[d]
        for m, shift in zip(matrices, perm):
            v *= m[2*a+(d if shift else b)]*m[2*c+(b if shift else d)]
        zz += v
    return Q(z*z, zz)


def theta(mode, perm=(0, 0, 1)):
    # Arbitrary positive endpoint weights plus the absent patch option.
    # For the raw transfer remove the three dimension factors at each end.
    a, b = (3, 7), (5, 4)
    if mode == "direct":
        a, b = (24, 7), (40, 4)
    signed = Counter()
    for u, v in pairs:
        left, right = (a if u else (1, 0)), (b if v else (1, 0))
        for t in product(*(terms(k, mode) for k in (4, 3, 3))):
            ratio = density(left, right, [x[0] for x in t], perm)
            signed[ratio] += (-1)**(u+v)*t[0][1]*t[1][1]*t[2][1]
    out = Q(1)
    for ratio, count in signed.items():
        out *= ratio**count
    return out, {x: y for x, y in signed.items() if y and x != 1}


def comps(n, k):
    for t in combinations(range(1, n), k-1):
        ends = (0, *t, n)
        yield tuple(b-a for a, b in zip(ends, ends[1:]))


def paths(B, r):
    words = set()
    for ts, east, west in product(comps(B, r), comps(B//2, r//2),
                                  comps(B//2, r//2)):
        x = t = 0
        visited = set()
        word = []
        for i, length in enumerate(ts):
            sign = (-1)**i
            width = (east if i % 2 == 0 else west)[i//2]
            for dx, dt in [(0, 1)]*length+[(sign, 0)]*width:
                visited.add((x % B, t % B))
                word.append((dx, dt))
                x += dx
                t += dt
        assert len(visited) == 2*B and x == 0 and t == B
        assert sum(a != b for a, b in zip(word, word[1:] + word[:1])) == 2*r
        words.add(tuple(word))
    expected = comb(B-1, r-1)*comb(B//2-1, r//2-1)**2
    assert len(words) == expected
    return expected


def run():
    a = theta("direct")
    assert a == theta("collapsed") == theta("difference")
    assert a[0] != 1 and a[0] != theta("omit_adjacent")[0]
    assert theta("direct", (0, 0, 0))[0] == 1
    assert theta("direct", (1, 1, 0)) == a
    print("theta exact signed odds", len(a[1]), "distinct nonunit terms",
          "sign of log", 1 if a[0] > 1 else -1)
    print("mutations omitting adjacent cuts and erasing sheet crossing detected")
    for j in range(1, 75):
        for l in range(1, 75):
            labels = range(abs(j-l)+1, j+l, 2)
            assert sum(labels) == j*l
            if l >= j:
                assert 4*sum(b for b in labels if b <= l) >= j*l
    print("dimension identities through 74 and simple based paths", paths(12, 4))
    # Floating asymptotic controls only, no numerical Wilson input.
    for H in (10**2, 10**4, 10**6):
        print("H", H, "Gaussian gap times sqrt(H)",
              format(2*sqrt(H)*acosh(1+2/H), ".8g"))
    for B in (8, 32, 128):
        g = 1
        pressure_floor = -log(1-exp(-1))*B**-3
        massive_proxy = B**-3*exp(-g*B/sqrt(2))
        r = exp(-1/B)
        print("B", B, "massless count scale, massive scale, collapsing defect",
              *(format(z, ".6g") for z in (pressure_floor, massive_proxy,
                                          2*log(1+r)-log(1+r*r))))


if __name__ == "__main__":
    run()
