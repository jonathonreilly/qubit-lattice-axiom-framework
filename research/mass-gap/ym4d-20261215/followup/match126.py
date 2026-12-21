"""FD126 finite checks. Requires the adjacent match125.py for its cubical cells."""
from collections import defaultdict
from fractions import Fraction as Fr
from itertools import product
from math import log
from match125 import cells, boundary, surface, level, grow, solve


def free_flip():
    # An actual 4D cubical collar of sides 1, 3 and 5 as in match125.
    edges = {e: 1 << i for i, e in enumerate(cells(1))}
    faces = set(cells(2))
    wall = [{p for p in faces if surface(p, r)} for r in (0, 1, 2)]
    outer = {p for p in faces if level(p) == 2} | wall[1]
    inc = {p: sum(edges[e] for e in boundary(p)) for p in faces}
    cubes = [set(boundary(c)) for c in cells(3)
             if level(c) == 2 or surface(c, 1)]
    marks = sum(edges[((0, -j, 0, 0), (0,))] for j in (0, 1, 2))

    def curl(bits):
        return {p for p, row in inc.items() if (row & bits).bit_count() % 2}
    target = grow(curl(marks) & outer, wall[2], cubes)
    assert target & wall[1] and target & wall[2]
    cap = next(v for e, v in edges.items() if surface(e, 1)
               and curl(v) & wall[1] == target & wall[1])
    equations = [(inc[p], int(p in target)) for p in sorted(outer)]
    equations += [(v, int(v == cap)) for e, v in edges.items() if surface(e, 1)]
    equations += [(v, 0) for e, v in edges.items()
                  if level(e) < 2 and not surface(e, 1)]
    flip = solve(equations)
    assert flip is not None and curl(flip) & outer == target
    assert not any(v & flip for e, v in edges.items() if surface(e, 0))
    assert len(curl(flip) - outer) <= 6 * cap.bit_count()
    # A fixed outer wall would make this primitive impossible.
    assert solve(equations + [(v, 0) for e, v in edges.items()
                              if surface(e, 2)]) is None
    # Haar is not sampled. Test center fields with action in {0,2} per face.
    improving = 0
    spectators = [edges[((0, j, 2, 2), (0,))] for j in (0, 1, 2, 3)]
    for bits in product((0, 1), repeat=6):
        v = sum(f * b for f, b in zip(spectators, bits))
        v ^= marks * bits[4] ^ cap * bits[5]
        before, after = curl(v), curl(v ^ flip)
        change = 2 * (len(after & outer) - len(before & outer))
        h = 2 * len(before & target)
        assert change == 2 * len(target) - 2 * h
        assert 2 * (len(after) - len(before)) <= change + 12
        if 2*h > 3*len(target):
            improving += 1
            assert change < -len(target)
    assert improving
    print("free flip: target faces, cap size, high-cost cases",
          len(target), cap.bit_count(), improving)


def posterior():
    # All probabilities rational. X is rare and correlated with a remote bit E.
    # The actual conditional depends on E. The replacement uses A alone.
    eps, rare = Fr(1, 500), Fr(1, 2**20)
    p, q = {}, {}
    for e, a, x in product(range(2), repeat=3):
        g = rare*(1+a)
        r = g*(1 + (2*e-1)*eps*(1+a))
        p[x, a, e] = (r if x else 1-r)/4
        q[x, a, e] = (g if x else 1-g)/4
    eta = 3*eps
    assert sum(p.values()) == sum(q.values()) == 1
    for x, e in product(range(2), repeat=2):
        diff = sum(abs(p[x, a, e]-q[x, a, e]) for a in range(2))
        mass = sum(p[x, a, e] for a in range(2))
        assert 0 < diff <= eta*mass
    # Charge both an interacting input weight and a correlated exterior weight.
    law = []
    for ref in (p, q):
        un = {}
        for u, v in product(ref, repeat=2):
            x, a, e = u
            y, b, f = v
            weight = (1+int(x == y == 1)/rare**2)*(1+7*int(e == f))
            un[(x, y), (a, b), (e, f)] = ref[u]*ref[v]*weight
        norm = sum(un.values())
        law.append({k: x/norm for k, x in un.items()})
    def marg(table, *which):
        out = defaultdict(Fr)
        for key, val in table.items():
            out[tuple(key[i] for i in which)] += val
        return out
    t, u = law
    ae, xa, a = marg(t, 1, 2), marg(t, 0, 1), marg(t, 1)
    other = marg(u, 1, 2)
    info = sum(float(m)*log(m*a[b,]/(ae[b, e]*xa[x, b]))
               for (x, b, e), m in t.items())
    cond = sum(float(m)*log(m*other[b, e]/(ae[b, e]*u[x, b, e]))
               for (x, b, e), m in t.items())
    joint = sum(float(m)*log(m/u[k]) for k, m in t.items())
    assert 0 < info <= cond <= joint < 2*(2+log(2))*eta
    # Condition independent fair bits on equality. Product decoding is false.
    cost = sum(0.5*log(0.5/0.25) for _ in range(2))
    assert cost == log(2)
    # When X=E is a hidden rare bit, even its exact prior as a decoder fails.
    restricted_error = rare-rare**2 + rare*(1-rare)
    assert restricted_error > rare
    print("tilted information, decoder cost, joint cost", info, cond, joint)


if __name__ == "__main__":
    free_flip()
    posterior()
