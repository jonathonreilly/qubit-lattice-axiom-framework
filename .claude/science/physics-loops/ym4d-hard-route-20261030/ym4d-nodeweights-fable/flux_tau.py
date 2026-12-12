# Sector-1 U(1) phases of the constant-flux exterior of row 2130 on the edges of G, in units of t.
# Run: python3 -I flux_tau.py
# tau(v, w) = minus the phase of the plaquette of the edge, oriented so that v runs from its X end to its Y end
# (row 2130: in the diagonal quaternion plane R_vw x_w / x_v is the oriented plaquette phase or its inverse).
# Checks: antisymmetry; the six factors at each node are 0, 0, +1, -1, +1, -1; each four-cycle of G has
# total phase +-4 (row 2130: class angle 4t); the hexagon of every elementary cube has total phase 0
# (row 2128, I13: its trace is 4 for every exterior).
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from graph import colour, add

LAM = {0: 0, 1: 1, 2: 1, 3: 0}

def direction(z, i):
    """+1 if the X end of the selected link (z, i) is its base z."""
    sigma = LAM[i] ^ (1 if colour(z, i) == 1 else 0)
    even_base = (sum(z) % 2 == 0)
    x_is_even_end = (sigma == 0)
    return 1 if x_is_even_end == even_base else -1

def flux(a, b):
    return 1 if (a ^ b) in (1, 2) else 0

def nb_tau(z, i):
    """list of (neighbour, tau) for the six plaquettes at the selected link (z, i)."""
    out = []
    for j in range(4):
        if j == i:
            continue
        for side, base in ((1, z), (-1, add(z, j, -1))):
            links = [(base, i), (base, j), (add(base, i), j), (add(base, j), i)]
            sel = [l for l in links if colour(*l) in (0, 1) and l != (z, i)]
            assert len(sel) == 1
            sgn = 1 if j > i else -1          # side +1: orientation (i then j) has flux +f when i < j
            phi = direction(z, i) * side * sgn * flux(i, j)
            out.append((sel[0], -phi))
    return out

if __name__ == "__main__":
    import itertools
    ok = True
    box = list(itertools.product(range(-1, 3), repeat=4))
    for z in box:
        for i in range(4):
            if colour(z, i) not in (0, 1):
                continue
            nt = nb_tau(z, i)
            ok &= sorted(t for _, t in nt) == [-1, -1, 0, 0, 1, 1]
            for w, t in nt:
                back = dict(nb_tau(*w))
                ok &= back[(z, i)] == -t
    print("antisymmetry and node factors:", ok)
    # cycles through the root
    root = ((0, 0, 0, 0), 0)
    four = []; six = {}
    def rec(path, tot):
        v = path[-1]
        for w, t in nb_tau(*v):
            if len(path) >= 2 and w == path[-2]:
                continue
            if w == root and len(path) in (4, 6):
                (four if len(path) == 4 else six.setdefault(tot + t, [])).append(tot + t) if len(path) == 4 else six.setdefault(tot + t, []).append(1)
                continue
            if w in path or len(path) == 6:
                continue
            rec(path + [w], tot + t)
    rec([root], 0)
    print("four-cycle words at the root, phases:", sorted(four))
    print("six-cycle words at the root by phase:", {k: len(v) for k, v in sorted(six.items())})
