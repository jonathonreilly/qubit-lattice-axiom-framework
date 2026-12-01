"""Independent re-implementation (Opus check) of the nested-row finite-square
Dobrushin certificate of Row 1854 Section 1, with optional 2L corner pairs.

Written from the geometric rules, not from Carbon's code.
- Works on an explicit torus with periods (N+2, N+2, 3, 3), reduced coordinates.
- Rows along axis ax (0 or 1); bridges use the axis of their internal bond.
- Root uses the PRIMAL system per exterior event (Carbon uses a dual system).
- Float solve proposes; exact Fraction check certifies each supersolution.
"""
import sys
EVC = {}
CH = {}
from fractions import Fraction as Fr
from math import ceil

def run(N, beta, vP, cs=None, cc=None, PER=None, exact=True, corner_axes=(0,)):
    beta = Fr(beta); vP = Fr(vP)
    x = beta / 4
    two_l = cs is not None
    if not two_l:
        cs, cc = x, Fr(0)
    if PER is None:
        PER = (N + 2, N + 2, 3, 3)
    E = [tuple(1 if i == m else 0 for i in range(4)) for m in range(4)]
    def red(v): return tuple(v[i] % PER[i] for i in range(4))
    def add(v, w): return red(tuple(a + b for a, b in zip(v, w)))
    def sub(v, w): return red(tuple(a - b for a, b in zip(v, w)))
    def L(v, m): return (red(v), m)
    def plaq(v, m, n):
        if m > n: m, n = n, m
        return frozenset([L(v, m), L(add(v, E[m]), n), L(add(v, E[n]), m), L(v, n)])
    def plaqs_of(l):
        v, m = l
        out = []
        for n in range(4):
            if n == m: continue
            out.append(plaq(v, m, n)); out.append(plaq(sub(v, E[n]), m, n))
        return out
    def vtx(i, j, c2=0, c3=0): return red((i, j, c2, c3))
    Q = {vtx(i, j) for i in range(N) for j in range(N)}
    def ends(l):
        v, m = l
        return v, add(v, E[m])
    B = set()
    for v in Q:
        for m in range(4):
            B.add(L(v, m)); B.add(L(sub(v, E[m]), m))
    PQ = set()
    for l in B:
        for p in plaqs_of(l): PQ.add(p)
    Ev = set(l for p in PQ for l in p if l not in B)
    # each exterior link in exactly one plaquette of P(Q)
    ev_face = {}
    for e in Ev:
        fs = [p for p in plaqs_of(e) if p in PQ]
        assert len(fs) == 1, ("exterior link in", len(fs), "block faces", e)
        ev_face[e] = fs[0]
    # every link has 6 distinct plaquettes, plaquettes have 4 distinct links
    for l in B | Ev:
        ps = plaqs_of(l)
        assert len(set(ps)) == 6 and all(len(p) == 4 for p in ps)
    nb_cache = {}
    def faces(l):
        if l not in nb_cache:
            nb_cache[l] = plaqs_of(l)
        return nb_cache[l]
    # partner (2L corner pairs at the same vertex)
    def partner(l):
        if not two_l: return None
        v, m = l
        if m == 2 and v in Q: return L(v, 3)
        if m == 3 and v in Q: return L(v, 2)
        # (v-e2,2) <-> (v-e3,3), v in Q
        if m == 2:
            w = add(v, E[2])
            if w in Q: return L(sub(w, E[3]), 3)
        if m == 3:
            w = add(v, E[3])
            if w in Q: return L(sub(w, E[2]), 2)
        return None
    # row geometry for axis ax: section coordinate = ax, row coordinate = 1-ax
    def V(ax, t, r):
        c = [0, 0, 0, 0]; c[ax] = t; c[1 - ax] = r
        return red(tuple(c))
    def spokes(ax, r):
        s = []
        for t in range(N):
            v = V(ax, t, r)
            s += [L(v, 2), L(v, 3), L(sub(v, E[2]), 2), L(sub(v, E[3]), 3)]
        s += [L(V(ax, -1, r), ax), L(V(ax, N - 1, r), ax)]
        return s
    def rungs(ax, r):  # links from row r to row r+1
        return [L(V(ax, t, r), 1 - ax) for t in range(N)]
    def term(l):
        return vP if l[1] in (0, 1) else Fr(1)

    def kick_into(free, src_link, w, acc, own_block=()):
        """Add the kick of a unit change on src_link (weight w) to acc over free."""
        for p in faces(src_link):
            for o in p:
                if o == src_link or o not in free or o in own_block: continue
                po = partner(o)
                if po is not None and po in free:
                    acc[o] = acc.get(o, 0) + cs * w
                    acc[po] = acc.get(po, 0) + cc * w
                else:
                    acc[o] = acc.get(o, 0) + x * w

    def gauss(A, b):
        n = len(b)
        M = [row[:] + [b[i]] for i, row in enumerate(A)]
        for c in range(n):
            pv = max(range(c, n), key=lambda r: abs(M[r][c]))
            M[c], M[pv] = M[pv], M[c]
            d = M[c][c]
            for j in range(c, n + 1): M[c][j] /= d
            for r in range(n):
                if r != c and M[r][c] != 0.0:
                    f = M[r][c]
                    for j in range(c, n + 1): M[r][j] -= f * M[c][j]
        return [M[i][n] for i in range(n)]

    D = 10**13
    def up(v): return Fr(ceil(v * D) + 1, D)

    def solve_unit(free, K, src):
        """K[i] = dict out->coef for input i (kick of unit change on i). Solve h = src + K^T-ish:
        h_o = src_o + sum_i K[i][o] h_i.  Return exact upper supersolution."""
        idx = {l: k for k, l in enumerate(free)}
        n = len(free)
        A = [[0.0] * n for _ in range(n)]
        for i, l in enumerate(free):
            for o, c in K[l].items():
                A[idx[o]][i] -= float(c)
        for k in range(n): A[k][k] += 1.0
        hf = gauss(A, [float(src.get(l, 0)) for l in free])
        if not exact:
            return {l: hf[k] for k, l in enumerate(free)}
        hu = {l: up(max(hf[k], 0.0)) for k, l in enumerate(free)}
        # exact check h >= src + K h
        rhs = {l: Fr(src.get(l, 0)) for l in free}
        for l in free:
            for o, c in K[l].items():
                rhs[o] += c * hu[l]
        for l in free:
            assert hu[l] >= rhs[l], ("supersolution fails", l, float(hu[l]), float(rhs[l]))
        return hu

    def check_contraction(free, K):
        """exact: exists u>0 with u >= 1 + (K applied) u  (spectral radius < 1)."""
        idx = {l: k for k, l in enumerate(free)}
        n = len(free)
        A = [[0.0] * n for _ in range(n)]
        for i, l in enumerate(free):
            for o, c in K[l].items():
                A[idx[o]][i] -= float(c)
        for k in range(n): A[k][k] += 1.0
        uf = gauss(A, [1.001] * n)
        uu = {l: up(uf[k]) for k, l in enumerate(free)}
        rhs = {l: Fr(1) for l in free}
        for l in free:
            for o, c in K[l].items():
                rhs[o] += c * uu[l]
        for l in free:
            assert uu[l] >= rhs[l] and uu[l] > 0, "contraction check fails"

    child_memo = {}
    def child(ax, f, dirn, a):
        """Child with front row f (parent row f-dirn), launched by parent spoke a.
        Returns (h dict on free links, total terminal cost)."""
        key = (ax, f, dirn, a)
        if key in child_memo: return child_memo[key]
        join = rungs(ax, f - 1) if dirn == 1 else rungs(ax, f)
        pins = [g for g in join if any(a in p for p in faces(g))]
        assert len(pins) == 1, ("pin count", len(pins))
        pin = pins[0]
        free = spokes(ax, f) + [g for g in join if g != pin]
        last = (f == N - 1) if dirn == 1 else (f == 0)
        if last:
            free += rungs(ax, f) if dirn == 1 else rungs(ax, -1)
        fset = set(free)
        deeper = not last
        K = {}
        tcost = {}
        for l in free:
            acc = {}
            pl = partner(l)
            kick_into(fset, l, 1, acc, own_block=(pl,) if pl in fset else ())
            tc = term(l)
            if deeper and l in set(spokes(ax, f)):
                hd, Td = child(ax, f + dirn, dirn, l)
                tc = tc + Td
                for dl, dv in hd.items():
                    kick_into(fset, dl, dv, acc)
            K[l] = acc
            tcost[l] = tc
        src = {}
        kick_into(fset, a, 1, src)
        h = solve_unit(free, K, src)
        if exact: check_contraction(free, K)
        T = sum(tcost[l] * h[l] for l in free)
        child_memo[key] = (h, T)
        return child_memo[key]

    root_memo = {}
    def root(ax, r0, pin):
        key = (ax, r0, pin)
        if key in root_memo: return root_memo[key]
        cand = spokes(ax, r0)
        if r0 == 0: cand = cand + rungs(ax, -1)
        if r0 == N - 1: cand = cand + rungs(ax, N - 1)
        free = [l for l in cand if l != pin]
        fset = set(free)
        sp = set(spokes(ax, r0))
        K = {}; tcost = {}
        for l in free:
            acc = {}
            pl = partner(l)
            kick_into(fset, l, 1, acc, own_block=(pl,) if pl in fset else ())
            tc = term(l)
            if l in sp:
                for dirn in (1, -1):
                    f = r0 + dirn
                    if 0 <= f <= N - 1:
                        hd, Td = child(ax, f, dirn, l)
                        tc = tc + Td
                        for dl, dv in hd.items():
                            kick_into(fset, dl, dv, acc)
            K[l] = acc; tcost[l] = tc
        if exact: check_contraction(free, K)
        root_memo[key] = (free, fset, K, tcost)
        return root_memo[key]

    CH['f']=child
    tot = [Fr(0)] * 4 if exact else [0.0] * 4
    for e in sorted(Ev):
        p = ev_face[e]
        inB = [l for l in p if l in B]
        internal = [l for l in inB if ends(l)[0] in Q and ends(l)[1] in Q]
        assert len(internal) <= 1
        best = None
        axes = [internal[0][1]] if internal else list(corner_axes)
        for ax in axes:
            # root row: rows of Q-vertices of p
            qv = set()
            for l in inB:
                for w in ends(l):
                    if w in Q: qv.add(w)
            rows = {w[1 - ax] for w in qv}
            assert len(rows) == 1, ("face spans rows", e, rows)
            r0 = rows.pop()
            touched = [l for l in inB if l not in internal]
            assert len(touched) == 2, touched
            for pin in touched:
                free, fset, K, tcost = root(ax, r0, pin)
                assert all(t in fset for t in touched if t != pin)
                src = {}
                kick_into(fset, e, 1, src)
                h = solve_unit(free, K, src)
                c = sum(tcost[l] * h[l] for l in free)
                if best is None or c < best: best = c
        tot[e[1]] += best
        EVC[e] = best
    nP = N * (N + 1); nN = 2 * N * N
    ratios = [tot[0] / (nP * vP), tot[1] / (nP * vP), tot[2] / nN, tot[3] / nN]
    return ratios, len(Ev)

if __name__ == "__main__":
    pass
