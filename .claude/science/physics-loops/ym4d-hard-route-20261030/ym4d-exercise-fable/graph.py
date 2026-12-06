"""Selected-link graph G of rows 2116/2118 on Z^4 (no periodic wrap), from Neon's colour formula.
Exact integer code. Run with python3 -I.  Node = (z0,z1,z2,z3,axis)."""
import hashlib
J = {0: 0, 1: 2, 2: 3, 3: 1}

def colour(z, i):
    c = i
    for j in range(4):
        if z[j] & 1:
            c ^= J[i ^ j]
    return c

def plaq_links(b, i, j):
    bi = list(b); bi[i] += 1
    bj = list(b); bj[j] += 1
    return [(tuple(b), i), (tuple(bi), j), (tuple(bj), i), (tuple(b), j)]

def link_hash(link):
    d = hashlib.sha256(repr(link).encode()).digest()
    return int.from_bytes(d[:16], 'big')

_adj = {}
def neighbours(node, pair=(0, 1)):
    """List of (neighbour node, (u1,u2) unselected links of the joining plaquette)."""
    key = (node, pair)
    if key in _adj:
        return _adj[key]
    z, i = node[:4], node[4]
    assert colour(z, i) in pair
    out = []
    for j in range(4):
        if j == i:
            continue
        for shift in (0, -1):
            b = list(z); b[j] += shift
            a, c = (i, j) if i < j else (j, i)
            links = plaq_links(tuple(b), a, c)
            cols = [colour(l[0], l[1]) for l in links]
            assert sorted(cols) == [0, 1, 2, 3], cols
            sel = [l for l, cc in zip(links, cols) if cc in pair]
            uns = [l for l, cc in zip(links, cols) if cc not in pair]
            assert len(sel) == 2 and (z, i) in sel
            other = sel[0] if sel[1] == (z, i) else sel[1]
            out.append((other[0] + (other[1],), tuple(uns)))
    assert len({o[0] for o in out}) == 6
    _adj[key] = out
    return out

class Indexed:
    """Integer-indexed lazy adjacency with a 128-bit linear (XOR) hash of the mark.
    Equal marks give equal hashes, so hash classes can only merge mark classes."""
    def __init__(self, pair=(0, 1)):
        self.pair = pair; self.ids = {}; self.nodes = []; self.adj = []
    def id(self, node):
        k = self.ids.get(node)
        if k is None:
            k = len(self.nodes); self.ids[node] = k; self.nodes.append(node); self.adj.append(None)
        return k
    def nb(self, k):
        a = self.adj[k]
        if a is None:
            a = [(self.id(n), link_hash(u[0]) ^ link_hash(u[1])) for n, u in neighbours(self.nodes[k], self.pair)]
            self.adj[k] = a
        return a
