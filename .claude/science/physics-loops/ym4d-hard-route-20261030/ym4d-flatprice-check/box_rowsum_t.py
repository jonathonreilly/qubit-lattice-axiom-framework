"""Row 2132 check, item 2 extension: boxed row sums for the constant-flux exterior at
t = pi/6 (P = 12, cross-check of box_rowsum.py) and t = pi/4 (P = 8, every 4-cycle
holonomy exactly -1, so no 4-cycle is delta-flat for ANY delta < pi in the common-centre
reading).  Phases are computed as integers (all link variables lie in the commuting
family exp(i t n)); for P = 12 they are cross-checked against the explicit quaternion
build (flux_build.py).  Blocks propagated exactly in Z[zeta_P].
Run: python3 -I box_rowsum_t.py P
"""
import sys
from fractions import Fraction as Fr
from math import isqrt
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import flux_build as fb
import box_rowsum as br

P = int(sys.argv[1])
assert P in (8, 12)
fb.L = 1200
OFF, LO, HI = br.OFF, br.LO, br.HI


def nphase(z, i):  # unreduced integer phase index of link (z, i)
    return sum(z[j] for j in range(i) if (i ^ j) in (1, 2))


def tphase(x, y):
    for i in range(4):
        if fb.mv(x, i) == y:
            return nphase(x, i)
        if fb.mv(y, i) == x:
            return -nphase(y, i)
    raise ValueError


_nb = {}


def neighbours(v, pair):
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
            w = sel[0] if sel[1] == v else sel[1]
            Xv, Yv = fb.XY(v, pair)
            Xw, Yw = fb.XY(w, pair)
            s0 = corners.index(Xv)
            step = 1 if corners[(s0 + 1) % 4] == Yv else -1
            walk = [corners[(s0 + step * m) % 4] for m in range(5)]
            pyw = walk.index(Yw, 1)
            pxw = walk.index(Xw, 1)
            assert pxw == pyw + 1
            An = sum(tphase(walk[m], walk[m + 1]) for m in range(1, pyw))
            Bn = sum(tphase(walk[m], walk[m + 1]) for m in range(pxw, 4))
            out[w] = ((-Bn) % P, (-An) % P)
    _nb[v] = out
    return out


# Z[zeta_P] arithmetic, basis 1..zeta^(d-1), d = 4 for both P = 8 (z^4 = -1) and P = 12
def zeta(c):
    if P == 8:
        return (-c[3], c[0], c[1], c[2])
    return (-c[3], c[0], c[1] + c[3], c[2])


POW = []
for m in range(P):
    cols = []
    for e in range(4):
        bvec = [0, 0, 0, 0]
        bvec[e] = 1
        bvec = tuple(bvec)
        for _ in range(m):
            bvec = zeta(bvec)
        cols.append(bvec)
    POW.append(cols)


def zmul_pow(c, m):
    cols = POW[m % P]
    return tuple(sum(c[e] * cols[e][r] for e in range(4)) for r in range(4))


SC = 10**9


def vlow(c):
    """Integer lower bound of SC * 4|c|^2."""
    a0, a1, a2, a3 = c
    if P == 8:   # zeta = (1+i)/sqrt2: 2Re = 2a0 + (a1 - a3) sqrt2, 2Im = 2a2 + (a1 + a3) sqrt2
        re, im, q = (2 * a0, a1 - a3), (2 * a2, a1 + a3), 2
    else:
        re, im, q = (2 * a0 + a2, a1), (a1 + 2 * a3, a2), 3
    A = re[0] ** 2 + q * re[1] ** 2 + im[0] ** 2 + q * im[1] ** 2
    B = 2 * re[0] * re[1] + 2 * im[0] * im[1]
    t = isqrt(q * B * B * SC * SC)
    low = A * SC + (t if B >= 0 else -(t + 1))
    return max(low, 0)


def run_root(pair, w, v, rlo, kmax=11):
    ONEZ, ZERO = (1, 0, 0, 0), (0, 0, 0, 0)
    box = {(v, w): (ONEZ, ONEZ)}
    rows = []
    for k in range(1, kmax + 1):
        nbx = {}
        for (a, b), (c1, c2) in box.items():
            for y, (la, ra) in neighbours(b, pair).items():
                if y == a or not br.in_box(y):
                    continue
                g = (b, y)
                d1, d2 = zmul_pow(c1, la + ra), zmul_pow(c2, la - ra)
                o1, o2 = nbx.get(g, (ZERO, ZERO))
                nbx[g] = (tuple(p + q for p, q in zip(o1, d1)), tuple(p + q for p, q in zip(o2, d2)))
        box = nbx
        op = hs = 0
        for c1, c2 in box.values():
            l1, l2 = vlow(c1), vlow(c2)
            op += isqrt(max(l1, l2) * SC)
            hs += isqrt((l1 + l2) * SC // 2)
        rk = rlo ** k
        rows.append((k, rk * Fr(op, 2 * SC), rk * Fr(hs, SC)))
    return rows


def main():
    rlo, rhi = br.r1_bounds()
    if P == 12:  # cross-check integer phases against the quaternion build
        cnt = 0
        for pair in fb.PAIRS:
            for dz in [(0, 0, 0, 0), (1, 0, 0, 0), (0, 1, 1, 0), (1, 1, 1, 1), (3, 5, 7, 2)]:
                z = tuple(OFF + d for d in dz)
                for i in range(4):
                    if fb.colour(z, i) in pair:
                        assert neighbours((z, i), pair) == br.neighbours((z, i), pair)
                        cnt += 1
        print(f'P=12: integer phases agree with the quaternion build at {cnt} nodes')
    # cycle holonomy at this flux: four plaquettes of flux t in an xor-1/2 plane
    print(f'P={P}: t = 2pi/{P}, four-cycle angle 4t = {Fr(8, P)} pi')
    worst = {}
    for pair in fb.PAIRS:
        o = (OFF,) * 4
        for i in range(4):
            if fb.colour(o, i) not in pair:
                continue
            w = (o, i)
            for v in neighbours(w, pair):
                kind = 'parallel' if v[1] == i else 'adjacent'
                for k, a, b in run_root(pair, w, v, rlo):
                    key = (kind, k)
                    worst[key] = (min(worst.get(key, (a, b))[0], a), min(worst.get(key, (a, b))[1], b))
    print(' kind      k  r^k*op_row(box)  r^k*HS_row(box)  r^k*HS/2_row(box)')
    for key in sorted(worst):
        a, b = worst[key]
        print(f' {key[0]:9s}{key[1]:3d}  {float(a):15.6f}  {float(b):15.6f}  {float(b/2):17.6f}')
    print(f'all > 1: op {all(x[0] > 1 for x in worst.values())}, HS {all(x[1] > 1 for x in worst.values())}, '
          f'HS/2 {all(x[1] > 2 for x in worst.values())}')


if __name__ == '__main__':
    main()
