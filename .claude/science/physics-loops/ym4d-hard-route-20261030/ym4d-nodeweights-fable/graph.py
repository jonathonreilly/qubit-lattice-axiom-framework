# Selected-link graph G of rows 2116/2118 (colour formula of Neon, row 2105; Carbon, row 2016).
# Run: python3 -I graph.py
# Nodes: positive links (z, i) of Z^4 whose colour is in the selected pair.
# Edges: one for each plaquette (joins its two selected links).
J = {0: 0, 1: 2, 2: 3, 3: 1}

def colour(z, i):
    c = i
    for j in range(4):
        if z[j] & 1:
            c ^= J[i ^ j]
    return c

def add(z, j, s=1):
    z = list(z); z[j] += s; return tuple(z)

def neighbours(z, i, pair=(0, 1)):
    """Six neighbours of the selected link (z, i) in G."""
    out = []
    for j in range(4):
        if j == i:
            continue
        for base in (z, add(z, j, -1)):
            links = [(base, i), (base, j), (add(base, i), j), (add(base, j), i)]
            cols = [colour(*l) for l in links]
            assert sorted(cols) == [0, 1, 2, 3]
            sel = [l for l, c in zip(links, cols) if c in pair]
            assert len(sel) == 2 and (z, i) in sel
            out.append(sel[0] if sel[1] == (z, i) else sel[1])
    assert len(set(out)) == 6
    return out

def table(pair=(0, 1)):
    """type (z mod 2, i) -> list of (dz, i') ; periodic under (2Z)^4."""
    T = {}
    for a in range(16):
        z = tuple((a >> k) & 1 for k in range(4))
        for i in range(4):
            if colour(z, i) in pair:
                T[(z, i)] = [(tuple(w[k] - z[k] for k in range(4)), i2) for (w, i2) in neighbours(z, i, pair)]
    return T

def closed_nb_words(m, root, pair=(0, 1)):
    """number of closed non-backtracking words of length m from root (also last-to-first NB), on Z^4."""
    T = table(pair)
    def nb(v):
        z, i = v
        key = (tuple(x & 1 for x in z), i)
        return [(tuple(z[k] + d[k] for k in range(4)), i2) for d, i2 in T[key]]
    # meet in the middle on arcs: count paths of length m/2 by (first step, last step, endpoint)
    h = m // 2
    from collections import Counter
    cnt = Counter()
    def dfs(v, prev, first, n):
        if n == h:
            cnt[(first, prev, v)] += 1
            return
        for w in nb(v):
            if w != prev:
                dfs(w, v, first if first is not None else w, n + 1)
    dfs(root, None, None, 0)
    # a closed word = two half paths p, q from root to the same endpoint e, with p's last node != q's last node
    # and p's first node != q's first node (cyclic non-backtracking at the root)
    tot = 0
    byend = {}
    for (f, l, e), c in cnt.items():
        byend.setdefault(e, []).append((f, l, c))
    for e, lst in byend.items():
        for f1, l1, c1 in lst:
            for f2, l2, c2 in lst:
                if f1 != f2 and l1 != l2:
                    tot += c1 * c2
    return tot

if __name__ == "__main__":
    T = table()
    print("types", len(T))
    root = sorted(T)[0]
    print("root", root)
    for m in (4, 6, 8, 10):
        print(m, closed_nb_words(m, root))
    print("expected from row 2128 table: 4 168 1428 29440")
