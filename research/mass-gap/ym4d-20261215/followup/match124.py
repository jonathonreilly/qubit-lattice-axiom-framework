"""Finite combinatorial and probability tests for CF124. Standard library."""
from fractions import Fraction as Q
from itertools import product


def components(mask, neighbors):
    """Connected components by flood fill in a fixed finite graph."""
    result = []
    while mask:
        part = mask & -mask
        while True:
            grown = part
            for i, adj in enumerate(neighbors):
                if part & (1 << i):
                    grown |= adj & mask
            if part == grown:
                break
            part = grown
        result.append(part)
        mask ^= part
    return result


def check_exchange():
    # Two by four grid, inner wall on the left, outer on the right.
    pts = list(product(range(2), range(4)))
    adj = [sum(1 << j for j, (a, b) in enumerate(pts)
               if abs(x-a)+abs(y-b) == 1) for x, y in pts]
    left, right = 0x11, 0x88
    parts = [components(x, adj) for x in range(256)]
    good = [all(c.bit_count() < 3 for c in pieces) for pieces in parts]
    selected = [sum(c for c in pieces if c & left) for pieces in parts]
    count = damaged = 0
    for u, v in product(range(256), repeat=2):
        if not (good[u] and good[v]):
            continue
        group = selected[u | v]
        if group & right:
            continue
        bits = group & (u ^ v)
        x, y = u ^ bits, v ^ bits
        assert good[x] and good[y]
        assert (x | y, x ^ y) == (u | v, u ^ v)
        assert (x & left, y & left) == (v & left, u & left)
        assert (x & right, y & right) == (u & right, v & right)
        assert selected[x | y] & (x ^ y) == bits
        count += 1
        wrong = selected[u ^ v]
        damaged += not (good[u ^ wrong] and good[v ^ wrong])
    # An explicit common defect at position 1 joins the two disagreements.
    u, v = 0b0011, 0b0110
    assert good[u] and good[v] and selected[u | v] == 7
    assert selected[u ^ v] == 1 and not good[v ^ 1]
    assert count > damaged > 0
    print("noncrossing good pairs, damaged by disagreement-only swap", count, damaged)


def check_paths():
    # Every face along the path lies in at least one replica's defect set.
    for k in (2, 3):
        d = k*k
        pairs = 0
        minimum = d
        for path in product((1, 2, 3), repeat=d):
            if any(all(value & bit for value in path[j:j+k])
                   for bit in (1, 2) for j in range(d-k+1)):
                continue
            counts = [sum(bool(value & bit) for value in path) for bit in (1, 2)]
            assert min(counts) >= k
            minimum = min(minimum, *counts)
            pairs += 1
        assert pairs and minimum == k
        print("K, good covering paths, minimum defects per replica", k, pairs, minimum)


def check_rare_and_rounding():
    # Rare reading supported on a successful flag, with the competing
    # conditional replica usually failing after the flag is forgotten.
    s, delta = Q(1, 2**22), Q(1, 2**10)
    law = [(1-s, 0, 1, 0), (s*delta, 1, 1, 2**16), (s*(1-delta), 1, 0, 0)]
    assert sum(p*f*f for p, a, g, f in law) == 1
    assert sum(p for p, a, g, f in law if not g)/(1-s*delta) <= s
    mean = sum(p*f for p, a, g, f in law if a)/s
    assert sum(p*(f-a*mean)*f for p, a, g, f in law) == 1-delta
    assert all(f == 2**16*a*g for p, a, g, f in law)
    # Success-cell mixture on a binary rare state. The two fine laws
    # have relative errors exactly +/- eps on its rare atom.
    eps = Q(1, 128)
    for j in (1, 8, 70):
        p, height = Q(1, 4**j), 2**j
        fine = [p*(1-eps), p*(1+eps)]
        assert sum(fine)/2 == p and p*height**2 == 1
        assert all(abs((1-q)/(1-p)-1) <= eps for q in fine)
        loss = sum(((q-p)*height)**2 for q in fine)/2
        assert loss == p*eps**2 <= eps**2
    print("error without flag", 1-delta, "relative rounding tests passed")


def check_controls():
    signs = (-1, 1)
    # The infinite product of these stationary rows contains rates
    # approaching zero. A single nonconstant coordinate at r=1 is static.
    for r in [Q(1, 2), Q(1)] + [1-Q(1, 2**j) for j in range(2, 12)]:
        p = {(x, a, y): (1+x*a*r)*(1+a*y*r)/8
             for x, a, y in product(signs, repeat=3)}
        assert sum(p.values()) == 1
        assert sum(x*y*w for (x, a, y), w in p.items()) == r**2
        for (x, a, y), w in p.items():
            assert w == 2*sum(p[x, a, z] for z in signs)*sum(p[z, a, y] for z in signs)
    for rare in [Q(1, 2), Q(1, 2**64)]:
        variance = sum(p*(i-rare)**2 for i, p in enumerate([1-rare, rare]))
        assert variance/(rare*(1-rare)) == 1
    print("visible gapped, vanishing-rate and static rows, invisible rare signs passed")


if __name__ == "__main__":
    check_exchange()
    check_paths()
    check_rare_and_rounding()
    check_controls()
