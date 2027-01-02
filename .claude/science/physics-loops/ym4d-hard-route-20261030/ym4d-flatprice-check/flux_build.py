"""Row 2132 check, item 1. Independent exact build (no import from the lane).

Builds the two-colour selected-link graph G of row 2116 on the L^4 torus (L = 12),
the constant-flux exterior of row 2130 at t = pi/6, all plaquette words as explicit
quaternion products, and checks:
  (a) every plaquette has exactly two selected links and the word form g_v A g_w^-1 B
      (X->Y orientation, like sides joined);
  (b) plaquette flux t in planes with axis xor 1 or 2, zero for xor 3;
  (c) the 4-cycles of G: exactly two per node, they are the K_{2,2} squares C_z,
      the cycle transport is y -> L y R with one word exactly 1 and the other of
      class angle 4t = 2pi/3; perimeter links complementary;
  (d) A_U x = (2 + 2 sqrt3) x with x_v = u_v (oriented X->Y), and the six phases;
  (e) B_U psi = s psi via B P = lam P + Q and B Q = -5 P (psi = s P + Q).
Exact arithmetic in Z[sqrt3]; quaternions are stored doubled (2q).
Run: python3 -I flux_build.py [L]
"""
import sys
from itertools import product

L = 12
J = {0: 0, 1: 2, 2: 3, 3: 1}
PAIRS = ((0, 1), (2, 3))


def colour(z, i):
    c = i
    for j in range(4):
        if z[j] & 1:
            c ^= J[i ^ j]
    return c


# ---- Z[sqrt3] and doubled quaternions -------------------------------------
def zadd(p, q):
    return (p[0] + q[0], p[1] + q[1])


def zneg(p):
    return (-p[0], -p[1])


def zmul(p, q):
    return (p[0] * q[0] + 3 * p[1] * q[1], p[0] * q[1] + p[1] * q[0])


def zhalf(p):
    assert p[0] % 2 == 0 and p[1] % 2 == 0, p
    return (p[0] // 2, p[1] // 2)


Z0 = (0, 0)


def qmul(p, q):
    """doubled * doubled -> doubled (exact halving asserted)."""
    a1, b1, c1, d1 = p
    a2, b2, c2, d2 = q
    m = zmul
    w = zadd(zadd(m(a1, a2), zneg(m(b1, b2))), zadd(zneg(m(c1, c2)), zneg(m(d1, d2))))
    x = zadd(zadd(m(a1, b2), m(b1, a2)), zadd(m(c1, d2), zneg(m(d1, c2))))
    y = zadd(zadd(m(a1, c2), zneg(m(b1, d2))), zadd(m(c1, a2), m(d1, b2)))
    z = zadd(zadd(m(a1, d2), m(b1, c2)), zadd(zneg(m(c1, b2)), m(d1, a2)))
    return tuple(zhalf(v) for v in (w, x, y, z))


def qconj(p):
    return (p[0], zneg(p[1]), zneg(p[2]), zneg(p[3]))


def qadd(p, q):
    return tuple(zadd(a, b) for a, b in zip(p, q))


def qscale(c, p):  # c in Z[sqrt3], not doubled
    return tuple(zmul(c, a) for a in p)


ONE = ((2, 0), Z0, Z0, Z0)  # doubled 1
TWOCOS = {0: (2, 0), 1: (0, 1), 2: (1, 0), 3: (0, 0), 4: (-1, 0), 5: (0, -1),
          6: (-2, 0), 7: (0, -1), 8: (-1, 0), 9: (0, 0), 10: (1, 0), 11: (0, 1)}


def expi(n):  # doubled exp(i pi n / 6)
    n %= 12
    return (TWOCOS[n], TWOCOS[(n - 3) % 12], Z0, Z0)


def phase_index(q):
    """If q (doubled) equals expi(n) return n, else None."""
    for n in range(12):
        if q == expi(n):
            return n
    return None


# ---- lattice -------------------------------------------------------------
def mv(z, i, d=1):
    z = list(z)
    z[i] = (z[i] + d) % L
    return tuple(z)


def link_phase(z, i):
    return sum(z[j] for j in range(i) if (i ^ j) in (1, 2)) % 12


def U(z, i):
    return expi(link_phase(z, i))


def transport(x, y):
    """Parallel transport along the oriented lattice edge x -> y (doubled)."""
    for i in range(4):
        if mv(x, i) == y:
            return U(x, i)
        if mv(y, i) == x:
            return qconj(U(y, i))
    raise ValueError


def link_of(x, y):
    for i in range(4):
        if mv(x, i) == y:
            return (x, i)
        if mv(y, i) == x:
            return (y, i)
    raise ValueError


LAM = {0: 0, 1: 1, 2: 1, 3: 0}


def XY(node, pair):
    z, i = node
    other = mv(z, i)
    even, odd = (z, other) if sum(z) % 2 == 0 else (other, z)
    col = colour(z, i)
    assert col in pair
    sigma = LAM[i] ^ (1 if col == max(pair) else 0)
    return (even, odd) if sigma == 0 else (odd, even)


def run(pair):
    sites = list(product(range(L), repeat=4))
    nodes = [(z, i) for z in sites for i in range(4) if colour(z, i) in pair]
    nodeset = set(nodes)
    assert len(nodes) == 2 * len(sites)
    xv = {}
    for v in nodes:
        X, Y = XY(v, pair)
        xv[v] = transport(X, Y)
    R = {}      # (v, w) -> (left, right): y -> left * y * right
    face = {}   # (v, w) -> (transverse axis, plane xor)
    flux_by_xor = {}
    for b in sites:
        for a in range(4):
            for c in range(a + 1, 4):
                corners = [b, mv(b, a), mv(mv(b, a), c), mv(b, c)]
                # oriented holonomy, increasing axes
                h = ONE
                for k in range(4):
                    h = qmul(h, transport(corners[k], corners[(k + 1) % 4]))
                n = phase_index(h)
                assert n is not None
                flux_by_xor.setdefault(a ^ c, set()).add(n)
                links = [link_of(corners[k], corners[(k + 1) % 4]) for k in range(4)]
                cols = [colour(*l) for l in links]
                assert sorted(cols) == [0, 1, 2, 3]
                sel = [l for l in links if colour(*l) in pair]
                assert len(sel) == 2
                for v, w in (sel, sel[::-1]):
                    Xv, Yv = XY(v, pair)
                    Xw, Yw = XY(w, pair)
                    s0 = corners.index(Xv)
                    step = 1 if corners[(s0 + 1) % 4] == Yv else -1
                    assert corners[(s0 + step) % 4] == Yv
                    walk = [corners[(s0 + step * m) % 4] for m in range(5)]
                    # positions: Yv=walk[1]; need Yw before Xw going on
                    pyw = walk.index(Yw, 1)
                    pxw = walk.index(Xw, 1)
                    assert pxw == pyw + 1, 'like sides not joined'
                    assert link_of(walk[pyw], walk[pxw]) == w
                    A = ONE
                    for m in range(1, pyw):
                        assert colour(*link_of(walk[m], walk[m + 1])) not in pair
                        A = qmul(A, transport(walk[m], walk[m + 1]))
                    B = ONE
                    for m in range(pxw, 4):
                        assert colour(*link_of(walk[m], walk[m + 1])) not in pair
                        B = qmul(B, transport(walk[m], walk[m + 1]))
                    # word g_v A g_w^-1 B equals the plaquette holonomy up to cyclic/inverse
                    word = qmul(qmul(qmul(xv[v], A), qconj(xv[w])), B)
                    whole = ONE
                    for m in range(4):
                        whole = qmul(whole, transport(walk[m], walk[m + 1]))
                    assert word == whole
                    R[(v, w)] = (qconj(B), qconj(A))
                    tr = [d for d in range(4) if d != v[1] and d in (a, c)][0]
                    face[(v, w)] = (tr, a ^ c)
    # R_wv is the transpose (inverse) of R_vw
    for (v, w), (l, r) in R.items():
        l2, r2 = R[(w, v)]
        assert l2 == qconj(l) and r2 == qconj(r)
    nbrs = {}
    for (v, w) in R:
        nbrs.setdefault(v, []).append(w)
    assert all(len(set(ws)) == 6 for ws in nbrs.values())

    def act(vw, y):
        l, r = R[vw]
        return qmul(qmul(l, y), r)

    # (d) eigenvector and phases
    lam = (2, 2)  # 2 + 2 sqrt3
    phase_patterns = set()
    for v in nodes:
        tot = (Z0, Z0, Z0, Z0)
        ph = []
        for w in nbrs[v]:
            y = act((v, w), xv[w])
            tot = qadd(tot, y)
            n = phase_index(qmul(qconj(xv[v]), y))
            assert n is not None
            ph.append((face[(v, w)][1], n))
        assert tot == qscale(lam, xv[v]), v
        phase_patterns.add(tuple(sorted(ph)))
    # (e) nonbacktracking identities on all arcs
    arcs = list(R)
    for (v, w) in arcs:
        # (B P)_{vw} = sum_{y~w, y!=v} R_wy x_y ; P_{vw}=x_w ; Q_{vw} = -R_wv x_v
        bp = (Z0, Z0, Z0, Z0)
        bq = (Z0, Z0, Z0, Z0)
        for y in nbrs[w]:
            if y == v:
                continue
            bp = qadd(bp, act((w, y), xv[y]))
            qy = act((y, w), xv[w])               # R_yw x_w
            bq = qadd(bq, act((w, y), qy))        # R_wy R_yw x_w
        P = xv[w]
        Qv = act((w, v), xv[v])
        Qv = tuple(zneg(c) for c in Qv)
        assert bp == qadd(qscale(lam, P), Qv)
        assert tuple(zneg(c) for c in bq) == qscale((-5, 0), P)
    # (c) four-cycles
    cyc_count = {}
    cycles = set()
    for v in nodes:
        for w in nbrs[v]:
            for y in nbrs[w]:
                if y == v:
                    continue
                for u in nbrs[y]:
                    if u == w or u == v:
                        continue
                    if v in nbrs[u]:
                        cycles.add(frozenset((v, w, y, u)))
    per_node = {}
    for C in cycles:
        for v in C:
            per_node[v] = per_node.get(v, 0) + 1
    assert all(per_node.get(v, 0) == 2 for v in nodes)
    assert len(cycles) == len(sites)
    angles = set()
    words_one = set()
    for C in cycles:
        Cl = list(C)
        # common endpoint
        ends = [set((n[0], mv(n[0], n[1]))) for n in Cl]
        centre = set.intersection(*ends)
        assert len(centre) == 1
        z = centre.pop()
        sides = {XY(n, pair)[0] == z for n in Cl}
        assert len(sides) == 1
        # order the cycle
        v0 = Cl[0]
        order = [v0]
        while len(order) < 4:
            cand = [w for w in nbrs[order[-1]] if w in C and w not in order]
            order.append(cand[0])
        assert v0 in nbrs[order[-1]]
        Lw, Rw = ONE, ONE
        for k in range(4):
            l, r = R[(order[k], order[(k + 1) % 4])]
            Lw = qmul(Lw, l)
            Rw = qmul(r, Rw)
        # one word exactly 1, the other of real part -1/2 (doubled real part -1)
        one_side = 'L' if Lw == ONE else ('R' if Rw == ONE else None)
        assert one_side is not None
        other = Rw if one_side == 'L' else Lw
        angles.add(other[0])
        words_one.add((one_side, sides.pop()))
        # perimeter links complementary: the square of side 2 in the plane of C
        axes = sorted({n[1] for n in Cl})
        i, j = axes
        c0 = mv(mv(z, i, -1), j, -1)
        cur = c0
        for ax, sg in ((i, 1), (j, 1), (i, -1), (j, -1)):
            for _ in range(2):
                nxt = mv(cur, ax, sg)
                assert colour(*link_of(cur, nxt)) not in pair
                cur = nxt
        assert (i ^ j) in (1, 2)
    print(f'pair {pair}: L={L}, nodes={len(nodes)}, arcs={len(arcs)}')
    print(f'  plaquette flux index (units pi/6) by axis xor: '
          f'{ {k: sorted(v) for k, v in sorted(flux_by_xor.items())} }')
    print(f'  four-cycles={len(cycles)} (=N), two per node; trivial word/centre side: {sorted(words_one)}; '
          f'doubled real part of the other word: {sorted(angles)} (=-1 means angle 2pi/3)')
    print(f'  A_U x = (2+2sqrt3) x exact at all nodes; phase patterns (plane xor, n): {sorted(phase_patterns)}')
    print('  B P = lam P + Q and B Q = -5 P exact on all arcs, hence B psi = s psi when s^2 - lam s + 5 = 0')


if __name__ == '__main__':
    L = int(sys.argv[1]) if len(sys.argv) > 1 else 12
    assert L % 12 == 0
    for pr in PAIRS:
        run(pr)
