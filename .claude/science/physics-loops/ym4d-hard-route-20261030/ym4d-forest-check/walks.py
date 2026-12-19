"""Own walk counts on Z^4 for the two-colour projected graph (rows 2116-2119, 2159).
Different method from the row: dictionary propagation of (arc) and (arc, mark) states
with l1-midpoint pruning; marks are XOR bitsets of unselected links.
Usage: python3 walks.py PAIR(e.g. 01) task
"""
import sys
from itertools import product

J = [0, 2, 3, 1]

def colour(x, i):
    c = i
    for j in range(4):
        if x[j] % 2:
            c ^= J[i ^ j]
    return c

def add(x, j, s=1):
    y = list(x); y[j] += s; return tuple(y)

def faces_at(e):
    x, i = e
    out = []
    for j in range(4):
        if j == i:
            continue
        a, b = min(i, j), max(i, j)
        out.append((x, a, b))
        out.append((add(x, j, -1), a, b))
    return out

def sides(f):
    x, i, j = f
    return [(x, i), (add(x, i), j), (add(x, j), i), (x, j)]

def mid2(e):  # doubled midpoint, integer
    x, i = e
    return tuple(2 * x[j] + (1 if j == i else 0) for j in range(4))

def l1(a, b):
    return sum(abs(p - q) for p, q in zip(a, b))

class G:
    def __init__(self, pair):
        self.P = set(pair)
        self.succ_cache = {}
        self.bit = {}
        self.fm = {}
    def sel(self, e):
        return colour(e[0], e[1]) in self.P
    def facesplit(self, f):
        ss = sides(f)
        s = [e for e in ss if self.sel(e)]
        u = [e for e in ss if not self.sel(e)]
        assert len(s) == 2 and len(u) == 2, (f, ss)
        return s, u
    def markbits(self, f):
        if f in self.fm:
            return self.fm[f]
        _, u = self.facesplit(f)
        m = 0
        for e in u:
            if e not in self.bit:
                self.bit[e] = len(self.bit)
            m ^= 1 << self.bit[e]
        self.fm[f] = m
        return m
    def arcs_out(self, v):
        out = []
        for f in faces_at(v):
            s, _ = self.facesplit(f)
            w = s[0] if s[1] == v else s[1]
            assert w != v
            out.append((v, w, f))
        return out
    def succ(self, a):
        if a in self.succ_cache:
            return self.succ_cache[a]
        v, w, f = a
        r = [b for b in self.arcs_out(w) if b[2] != f]
        assert len(r) == 5
        self.succ_cache[a] = r
        return r

def rev(a):
    return (a[1], a[0], a[2])

def closed_counts(g, f, mmax, marked=False):
    """returns dict m -> count of closed cyclically non-backtracking words of length m with first arc f
    (marked: dict m -> {mark: count})"""
    v0 = f[0]
    c0 = mid2(v0)
    res = {}
    if marked:
        states = {(f, g.markbits(f[2])): 1}
    else:
        states = {f: 1}
    for k in range(1, mmax + 1):
        # after k-1 transitions we hold arcs a_{k-1}; closing at length k means a_{k-1} -> f is a transition
        # i.e. a_{k-1} ends at v0 and a_{k-1}.face != f.face
        if marked:
            tot = {}
            for (a, mk), cnt in states.items():
                if a[1] == v0 and a[2] != f[2]:
                    tot[mk] = tot.get(mk, 0) + cnt
            res[k] = tot
        else:
            tot = 0
            for a, cnt in states.items():
                if a[1] == v0 and a[2] != f[2]:
                    tot += cnt
            res[k] = tot
        if k == mmax:
            break
        rem = mmax - k  # remaining arcs after adding a_k: arcs a_{k+1}..a_{mmax-1}, then return
        new = {}
        for st, cnt in states.items():
            a = st[0] if marked else st
            for b in g.succ(a):
                # after b, head of b must reach v0 in <= rem steps; each arc moves doubled midpoint by l1 2
                if l1(mid2(b[1]), c0) > 2 * rem:
                    continue
                if marked:
                    key = (b, st[1] ^ g.markbits(b[2]))
                else:
                    key = b
                new[key] = new.get(key, 0) + cnt
        states = new
    return res

def row_norm2(g, f, r, marked=False):
    if marked:
        states = {(f, 0): 1}
    else:
        states = {f: 1}
    for _ in range(r):
        new = {}
        for st, cnt in states.items():
            a = st[0] if marked else st
            for b in g.succ(a):
                key = (b, st[1] ^ g.markbits(b[2])) if marked else b
                new[key] = new.get(key, 0) + cnt
        states = new
    return sum(c * c for c in states.values())
