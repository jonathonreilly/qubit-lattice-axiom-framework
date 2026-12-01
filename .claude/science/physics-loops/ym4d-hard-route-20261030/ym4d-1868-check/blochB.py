"""Row 2030 test B: my own Bloch construction of the charged and neutral integrand at FINITE
external momentum p, from my hand derivation of the entry rules (row 2030 note, Step 2).

No moments, no stencil: the plane wave exp(i p x0/3)/3 enters with exact phases.
Same tree rule as row 1868/1880 (parent along the first nonzero offset), written independently.
Only used for float comparisons (corroboration, not a proof step).

  F_ch(k,p) = Re tr[X(k+p e0) B X(k) B^*] - Re tr[X(k) C] - 2 L(p)
  F_n(k,p)  = -1/2 Re tr[X(k) N] - L(p)
B = charged first-derivative symbol of the + wave (k -> k+p), C, N = (+,-) parts of the
charged and neutral second derivatives (cos + sin probes summed), L = sum over the four
rows of E|D|^2.  The bulk integrand of row 1880 should be f = [p^2] F.
"""
import sys
sys.path.append('/Users/jonreilly/Library/Python/3.13/lib/python/site-packages')
import os
for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[v] = "1"
import itertools as it
from math import factorial
import numpy as np

DIM = 4
OFFS = list(it.product((-1, 0, 1), repeat=DIM))


def tree_links():
    t = set()
    for r in OFFS:
        nz = [j for j in range(DIM) if r[j]]
        if not nz:
            continue
        j = nz[0]
        if r[j] > 0:
            base = tuple(r[i] - (i == j) for i in range(DIM))
        else:
            base = r
        t.add((base, j))
    return t


TREE = tree_links()
LINKS = [(r, j) for r in OFFS for j in range(DIM) if (r, j) not in TREE]
LIDX = {l: i for i, l in enumerate(LINKS)}
NF = len(LINKS)          # 244
NS = NF + DIM            # 248
assert NF == 244


def split(x):
    """absolute fine site -> (cell, offset in {-1,0,1})"""
    cell = tuple((u + 1) // 3 for u in x)
    return cell, tuple(u - 3*c for u, c in zip(x, cell))


def walk(x, word):
    """occurrences: (cell, index or None, sign, x0 of the link, axis)"""
    occ = []
    for st in word:
        j, s = abs(st) - 1, (1 if st > 0 else -1)
        if s < 0:
            x = tuple(x[i] - (i == j) for i in range(DIM))
        cell, off = split(x)
        occ.append((cell, LIDX.get((off, j)), s, x[0], j))
        if s > 0:
            x = tuple(x[i] + (i == j) for i in range(DIM))
    return occ, x


PLAQS = []
for r in OFFS:
    for mu, nu in it.combinations(range(1, DIM+1), 2):
        occ, end = walk(r, (mu, nu, -mu, -nu))
        assert end == r
        PLAQS.append(occ)

ROWPATHS = []
DEN = 3**DIM * factorial(DIM)
for mu in range(DIM):
    paths = []
    for r in OFFS:
        steps = [(k+1)*s for k, s in enumerate(r) if s]
        w = factorial(DIM) // factorial(len(steps))
        for out in it.permutations(steps):
            word = out + (mu+1,)*3 + tuple(-s for s in reversed(out))
            occ, end = walk((0,)*DIM, word)
            assert end == tuple(3*(i == mu) for i in range(DIM))
            paths.append((w / DEN, occ))
    ROWPATHS.append(paths)


class Entries:
    def __init__(self):
        self.r, self.c, self.d, self.v = [], [], [], []

    def add(self, ri, ci, disp, val):
        self.r.append(ri); self.c.append(ci); self.d.append(disp); self.v.append(val)

    def symbol(self, k):
        out = np.zeros((NS, NS), dtype=complex)
        ph = np.exp(1j * (np.array(self.d) @ np.asarray(k, float)))
        np.add.at(out, (np.array(self.r), np.array(self.c)), np.array(self.v) * ph)
        return out


def disp(a, b):
    return tuple(y - x for x, y in zip(a, b))


def build(p):
    """Entry lists for S, B (+ wave), C, N and the length L at external momentum p."""
    ang = lambda x0, j: (np.exp(1j*p*x0/3) / 3) if j == 1 else 0.0
    S, B, C, N = Entries(), Entries(), Entries(), Entries()

    def data(occ):
        pre = 0.0
        out = []
        for cell, idx, s, x0, j in occ:
            a = s * ang(x0, j)
            out.append((cell, idx, s, 2*pre + a))
            pre += a
        return pre, out   # f, [(cell, idx, s, d_i)]

    for occ in PLAQS:
        f, od = data(occ)
        for i, (ci, ii, si, di) in enumerate(od):
            if ii is None:
                continue
            C.add(ii, ii, disp(ci, ci), -abs(f)**2)
            for j, (cj, ij, sj, dj) in enumerate(od):
                if ij is None:
                    continue
                S.add(ii, ij, disp(ci, cj), si*sj)
                N.add(ii, ij, disp(ci, cj), -si*sj*abs(f)**2)
                if j > i:
                    h = dj - di - f
                    # + wave entry, reduced to the OUTPUT (row) cell: factor exp(-i p cell0)
                    B.add(ii, ij, disp(ci, cj), si*sj*h*np.exp(-1j*p*ci[0]))
                    B.add(ij, ii, disp(cj, ci), -si*sj*h*np.exp(-1j*p*cj[0]))
                    C.add(ii, ij, disp(ci, cj), -si*sj*abs(h)**2)
                    C.add(ij, ii, disp(cj, ci), -si*sj*abs(h)**2)
    L = 0.0
    zero = (0,)*DIM
    for mu, paths in enumerate(ROWPATHS):
        rc = NF + mu
        fs = [data(occ)[0] for _, occ in paths]
        vbar = sum(w*f for (w, _), f in zip(paths, fs))
        for (w, occ), f in zip(paths, fs):
            _, od = data(occ)
            D = f - vbar
            L += w * abs(D)**2
            for ci, ii, si, di in od:
                if ii is None:
                    continue
                S.add(rc, ii, disp(zero, ci), w*si)
                S.add(ii, rc, disp(ci, zero), w*si)
                h = di - f
                B.add(rc, ii, disp(zero, ci), w*si*h)                          # row cell = 0
                B.add(ii, rc, disp(ci, zero), -w*si*h*np.exp(-1j*p*ci[0]))     # output cell = ci
                C.add(rc, ii, disp(zero, ci), -w*si*abs(h)**2)
                C.add(ii, rc, disp(ci, zero), -w*si*abs(h)**2)
                N.add(rc, ii, disp(zero, ci), -w*si*abs(D)**2)
                N.add(ii, rc, disp(ci, zero), -w*si*abs(D)**2)
    return S, B, C, N, L


def F(k, p, built=None):
    S, B, C, N, L = built if built is not None else build(p)
    k = np.asarray(k, float)
    kp = k + np.array([p, 0, 0, 0])
    Sk = S.symbol(k); Skp = S.symbol(kp)
    X = np.linalg.inv(Sk); Xp = np.linalg.inv(Skp)
    Bk = B.symbol(k)
    sq = np.trace(Xp @ Bk @ X @ Bk.conj().T).real
    ch = sq - np.trace(X @ C.symbol(k)).real - 2*L
    ne = -0.5*np.trace(X @ N.symbol(k)).real - L
    herm = max(np.abs(Sk - Sk.conj().T).max(), np.abs(C.symbol(k) - C.symbol(k).conj().T).max())
    return ch, ne, herm, L


if __name__ == '__main__':
    print("links", NF, "plaquettes/cell", len(PLAQS), "paths/row", len(ROWPATHS[0]))
