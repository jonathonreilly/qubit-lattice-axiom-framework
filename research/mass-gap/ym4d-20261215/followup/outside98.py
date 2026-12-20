"""OL98. Exact finite diagnostics, standard library. No Wilson sampling."""
from fractions import Fraction as F
from itertools import product
from math import prod


def infrared():
    # Independent coordinate count and energy identity on an even 3-torus.
    for s in (4, 6, 8, 12, 16):
        vertices = list(product(range(s), repeat=3))
        counts = [0] * (s // 2 + 1)
        edges = []
        for x in vertices:
            counts[max(min(a, s-a) for a in x)] += 1
            for d in range(3):
                y = tuple((a + (d == j)) % s for j, a in enumerate(x))
                edges.append((x, y))
        assert all(n <= 24*r*r+2 for r, n in enumerate(counts))
        assert sum(F(n, 16*r*r*s) for r, n in enumerate(counts) if r) <= F(13, 16)
        h = {(a, b, c): a*a+b*c-c for a, b, c in vertices}
        side = {x for x in vertices if x[0] < s//2}
        def energy(w):
            return sum((w[x]-w[y])**2 for x, y in edges)
        def duplicate(left):
            return {x: h[x if (x in side) == left else (s-1-x[0], *x[1:])]
                    for x in vertices}
        cut = sum((h[x]-h[y])**2 for x, y in edges if (x in side) != (y in side))
        assert cut > 0
        assert energy(duplicate(True))+energy(duplicate(False)) == 2*(energy(h)-cut)
    assert 1-4*F(13, 16*7) >= F(1, 2)
    print("IR shells and reflected field energies agree, omitting crossing loss fails")


def cycle():
    # Q8 exactly integrates degree <=2 at each SU(2) vertex by symmetry.
    # For identity spatial links Re(g_i g_j^-1) is the signed coordinate dot.
    q = list(product(range(4), (-1, 1)))
    masks = list(product((0, 1), repeat=4))
    sums = dict.fromkeys(masks, 0)
    for g in product(q, repeat=4):
        w = [u*v*(i == j) for (i, u), (j, v) in zip(g, g[1:]+g[:1])]
        for mask in masks:
            sums[mask] += prod(a for a, bit in zip(w, mask) if bit)
    moments = {k: F(v, len(q)**4) for k, v in sums.items()}
    assert all(v == {0: 1, 4: F(1, 64)}.get(sum(k), 0) for k, v in moments.items())
    z = F(1, 3)
    def likelihood(y):
        return sum(v*prod(z*a for a, keep in zip(y, mask) if keep)
                   for mask, v in moments.items())
    L = [likelihood(y) for y in product((-1, 1), repeat=4)]
    assert sum(L) == len(L)
    D = sum((l-1)**2 for l in L)/len(L)
    assert D == z**8/64**2 and D != z**8
    print("SU(2) cycle coefficient", moments[(1,)*4], "binary output chi-square", D)


def winding():
    # Exhaust a ladder with two periodic rows and one rung per site.
    # A subset admits vertex signs iff the cut sign restricted to it is a coboundary.
    s = 4
    edges = [(j, (j+1) % s+j//s*s, j % s == s-1) for j in range(2*s)]
    edges.extend((j, j+s, False) for j in range(s))
    def mismatch(bits):
        return sum(1 << i for i, (x, y, flip) in enumerate(edges)
                   if (((bits >> x) ^ (bits >> y)) & 1) != flip)
    masks = [mismatch(bits) for bits in range(1 << (2*s-1))]
    failures = [sub for sub in range(1 << len(edges))
                if all(sub & m for m in masks)]
    assert min(sub.bit_count() for sub in failures) == s
    assert sum(sub.bit_count() == s for sub in failures) == 2
    # Flipping one edge alone also makes a local square detect the sign.
    edges[0] = (*edges[0][:2], True)
    local = sum(1 << i for i in (0, s, 2*s, 2*s+1))
    assert local not in failures
    assert all(local & mismatch(k) for k in range(1 << (2*s-1)))
    print("Only the two shortest windings survive at size four, nonflat flip detected")


def rare():
    # Two inputs, an exceptional output cell with likelihood 4 or 0.
    p, d = F(1, 2**30), F(1, 2**10)
    prior, base = (p, 1-p), (d, 1-d)
    L = ((4, (1-4*d)/(1-d)), (0, 1/(1-d)))
    assert all(sum(a*b for a, b in zip(row, base)) == 1 for row in L)
    D = max(sum((a-1)**2*b for a, b in zip(row, base)) for row in L)
    f = (1-p, -p)
    var = p*(1-p)
    true = dropped = 0
    for j in range(2):
        m = sum(prior[i]*L[i][j] for i in range(2))
        b = sum(prior[i]*f[i]*L[i][j] for i in range(2))
        true += base[j]*b*b/m/var
        dropped += base[j]*b*b/var
    assert true == 4*d*(1-p)/(1-4*d*p)
    assert 8*D < 1 and true <= 8*D and true > 1000*dropped
    print("Rare output bound holds, replacing true denominator by reference fails")


def heat():
    # Return probability on the two signs gives the one-bit trace.
    for k in (5, 6, 7):
        n = 2**k
        B, m = 4*n*k, n**3
        for r in (1-F(1, n), 1-F(1, n*n), F(1)):
            same, flip = (1+r)/2, (1-r)/2
            for _ in range(k+2):
                same, flip = same**2+flip**2, 2*same*flip
            p = F(1)
            for _ in range(k):
                p = p*same+(1-p)*flip
            trace = 2*p
            assert trace-1 == r**B
            if r == 1-F(1, n):
                assert m*(trace-1) <= F(1, n)
            elif r < 1:
                assert trace-1 >= 1-F(4*k, n)
            else:
                assert trace == 2
    print("Gapped, massless and static bit traces separate at the same period")


if __name__ == "__main__":
    infrared()
    cycle()
    winding()
    rare()
    heat()
