"""Check LY132i at the actual first interface and CN132i surface weights."""

from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import prod
from random import Random
import sys

from links import GROUP, budget, h, inv, mul


def word(a, b, c, d):
    return h(mul(mul(a, b), inv(mul(d, c))))


def layer(n, rng):
    b = 2*n
    sites = list(product((0, 1), range(n), range(b), range(b)))
    spins = {i: rng.choice(GROUP) for i in sites}
    gauge = {i: rng.choice(GROUP) for i in sites}

    def link(x, z, zp, value=1):
        return mul(mul(gauge[x, *z], value), inv(gauge[x, *zp]))

    def edge(r, z):
        return mul(mul(gauge[0, *z], spins[r, *z]), inv(gauge[1, *z]))

    def full(change, remote):
        # Twice the part of the Wilson action using the layer.
        mixed = space = 0
        for r, t, y, w in sites:
            z = t, y, w
            tp = (t+1) % n
            end = tp, y, w
            shift = (tp == 0 and change) or (tp == n//2 and remote)
            mixed += 2*word(edge(r, z), link(1, z, end),
                            edge(r ^ shift, end), link(0, z, end))
            for zp in ((t, (y+1) % b, w), (t, y, (w+1) % b)):
                # Simultaneous gauge on the two replicas makes the tangential
                # links equal across sheets. Both terminal normals are switched.
                for sheet in (r, r ^ ((t == 0 and change) or (t == n//2 and remote))):
                    space += word(edge(sheet, z), link(1, z, zp),
                                  edge(sheet, zp), link(0, z, zp))
        return mixed+space

    def dot(a, c):
        return (1 if a == c else -1) if abs(a) == abs(c) else 0

    # Rebuild from spins with periodic boundaries on the adjoining arcs.
    for remote in (False, True):
        cost = 0
        for r, t, y, w in sites:
            i = r, t, y, w
            for j in ((r, t, (y+1) % b, w), (r, t, y, (w+1) % b),
                      (r ^ (remote and t == n//2-1), (t+1) % n, y, w)):
                cost += 1-dot(spins[i], spins[j])
        start = full(False, remote)
        assert start == 2*cost
        signal = sum((1 if r == s else -1)*dot(spins[r, n-1, y, w], spins[s, 0, y, w])
                     for r, s, y, w in product((0, 1), (0, 1), range(b), range(b)))
        assert 2*signal == full(True, remote)-start and signal != 0
    # Follow the starred circle and check the two displacements.
    orbit = []
    r = 0
    for j in range(2*n):
        t = j % n
        r ^= t == n//2
        orbit.append((r, t))
    assert len(set(orbit)) == 2*n
    assert orbit.index((1, 0))-orbit.index((1, n-1)) == 1
    assert orbit.index((1, n-1))-orbit.index((0, 0)) == n-1


def surface(n):
    # On Q8 choose q(g)=2*Tr(g). Average k=1+q is not needed.
    def q(g):
        return 4*(1-h(g))
    # Tree gauge on a cube surface leaves five independent face words.
    # The last oriented face is inverse to their ordered product.
    sphere = 0
    for entries in product(GROUP, repeat=5):
        x = 1
        for v in entries:
            x = mul(x, v)
        sphere += prod(q(v) for v in entries)*q(inv(x))
    assert F(sphere, 8**5) == 4
    # On a winding tube the residual word is a commutator of two generators.
    walks = Counter({1: 1})
    for _ in range(4*n-1):
        nxt = Counter()
        for g, v in product(walks, GROUP):
            nxt[mul(g, v)] += walks[g]*q(v)
        walks = nxt
    torus = 0
    for a, c in product(GROUP, repeat=2):
        comm = mul(mul(a, c), inv(mul(c, a)))
        torus += sum(w*q(mul(inv(g), comm)) for g, w in walks.items())
    assert F(torus, 8**(4*n+1)) == 1
    assert F(sum(w*q(inv(g)) for g, w in walks.items()), 8**(4*n-1)) == 4


if __name__ == "__main__":
    budget()
    rng = Random(343)
    for n in (4, 6, 8):
        layer(n, rng)
        surface(n)
    print("6 fixed layer action comparisons, both closing halves")
    print("3 starred orbits gave displacements 1 and n-1")
    print("3 Q8 sphere and tube coefficients, missing commutators detected")
    print("nice, peak RSS bytes", budget(), file=sys.stderr)
