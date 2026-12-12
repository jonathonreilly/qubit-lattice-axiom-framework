# Own lattice / two-colour graph builder for the row-2119 check.
# Works on a torus with periods P (all even) or on Z^4 (P=None).
# Nodes of G: selected links (z, i). Arcs: ordered node pairs (G is simple).
import itertools

J = {0: 0, 1: 2, 2: 3, 3: 1}


def colour(z, i):
    c = i
    for j in range(4):
        if z[j] % 2:
            c ^= J[i ^ j]
    return c


def red(z, P):
    if P is None:
        return tuple(z)
    return tuple(z[k] % P[k] for k in range(4))


def shift(z, k, s, P):
    w = list(z)
    w[k] += s
    return red(w, P)


def plaq_links(base, i, j, P):
    # i < j; the four links of the plaquette with base corner `base` in plane (i, j)
    return [(base, i), (shift(base, i, 1, P), j), (shift(base, j, 1, P), i), (base, j)]


def plaqs_at_link(link, P):
    z, i = link
    out = []
    for j in range(4):
        if j == i:
            continue
        a, b = min(i, j), max(i, j)
        for base in (z, shift(z, j, -1, P)):
            pid = (red(base, P), a, b)
            out.append(pid)
    return out


def pair_of(link):
    return 0 if colour(*link) in (0, 1) else 1


def selected(link, pair):
    return pair_of(link) == pair


class Graph:
    """Two-colour graph G for colour pair `pair` on torus P, built lazily."""

    def __init__(self, P, pair):
        self.P = P
        self.pair = pair
        self.nbr_cache = {}
        self.bit = {}

    def linkbit(self, link):
        b = self.bit.get(link)
        if b is None:
            b = len(self.bit)
            self.bit[link] = b
        return 1 << b

    def plaq_info(self, pid):
        base, a, b = pid
        ls = plaq_links(base, a, b, self.P)
        sel = [l for l in ls if selected(l, self.pair)]
        uns = [l for l in ls if not selected(l, self.pair)]
        assert len(sel) == 2 and len(uns) == 2, (pid, ls)
        return sel, uns

    def nbrs(self, v):
        """list of (w, pid, markbits) for the six plaquettes at node v."""
        r = self.nbr_cache.get(v)
        if r is not None:
            return r
        r = []
        for pid in plaqs_at_link(v, self.P):
            sel, uns = self.plaq_info(pid)
            assert v in sel
            w = sel[0] if sel[1] == v else sel[1]
            m = self.linkbit(uns[0]) ^ self.linkbit(uns[1])
            r.append((w, pid, m))
        assert len(r) == 6 and len(set(x[0] for x in r)) == 6, v
        self.nbr_cache[v] = r
        return r


def reps():
    """64 representative links (z in {0,1}^4, axis i); even translations are symmetries."""
    return [(z, i) for z in itertools.product((0, 1), repeat=4) for i in range(4)]
