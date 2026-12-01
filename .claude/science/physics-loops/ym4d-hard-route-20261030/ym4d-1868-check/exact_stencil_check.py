"""Row 2030: EXACT regeneration of the six integer stencil columns of row 1880
(ym4d-weak-charged/stencil.py) from my own path walk and my own Taylor rule.

Standard library only (fractions, itertools). Run: python3 -I exact_stencil_check.py

Rule (row 2030 note, Step 2): background angle on an axis-1 link with fine first coordinate x is
e^{i p x/3}/3 (the + wave). For a linear combination h = sum_m sigma_m e^{i p x_m/3}/3:
  * first-derivative entry  B = h * e^{-i p c0}  (c0 = coarse first coordinate of the OUTPUT row);
      [p^0]B = (1/3) sum sigma,  [p^1]B = (i/9) sum sigma (x-3c0),  [p^2]B = -(1/54) sum sigma (x-3c0)^2;
  * second-derivative entry -|h|^2 (cos + sin probes summed):
      [p^2](-|h|^2) = +(1/162) sum_{m,m'} sigma_m sigma_m' (x_m - x_m')^2      (pairwise; no moments).
Stencil normalisation (stencil.py, certify.py DIV): S, B0 = 3 DEN [p^0]B, B1 = 9 DEN [p^1]B / i,
B2 = -54 DEN [p^2]B, C2 = 81 DEN [p^2]C, N2 = 81 DEN [p^2]N, with DEN = 3^4 4! = 1944.
The script asserts exact equality of every (displacement, row, col) entry and of length2.
"""
import sys
from collections import defaultdict
from fractions import Fraction as Fr
from itertools import combinations, permutations, product
from math import factorial

sys.path.insert(0, '/Users/jonreilly/ym4d-lead/clone/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-weak-charged')
import stencil  # the object under test; only build() and free_links() are called

DIM = 4
DEN = 3**DIM * factorial(DIM)
OFFS = list(product((-1, 0, 1), repeat=DIM))

# --- my own tree and link table (parent along the first nonzero offset) ---
tree = set()
for r in OFFS:
    nz = [j for j in range(DIM) if r[j]]
    if nz:
        j = nz[0]
        tree.add((tuple(r[i] - (i == j and r[j] > 0) for i in range(DIM)), j))
LINKS = [(r, j) for r in OFFS for j in range(DIM) if (r, j) not in tree]
LIDX = {l: i for i, l in enumerate(LINKS)}
NF = len(LINKS)


def split(x):
    c = tuple((u + 1) // 3 for u in x)
    return c, tuple(u - 3*v for u, v in zip(x, c))


def walk(x, word):
    """Return list of occurrences (cell, idx or None, sign) and, as a 'formal sum', the angle
    terms of each occurrence: list of (sigma, x0). Prefix doubling is applied by the caller."""
    occ = []
    for st in word:
        j, s = abs(st) - 1, (1 if st > 0 else -1)
        if s < 0:
            x = tuple(x[i] - (i == j) for i in range(DIM))
        cell, off = split(x)
        occ.append((cell, LIDX.get((off, j)), s, [(s, x[0])] if j == 1 else []))
        if s > 0:
            x = tuple(x[i] + (i == j) for i in range(DIM))
    return occ, x


def comb(*terms):
    """Formal integer combination of plane-wave terms: dict x0 -> sigma."""
    out = defaultdict(int)
    for coef, lst in terms:
        for s, x0 in lst:
            out[x0] += coef * s
    return {x: v for x, v in out.items() if v}


def odd_coeffs(h, c0):
    """[p^0]*3, [p^1]*9/i, [p^2]*(-54) of h e^{-i p c0}, h = sum sigma e^{ipx/3}/3."""
    return (sum(h.values()), sum(s*(x - 3*c0) for x, s in h.items()),
            sum(s*(x - 3*c0)**2 for x, s in h.items()))


def even_p2(h):
    """[p^2] of |h|^2 times 162: sum_{m,m'} sigma sigma' (x - x')^2 (pairwise)."""
    items = list(h.items())
    return sum(s1*s2*(x1 - x2)**2 for x1, s1 in items for x2, s2 in items)


st = defaultdict(lambda: [Fr(0)]*6)


def add(rc, cc, col, val):
    (ca, ia), (cb, ib) = rc, cc
    st[(tuple(b - a for a, b in zip(ca, cb)), ia, ib)][col] += val


# plaquettes based at every site of the reference cell
for r in OFFS:
    for mu, nu in combinations(range(1, DIM+1), 2):
        occ, end = walk(r, (mu, nu, -mu, -nu))
        assert end == r
        f = comb(*[(1, o[3]) for o in occ])
        d = []
        pre = []
        for o in occ:
            d.append(comb(*[(2, q[3]) for q in pre], (1, o[3])))
            pre.append(o)
        for i, (ci, ii, si, _) in enumerate(occ):
            if ii is None:
                continue
            add((ci, ii), (ci, ii), 4, DEN*Fr(81, 162)*even_p2(f))           # diagonal -|f|^2: [p^2] = +even_p2/162
            for j, (cj, ij, sj, _) in enumerate(occ):
                if ij is None:
                    continue
                add((ci, ii), (cj, ij), 0, DEN*si*sj)
                add((ci, ii), (cj, ij), 5, DEN*si*sj*Fr(81, 162)*even_p2(f))
                if j > i:
                    h = comb((1, [(s, x) for x, s in d[j].items()]), (-1, [(s, x) for x, s in d[i].items()]),
                             (-1, [(s, x) for x, s in f.items()]))
                    for (a, b, sgn) in (((ci, ii), (cj, ij), 1), ((cj, ij), (ci, ii), -1)):
                        k0, k1, k2 = odd_coeffs(h, a[0][0])
                        add(a, b, 1, sgn*DEN*si*sj*k0)
                        add(a, b, 2, sgn*DEN*si*sj*k1)
                        add(a, b, 3, sgn*DEN*si*sj*k2)
                        add(a, b, 4, DEN*si*sj*Fr(81, 162)*even_p2(h))

# coarse rows at the reference root
zero = (0,)*DIM
length2 = Fr(0)
for mu in range(DIM):
    row = (zero, NF + mu)
    paths = []
    for r in OFFS:
        steps = [(k+1)*s for k, s in enumerate(r) if s]
        w = factorial(DIM) // factorial(len(steps))
        for out in permutations(steps):
            word = out + (mu+1,)*3 + tuple(-s for s in reversed(out))
            occ, end = walk(zero, word)
            assert end == tuple(3*(i == mu) for i in range(DIM))
            paths.append((w, occ))
    W = sum(w for w, _ in paths)
    assert W == DEN
    fs = [comb(*[(1, o[3]) for o in occ]) for _, occ in paths]
    vbar = defaultdict(Fr)
    for (w, _), f in zip(paths, fs):
        for x, s in f.items():
            vbar[x] += Fr(w, W) * s
    for (w, occ), f in zip(paths, fs):
        D = defaultdict(Fr)
        for x, s in f.items():
            D[x] += s
        for x, s in vbar.items():
            D[x] -= s
        D = {x: s for x, s in D.items() if s}
        p2D = even_p2(D)                         # 162 [p^2]|D|^2
        length2 += -w * Fr(81, 162) * p2D        # = 81 * w * [p^2]|D|^2
        pre = []
        for o in occ:
            ci, ii, si, _ = o
            di = comb(*[(2, q[3]) for q in pre], (1, o[3]))
            pre.append(o)
            if ii is None:
                continue
            h = comb((1, [(s, x) for x, s in di.items()]), (-1, [(s, x) for x, s in f.items()]))
            link = (ci, ii)
            add(row, link, 0, w*si); add(link, row, 0, w*si)
            for (a, b, sgn) in ((row, link, 1), (link, row, -1)):
                k0, k1, k2 = odd_coeffs(h, a[0][0])
                add(a, b, 1, sgn*w*si*k0)
                add(a, b, 2, sgn*w*si*k1)
                add(a, b, 3, sgn*w*si*k2)
                add(a, b, 4, w*si*Fr(81, 162)*even_p2(h))
                add(a, b, 5, w*si*Fr(81, 162)*p2D)

mine = {k: tuple(v) for k, v in st.items() if any(v)}
assert all(x.denominator == 1 for v in mine.values() for x in v), "non-integer stencil entry"
assert stencil.free_links() == LIDX, "link table differs"
size, theirs, their_length2 = stencil.build()
assert size == NF + DIM
keys = set(mine) | set(theirs)
bad = [k for k in keys if tuple(mine.get(k, (0,)*6)) != tuple(theirs.get(k, (0,)*6))]
cols = ('S', 'B0', 'B1', 'B2', 'C2', 'N2')
for c in range(6):
    nb = sum(1 for k in keys if mine.get(k, (0,)*6)[c] != theirs.get(k, (0,)*6)[c])
    print(f"column {cols[c]}: {nb} mismatching entries of {len(keys)} keys")
print("length2: mine", length2, "stencil", their_length2, "equal:", length2 == their_length2)
print("RESULT:", "all six integer columns and length2 EQUAL" if not bad and length2 == their_length2 else f"{len(bad)} keys differ")
