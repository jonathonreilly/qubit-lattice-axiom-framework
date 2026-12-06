"""Row 2244 geometry check (guide only).

Implements the finest-stage anchor/tree rule of row 2073 (gap-forml3, eq. (5)):
anchor a(v) = round every coordinate down to even; parent of a vertex with an odd
coordinate = v - e_i for the smallest odd direction i. For a non-tree edge e=(v,w)
with a(v)=a(w) the stored loop is P_v U_e P_w^{-1}. We list the loop as a vertex
path after cancelling backtracks, and the cells (side N) containing the edge.
"""
import itertools

N = 8  # fine links per cell side (any N >= 8 even works the same)

def anchor(v):
    return tuple(c - (c % 2) for c in v)

def parent(v):
    for i, c in enumerate(v):
        if c % 2:
            u = list(v); u[i] -= 1
            return tuple(u)
    return None

def tree_path(v):
    """vertex path from anchor to v along the tree"""
    path = [v]
    while parent(path[-1]) is not None:
        path.append(parent(path[-1]))
    return list(reversed(path))

def is_tree_edge(v, w):
    return parent(w) == v or parent(v) == w

def loop(v, w):
    assert anchor(v) == anchor(w)
    p = tree_path(v) + list(reversed(tree_path(w)))
    # cancel backtracks a->b->a
    out = []
    for x in p:
        if len(out) >= 2 and out[-2] == x:
            out.pop()
        elif out and out[-1] == x:
            continue
        else:
            out.append(x)
    return out

def cells_containing_edge(v, w):
    """cells (multi-index c, cube [cN,(c+1)N]^4) containing the closed edge"""
    d = [i for i in range(4) if v[i] != w[i]][0]
    lo = min(v[d], w[d])
    choices = []
    for i in range(4):
        if i == d:
            choices.append([lo // N])
        else:
            x = v[i]
            choices.append([x // N - 1, x // N] if x % N == 0 else [x // N])
    return list(itertools.product(*choices))

def report(name, v, w):
    print(name, "edge", v, "->", w)
    print("  tree edge:", is_tree_edge(v, w), " anchors:", anchor(v), anchor(w))
    lp = loop(v, w)
    print("  reduced loop:", lp)
    print("  cells containing edge:", len(cells_containing_edge(v, w)), cells_containing_edge(v, w))
    return lp

r1 = report("r1 (ridge)", (3, 2, 0, 0), (3, 3, 0, 0))
r2 = report("r2 (face) ", (3, 2, 0, 1), (3, 3, 0, 1))
# path of stacked (1,2) records along z4 at (z1,z2)=(2,2): visiting-set sizes
print("stacked path visiting-set sizes:",
      [len(cells_containing_edge((3, 2, 0, k), (3, 3, 0, k))) for k in range(0, N + 1)])
print("stacked path loop lengths (after backtrack cancel, closed path vertices):",
      [len(loop((3, 2, 0, k), (3, 3, 0, k))) - 1 for k in range(0, N + 1)])
