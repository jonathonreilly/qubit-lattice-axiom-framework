"""Row 2132 check, item 2. Exact k-step row of B_U for the t = pi/6 constant-flux exterior.

Works on a torus of period 1200 (a multiple of 12) with the root far from the wrap,
so every walk of <= 11 steps is a Z^4 walk. The exterior has period 12, and the
radius-11 neighbourhood of the root spans 24 distinct values per coordinate, so 24^4 gives the same rows.
Each transport R_vw is y -> l y r with l, r = exp(i pi n/6) read off from the explicit
quaternion build of flux_build.py.  On H = C + C j it is block diagonal:
  z -> zeta^(a+b) z on C,   z j -> zeta^(a-b) z j on Cj   (j e^{ib} = e^{-ib} j).
Blocks are propagated exactly in Z[zeta_12] (basis 1, z, z^2, z^3; z^4 = z^2 - 1).
Reports for every root arc f = (v, w) into a selected link w at the origin:
  full and boxed (Q = [-10, 11]^4 around the root, both endpoints of every visited
  node in Q) row sums with block operator norm, HS norm, and HS/2, k = 1..11,
  with certified lower bounds, and r(1)^k times them against 1.
Run: python3 -I box_rowsum.py
"""
import sys
from fractions import Fraction as Fr
from math import isqrt
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import flux_build as fb

fb.L = 1200
OFF = 600
LO, HI = OFF - 10, OFF + 11


def in_box(node):
    z, i = node
    if not all(LO <= c <= HI for c in z):
        return False
    return LO <= z[i] + 1 <= HI


_nb = {}


def neighbours(v, pair):
    """dict w -> (a, b) phase indices with R_vw = (expi a, expi b)."""
    if v in _nb:
        return _nb[v]
    z, i = v
    out = {}
    for j in range(4):
        if j == i:
            continue
        for sh in (0, -1):
            b = fb.mv(z, j, sh)
            a_, c_ = min(i, j), max(i, j)
            corners = [b, fb.mv(b, a_), fb.mv(fb.mv(b, a_), c_), fb.mv(b, c_)]
            links = [fb.link_of(corners[k], corners[(k + 1) % 4]) for k in range(4)]
            sel = [l for l in links if fb.colour(*l) in pair]
            assert len(sel) == 2 and v in sel
            w = sel[0] if sel[1] == v else sel[1]
            Xv, Yv = fb.XY(v, pair)
            Xw, Yw = fb.XY(w, pair)
            s0 = corners.index(Xv)
            step = 1 if corners[(s0 + 1) % 4] == Yv else -1
            walk = [corners[(s0 + step * m) % 4] for m in range(5)]
            pyw = walk.index(Yw, 1)
            pxw = walk.index(Xw, 1)
            assert pxw == pyw + 1
            A = fb.ONE
            for m in range(1, pyw):
                A = fb.qmul(A, fb.transport(walk[m], walk[m + 1]))
            B = fb.ONE
            for m in range(pxw, 4):
                B = fb.qmul(B, fb.transport(walk[m], walk[m + 1]))
            la = fb.phase_index(fb.qconj(B))
            ra = fb.phase_index(fb.qconj(A))
            assert la is not None and ra is not None
            out[w] = (la, ra)
    assert len(out) == 6
    _nb[v] = out
    return out


# Z[zeta12]
def _zeta(c):
    return (-c[3], c[0], c[1] + c[3], c[2])


_POW = []
for _m in range(12):
    cols = []
    for e in range(4):
        b = [0, 0, 0, 0]
        b[e] = 1
        b = tuple(b)
        for _ in range(_m):
            b = _zeta(b)
        cols.append(b)
    _POW.append(cols)


def zmul_pow(c, m):
    cols = _POW[m % 12]
    return tuple(sum(c[e] * cols[e][r] for e in range(4)) for r in range(4))


def zadd(p, q):
    return tuple(a + b for a, b in zip(p, q))


def abs2_twice(c):
    """2|c|^2 as (A, B) meaning A + B sqrt3 (exact)."""
    # c = c0 + c1 z + c2 z^2 + c3 z^3, z = (sqrt3 + i)/2, z^2 = (1 + i sqrt3)/2, z^3 = i
    # 2 Re c = (2c0 + c2) + c1 sqrt3 ; 2 Im c = (c1 + 2c3) + c2 sqrt3
    a0, a1, a2, a3 = c
    re = (2 * a0 + a2, a1)
    im = (a1 + 2 * a3, a2)
    sq = lambda p: (p[0] * p[0] + 3 * p[1] * p[1], 2 * p[0] * p[1])
    r2, i2 = sq(re), sq(im)
    # 4|c|^2 = r2 + i2 ; return 2|c|^2 as Fraction pair
    return (Fr(r2[0] + i2[0], 2), Fr(r2[1] + i2[1], 2))


S3_LO, S3_HI = Fr(1732050807568877, 10**15), Fr(1732050807568878, 10**15)
assert S3_LO**2 < 3 < S3_HI**2


def val_lo(p):
    A, B = p
    return A + B * (S3_LO if B >= 0 else S3_HI)


def sqrt_lo(x):
    if x <= 0:
        return Fr(0)
    S = 10**30
    return Fr(isqrt(int(x * S * S)), S)


def r1_bounds():
    """Certified r(1) = I2(1)/I1(1) bounds from the series sum_j (1/2)^(2j+n)/(j!(j+n)!)."""
    def I(n, terms):
        s = Fr(0)
        f = Fr(1)
        for j in range(terms):
            t = Fr(1, 2**(2 * j + n))
            for q in range(1, j + 1):
                t /= q
            for q in range(1, j + n + 1):
                t /= q
            s += t
        return s
    T = 12
    I1lo, I2lo = I(1, T), I(2, T)
    # tail after T terms is below twice the next term (ratio < 1/(4 T^2))
    nxt = lambda n: Fr(1, 2**(2 * T + n)) / (fact(T) * fact(T + n))
    return I2lo / (I1lo + 2 * nxt(1)), (I2lo + 2 * nxt(2)) / I1lo


def fact(n):
    r = 1
    for q in range(2, n + 1):
        r *= q
    return r


SC = 10**9


def vlow(c):
    """Integer lower bound of SC * V, V = 4|c|^2 = A + B sqrt3."""
    a0, a1, a2, a3 = c
    re = (2 * a0 + a2, a1)
    im = (a1 + 2 * a3, a2)
    A = re[0] ** 2 + 3 * re[1] ** 2 + im[0] ** 2 + 3 * im[1] ** 2
    B = 2 * re[0] * re[1] + 2 * im[0] * im[1]
    t = isqrt(3 * B * B * SC * SC)
    low = A * SC + (t if B >= 0 else -(t + 1))
    return max(low, 0)


def run_root(pair, w, v, rlo, kmax=11):
    ONEZ = (1, 0, 0, 0)
    ZERO = (0, 0, 0, 0)
    full = {(v, w): (ONEZ, ONEZ)}
    box = {(v, w): (ONEZ, ONEZ)}
    cfull = {(v, w): 1}
    cbox = {(v, w): 1}
    rows = []
    for k in range(1, kmax + 1):
        nf, nbx, ncf, ncb = {}, {}, {}, {}
        for (a, b), (c1, c2) in full.items():
            for y, (la, ra) in neighbours(b, pair).items():
                if y == a:
                    continue
                g = (b, y)
                d1 = zmul_pow(c1, la + ra)
                d2 = zmul_pow(c2, la - ra)
                o1, o2 = nf.get(g, (ZERO, ZERO))
                nf[g] = (zadd(o1, d1), zadd(o2, d2))
                ncf[g] = ncf.get(g, 0) + cfull[(a, b)]
        for (a, b), (c1, c2) in box.items():
            for y, (la, ra) in neighbours(b, pair).items():
                if y == a or not in_box(y):
                    continue
                g = (b, y)
                d1 = zmul_pow(c1, la + ra)
                d2 = zmul_pow(c2, la - ra)
                o1, o2 = nbx.get(g, (ZERO, ZERO))
                nbx[g] = (zadd(o1, d1), zadd(o2, d2))
                ncb[g] = ncb.get(g, 0) + cbox[(a, b)]
        full, box, cfull, cbox = nf, nbx, ncf, ncb
        res = {}
        for name, M in (('full', full), ('box', box)):
            op = hs = 0
            for c1, c2 in M.values():
                l1, l2 = vlow(c1), vlow(c2)
                op += isqrt(max(l1, l2) * SC)
                hs += isqrt((l1 + l2) * SC // 2)
            # |c| = sqrt(V)/2, HS = sqrt((V1+V2)/2): op sum in units of 2*SC, hs in units of SC
            res[name] = (Fr(op, 2 * SC), Fr(hs, SC))
        lost = sum(cfull.values()) - sum(cbox.values())
        rk = rlo**k
        rows.append((k, len(box), lost, res['box'][0], res['box'][1], rk))
    return rows


def main():
    rlo, rhi = r1_bounds()
    assert Fr(6, 25) < rlo and rhi < Fr(1, 4)
    print(f'r(1) in [{float(rlo):.12f}, {float(rhi):.12f}] (certified rationals; 6/25 < r < 1/4)')
    worst = {}
    for pair in fb.PAIRS:
        o = (OFF,) * 4
        for i in range(4):
            w = (o, i)
            if fb.colour(o, i) not in pair:
                continue
            for v in neighbours(w, pair):
                kind = 'parallel' if v[1] == i else 'adjacent'
                rows = run_root(pair, w, v, rlo)
                for (k, nends, lost, op, hs, rk) in rows:
                    key = (kind, k)
                    vals = (rk * op, rk * hs, rk * hs / 2, lost)
                    if key not in worst:
                        worst[key] = vals
                    else:
                        worst[key] = tuple(min(x, y) for x, y in zip(worst[key][:3], vals[:3])) + (max(worst[key][3], lost),)
    print('min over the 24 root arcs of each kind (both colour pairs, both axes, six arcs):')
    print(' kind      k  r^k*op_row(box)  r^k*HS_row(box)  r^k*HS/2_row(box)  max lost paths')
    for key in sorted(worst):
        a, b, c, lost = worst[key]
        print(f' {key[0]:9s}{key[1]:3d}  {float(a):15.6f}  {float(b):15.6f}  {float(c):17.6f}  {lost:6d}')
    ok_op = all(worst[k][0] > 1 for k in worst)
    ok_hs = all(worst[k][1] > 1 for k in worst)
    ok_hs2 = all(worst[k][2] > 1 for k in worst)
    print(f'certified > 1 for all k <= 11 and all root arcs: op {ok_op}, HS {ok_hs}, HS/2 {ok_hs2}')


if __name__ == '__main__':
    main()
