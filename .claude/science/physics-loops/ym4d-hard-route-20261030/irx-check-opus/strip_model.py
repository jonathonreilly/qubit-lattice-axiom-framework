"""Independent float model of the N x N nested Wilson strip (row 1854 rule, finite open ends).

Checker's own implementation (Opus 5.5), written from row 1854 section 1 and the
incidences of row 1912 section 3. It is a GUIDE: floats, plain Gaussian elimination.
It recomputes, for the Wilson M-only system at price x per shared plaquette:
  - the exact nested path sums (no constant caps), child by child, with the pin
    at the section of each launching spoke;
  - all exterior event prices for the N x N square, by explicit enumeration of faces;
  - the two directional ratios (alpha_0 for normal and planar exterior links);
  - upper bounds on the total path sum z from ANY state (root or child, any pins),
    to compare with the claims z <= 12 and z/v <= 36/5 of row 1912 section 4.
Run: nice python3 -I strip_model.py [N] [x]
"""
import sys

N = int(sys.argv[1]) if len(sys.argv) > 1 else 8
x = float(sys.argv[2]) if len(sys.argv) > 2 else 0.11
VP = float(sys.argv[3]) if len(sys.argv) > 3 else 1.7  # planar terminal weight


def vw(link):
    return 1.0 if link[0] == 'n' else VP


def perp(i, j):
    return i // 2 != j // 2


def solve(Kd, keys, rhs_list):
    """Solve (I-K) X = B for several right-hand sides. Kd: dict (l,l')->w."""
    idx = {k: n for n, k in enumerate(keys)}
    m = len(keys)
    Mx = [[0.0] * m for _ in range(m)]
    for n in range(m):
        Mx[n][n] = 1.0
    for (a, b), w in Kd.items():
        Mx[idx[a]][idx[b]] -= w
    B = [[rhs[k] for rhs in rhs_list] for k in keys]
    nr = len(rhs_list)
    # Gaussian elimination with partial pivoting
    for c in range(m):
        piv = max(range(c, m), key=lambda r: abs(Mx[r][c]))
        Mx[c], Mx[piv] = Mx[piv], Mx[c]
        B[c], B[piv] = B[piv], B[c]
        p = Mx[c][c]
        for r in range(c + 1, m):
            f = Mx[r][c] / p
            if f != 0.0:
                Mr, Mc = Mx[r], Mx[c]
                for k in range(c, m):
                    Mr[k] -= f * Mc[k]
                Br, Bc = B[r], B[c]
                for k in range(nr):
                    Br[k] -= f * Bc[k]
    X = [[0.0] * nr for _ in range(m)]
    for r in range(m - 1, -1, -1):
        for k in range(nr):
            s = B[r][k] - sum(Mx[r][c] * X[c][k] for c in range(r + 1, m))
            X[r][k] = s / Mx[r][r]
    return [{keys[n]: X[n][k] for n in range(m)} for k in range(nr)]


def row_spokes(a):
    L = [('n', a, t, i) for t in range(N) for i in range(4)]
    L += [('e', a, 'L'), ('e', a, 'R')]
    return L


def spoke_wilson(a):
    """Wilson pairs among spokes of row a (symmetric list of (l, l'))."""
    P = []
    for t in range(N):
        for i in range(4):
            for j in range(4):
                if perp(i, j):
                    P.append((('n', a, t, i), ('n', a, t, j)))
            if t + 1 < N:
                P.append((('n', a, t, i), ('n', a, t + 1, i)))
                P.append((('n', a, t + 1, i), ('n', a, t, i)))
        # ends
    for i in range(4):
        for e, t in (('L', 0), ('R', N - 1)):
            P.append((('n', a, t, i), ('e', a, e)))
            P.append((('e', a, e), ('n', a, t, i)))
    return P


def rungseq_wilson(kind, a, spokes_row, free_t):
    """A rung-type sequence (kind 'r' joining a-1,a, or 'o' outward of row a) attached
    to spokes of row spokes_row; free_t = set of free sections."""
    P = []
    for t in free_t:
        rg = (kind, a, t)
        for i in range(4):
            P.append((rg, ('n', spokes_row, t, i)))
            P.append((('n', spokes_row, t, i), rg))
        if t + 1 in free_t:
            P.append((rg, (kind, a, t + 1)))
            P.append(((kind, a, t + 1), rg))
        if t == 0:
            P.append((rg, ('e', spokes_row, 'L')))
            P.append((('e', spokes_row, 'L'), rg))
        if t == N - 1:
            P.append((rg, ('e', spokes_row, 'R')))
            P.append((('e', spokes_row, 'R'), rg))
    return P


def entry_of(link, newrow):
    if link[0] == 'n':
        return ('n', newrow, link[2], link[3]), link[2]
    return ('e', newrow, link[2]), (0 if link[2] == 'L' else N - 1)


# ---- children on the + side: front row a (1..N-1), parent row a-1, pin p.
SUB, RET, KEYS = {}, {}, {}
for a in range(N - 1, 0, -1):
    for p in range(N):
        free_r = [t for t in range(N) if t != p]
        keys = row_spokes(a) + [('r', a, t) for t in free_r]
        leaf = (a == N - 1)
        if leaf:
            keys += [('o', a, t) for t in range(N)]
        Kd = {}

        def add(l1, l2, w):
            Kd[(l1, l2)] = Kd.get((l1, l2), 0.0) + w

        for l1, l2 in spoke_wilson(a):
            add(l1, l2, x)
        for l1, l2 in rungseq_wilson('r', a, a, set(free_r)):
            add(l1, l2, x)
        if leaf:
            for l1, l2 in rungseq_wilson('o', a, a, set(range(N))):
                add(l1, l2, x)
        g = {k: vw(k) for k in keys}
        if not leaf:
            for l1 in row_spokes(a):
                ent, pp = entry_of(l1, a + 1)
                g[l1] += x * SUB[(a + 1, pp)][ent]
                for s, w in RET[(a + 1, pp)][ent].items():
                    add(l1, s, x * w)
        # returns to the parent row a-1: (child link) -> parent spoke, coefficient x
        retW = {}
        for t in range(N):
            for i in range(4):
                retW.setdefault(('n', a, t, i), []).append(('n', a - 1, t, i))
        retW.setdefault(('e', a, 'L'), []).append(('e', a - 1, 'L'))
        retW.setdefault(('e', a, 'R'), []).append(('e', a - 1, 'R'))
        for t in free_r:
            rg = ('r', a, t)
            for i in range(4):
                retW.setdefault(rg, []).append(('n', a - 1, t, i))
            if t == 0:
                retW[rg].append(('e', a - 1, 'L'))
            if t == N - 1:
                retW[rg].append(('e', a - 1, 'R'))
        parents = row_spokes(a - 1)
        rhs = [g] + [{k: (x if s in retW.get(k, []) else 0.0) for k in keys} for s in parents]
        sol = solve(Kd, keys, rhs)
        SUB[(a, p)] = sol[0]
        RET[(a, p)] = {k: {s: sol[1 + n][k] for n, s in enumerate(parents) if sol[1 + n][k] != 0.0}
                       for k in keys}
        KEYS[(a, p)] = keys


def mirror_child(r0):
    """Child on the - side of root r0 (front row r0-1) = mirror of + child at front row N-r0."""
    return N - r0


def mir(link, r0):
    # map a link of the mirrored + child (rows N-r0 .. N-1, parent row N-1-r0) to - side rows
    if link[0] in ('n', 'e'):
        return (link[0], N - 1 - link[1]) + link[2:]
    return link


def root_solve(r0, pin):
    keys = [k for k in row_spokes(r0)]
    if r0 == N - 1:
        keys += [('o', r0, t) for t in range(N)]
    if r0 == 0:
        keys += [('O', r0, t) for t in range(N)]
    keys = [k for k in keys if k != pin]
    ks = set(keys)
    Kd = {}

    def add(l1, l2, w):
        if l1 in ks and l2 in ks:
            Kd[(l1, l2)] = Kd.get((l1, l2), 0.0) + w

    for l1, l2 in spoke_wilson(r0):
        add(l1, l2, x)
    if r0 == N - 1:
        for l1, l2 in rungseq_wilson('o', r0, r0, set(range(N))):
            add(l1, l2, x)
    if r0 == 0:
        for l1, l2 in rungseq_wilson('O', r0, r0, set(range(N))):
            add(l1, l2, x)
    g = {k: vw(k) for k in keys}
    for l1 in row_spokes(r0):
        if l1 not in ks:
            continue
        if r0 < N - 1:  # + child at row r0+1, pin at section of l1
            ent, pp = entry_of(l1, r0 + 1)
            g[l1] += x * SUB[(r0 + 1, pp)][ent]
            for s, w in RET[(r0 + 1, pp)][ent].items():
                add(l1, s, x * w)
        if r0 > 0:  # - child: mirror of + child at front row a' = N - r0
            ap = mirror_child(r0)
            ent, pp = entry_of(l1, ap)  # entry in mirrored coordinates (row a')
            g[l1] += x * SUB[(ap, pp)][ent]
            for s, w in RET[(ap, pp)][ent].items():
                # s is a spoke of row a'-1 = N-1-r0 in mirrored coords = row r0 in real coords
                add(l1, (s[0], r0) + s[2:], x * w)
    return solve(Kd, keys, [g])[0]


ROOT = {}


def zroot(r0, pin):
    if (r0, pin) not in ROOT:
        ROOT[(r0, pin)] = root_solve(r0, pin)
    return ROOT[(r0, pin)]


def price(r0, pin, surv):
    return x * zroot(r0, pin)[surv]


# ---- event enumeration. Square coordinates (X1, X2). Axis e1: row=X2, sect=X1.
# Axis e2: row=X1, sect=X2 (the square is symmetric under X1<->X2).
def to_axis(q, axis):
    X1, X2 = q
    return (X2, X1) if axis == 1 else (X1, X2)


def normal_link(q, i, axis):
    a, t = to_axis(q, axis)
    return ('n', a, t, i)


def planar_out(q, direction, axis):
    """Outward planar spoke at boundary vertex q in direction (dim, sign), as a link
    in the given axis frame: end spoke if dim == axis, outward rung otherwise."""
    a, t = to_axis(q, axis)
    dim, sg = direction
    if dim == axis:
        return ('e', a, 'L' if sg < 0 else 'R')
    # outward rung: row index must be boundary
    if sg > 0:
        assert a == N - 1
        return ('o', a, t)
    assert a == 0
    return ('O', a, t)


def outward_dirs(q):
    X1, X2 = q
    D = []
    if X1 == 0:
        D.append((1, -1))
    if X1 == N - 1:
        D.append((1, +1))
    if X2 == 0:
        D.append((2, -1))
    if X2 == N - 1:
        D.append((2, +1))
    return D


verts = [(X1, X2) for X1 in range(N) for X2 in range(N)]

# Normal exterior link, fixed oriented direction (+3, index 0); faces with normals
# of the other pair (indices 2, 3) and with signs of +-3 (indices 0, 1).
sumN_max = sumN_min = 0.0
cntN = 0
maxN_event = 0.0
for q in verts:
    for i3 in (0, 1):
        for i4 in (2, 3):
            choices = []
            for axis in (1, 2):
                a, t = to_axis(q, axis)
                for pin_i, surv_i in ((i3, i4), (i4, i3)):
                    choices.append(price(a, ('n', a, t, pin_i), ('n', a, t, surv_i)))
            sumN_max += max(choices)
            sumN_min += min(choices)
            maxN_event = max(maxN_event, max(choices))
            cntN += 1
    for dr in outward_dirs(q):
        axis = dr[0]
        a, t = to_axis(q, axis)
        pin = planar_out(q, dr, axis)
        for i3 in (0, 1):
            pr = price(a, pin, ('n', a, t, i3))
            sumN_max += pr
            sumN_min += pr
            maxN_event = max(maxN_event, pr)
            cntN += 1

# Planar exterior link, oriented direction e1.
sumP_max = sumP_min = 0.0
cntP = 0
maxP_normal_event = maxP_planar_event = 0.0
for q in verts:
    X1, X2 = q
    a, t = to_axis(q, 1)
    if X1 + 1 < N:  # interior bond q -> q+e1: 4 normal bridges
        a2, t2 = to_axis((X1 + 1, X2), 1)
        for i in range(4):
            c = [price(a, ('n', a, t, i), ('n', a2, t2, i)), price(a, ('n', a2, t2, i), ('n', a, t, i))]
            sumP_max += max(c)
            sumP_min += min(c)
            maxP_normal_event = max(maxP_normal_event, max(c))
            cntP += 1
        if X2 in (0, N - 1):  # planar bridge below/above
            sg = -1 if X2 == 0 else +1
            o1 = planar_out(q, (2, sg), 1)
            o2 = planar_out((X1 + 1, X2), (2, sg), 1)
            c = [price(a, o1, o2), price(a, o2, o1)]
            sumP_max += max(c)
            sumP_min += min(c)
            maxP_planar_event = max(maxP_planar_event, max(c))
            cntP += 1
    for dr in outward_dirs(q):
        if dr[0] == 1:  # outward spoke along e1: 4 mixed corners with normals
            pin = planar_out(q, dr, 1)
            for i in range(4):
                pr = price(a, pin, ('n', a, t, i))
                sumP_max += pr
                sumP_min += pr
                maxP_normal_event = max(maxP_normal_event, pr)
                cntP += 1
    # planar corners: q a corner of the square, face with its e1 and e2 outward spokes
    d1 = [dr for dr in outward_dirs(q) if dr[0] == 1]
    d2 = [dr for dr in outward_dirs(q) if dr[0] == 2]
    if d1 and d2:
        c = []
        for axis in (1, 2):
            aa, tt = to_axis(q, axis)
            s1 = planar_out(q, d1[0], axis)
            s2 = planar_out(q, d2[0], axis)
            c += [price(aa, s1, s2), price(aa, s2, s1)]
        sumP_max += max(c)
        sumP_min += min(c)
        maxP_planar_event = max(maxP_planar_event, max(c))
        cntP += 1

nN, nP = 2 * N * N, N * (N + 1)
print(f"N={N} x={x}")
print(f"normal events {cntN} (formula {4*N*N+8*N}); planar events {cntP} "
      f"(formula {4*N*(N-1)+8*N+2*(N-1)+4})")
print(f"alpha_normal  worst-choice {sumN_max/nN:.6f}  best-choice {sumN_min/nN:.6f}")
print(f"alpha_planar  worst-choice {sumP_max/(nP*VP):.6f}  best-choice {sumP_min/(nP*VP):.6f}")
print(f"max normal-source event price {max(maxN_event, maxP_normal_event):.6f} (claim < 0.382)")
print(f"max planar-source event price {maxP_planar_event:.6f} (claim <= 0.528)")

# ---- all-state bounds. Root: every row, every pin among root links.
zr_max = {}
root_ratio = 0.0
root_max = 0.0
for r0 in range(N):
    links = row_spokes(r0) + ([('o', r0, t) for t in range(N)] if r0 == N - 1 else []) \
        + ([('O', r0, t) for t in range(N)] if r0 == 0 else [])
    for pin in links:
        z = zroot(r0, pin)
        for k, val in z.items():
            root_max = max(root_max, val)
            root_ratio = max(root_ratio, val / vw(k))
            if k[0] in ('n', 'e'):
                zr_max[k] = max(zr_max.get(k, 0.0), val)
print(f"root states: max z {root_max:.6f}, max z/v {root_ratio:.6f}")

# Child states on the + side of root r0 (by mirror symmetry this covers - sides).
child_max = 0.0
child_ratio = 0.0
sub_ratio = {'n': 0.0, 'e': 0.0, 'r': 0.0, 'o': 0.0}
for r0 in range(N - 1):
    Vpar = {k: v for k, v in zr_max.items() if k[1] == r0}
    for a in range(r0 + 1, N):
        Vnew = {}
        for p in range(N):
            S, Rt = SUB[(a, p)], RET[(a, p)]
            for k in KEYS[(a, p)]:
                val = S[k] + sum(w * Vpar[s] for s, w in Rt[k].items())
                child_max = max(child_max, val)
                child_ratio = max(child_ratio, val / vw(k))
                sub_ratio[k[0]] = max(sub_ratio[k[0]], S[k] / (1.0 if k[0] == 'n' else (1.2 if k[0] == 'e' else 1.0)))
                if k[0] in ('n', 'e'):
                    Vnew[k] = max(Vnew.get(k, 0.0), val)
        Vpar = Vnew
print(f"child states (all pins, all root rows, upper bound): max z {child_max:.6f}, max z/v {child_ratio:.6f}")
print(f"child within-subtree cost: normal {sub_ratio['n']:.4f} (cap U=3.8), end/1.2 {sub_ratio['e']:.4f} "
      f"(cap U=3.8), rung {sub_ratio['r']:.4f} (cap Y=4.4), outward {sub_ratio['o']:.4f} (cap Y=4.4)")

# per-type root maxima, to compare with the caps W (normal), lam W (end), Z (outward rung)
tm = {}
for (r0, pin), z in ROOT.items():
    for k, val in z.items():
        tm[k[0]] = max(tm.get(k[0], 0.0), val)
print("root per-type max z:", {k: round(v, 6) for k, v in sorted(tm.items())},
      "(caps: n 4, e 4.8, o/O 4.6)")
