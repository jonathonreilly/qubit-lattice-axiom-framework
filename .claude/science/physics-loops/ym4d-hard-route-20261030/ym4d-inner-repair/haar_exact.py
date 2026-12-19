#!/usr/bin/env python3
"""Row 2167. Exact Haar integrals of products of SU(2) plaquette characters.

Derivation path (independent of Schur/character gluing and of pairing sums):
  g = [[a+ib, c+id], [-c+id, a-ib]],  (a,b,c,d) uniform on S^3.
  Monomial integrals on S^3:  prod (2e_i-1)!! / prod_{m<n} (4+2m),  n = sum e_i,
  zero if any exponent is odd.
Each link tensor  T = int  prod_occurrences (g or g^dagger)_{row,col}  is built
entry by entry from these monomial integrals, then the index network of the
plaquette traces is contracted with exact integers.
Checks: int a^2 = 1/4, int a^10 = 21/512, cube = 1/16.
"""
import itertools, sys
from fractions import Fraction as Fr
import numpy as np

def dfact(n):
    r = 1
    while n > 1:
        r *= n; n -= 2
    return r

def mono(e):
    if any(x & 1 for x in e):
        return Fr(0)
    n = sum(e) // 2
    num = 1
    for x in e:
        num *= dfact(x - 1)
    den = 1
    for m in range(n):
        den *= 4 + 2 * m
    return Fr(num, den)

assert mono((2, 0, 0, 0)) == Fr(1, 4)
assert mono((10, 0, 0, 0)) == Fr(21, 512)
# consistency: int (a^2+b^2+c^2+d^2)^2 = 1
assert 4 * mono((4, 0, 0, 0)) + 12 * mono((2, 2, 0, 0)) == 1

# entry polynomials: dict exponent -> (re, im) Fractions
def lin(coefs):  # coefs: list of (var, re, im)
    p = {}
    for v, re, im in coefs:
        e = [0, 0, 0, 0]; e[v] = 1
        p[tuple(e)] = (Fr(re), Fr(im))
    return p

G = {(0, 0): lin([(0, 1, 0), (1, 0, 1)]), (0, 1): lin([(2, 1, 0), (3, 0, 1)]),
     (1, 0): lin([(2, -1, 0), (3, 0, 1)]), (1, 1): lin([(0, 1, 0), (1, 0, -1)])}
def conj(p):
    return {e: (re, -im) for e, (re, im) in p.items()}
GD = {(i, j): conj(G[(j, i)]) for i in range(2) for j in range(2)}

def pmul(p, q):
    r = {}
    for e1, (a1, b1) in p.items():
        for e2, (a2, b2) in q.items():
            e = tuple(x + y for x, y in zip(e1, e2))
            re, im = r.get(e, (Fr(0), Fr(0)))
            r[e] = (re + a1 * a2 - b1 * b2, im + a1 * b2 + b1 * a2)
    return r

def pint(p):
    re = sum(c[0] * mono(e) for e, c in p.items())
    im = sum(c[1] * mono(e) for e, c in p.items())
    assert im == 0
    return re

_cache = {}
def link_tensor(signs):
    """signs: tuple of +1 (g) / -1 (g^dagger). Returns (integer array, denominator)."""
    if signs in _cache:
        return _cache[signs]
    n = len(signs)
    vals = {}
    for idx in itertools.product(range(2), repeat=2 * n):
        p = {(0, 0, 0, 0): (Fr(1), Fr(0))}
        for k, s in enumerate(signs):
            ent = (G if s > 0 else GD)[(idx[2 * k], idx[2 * k + 1])]
            p = pmul(p, ent)
        vals[idx] = pint(p)
    den = 1
    for v in vals.values():
        den = den * v.denominator // np.gcd(den, v.denominator)
    den = int(den)
    arr = np.zeros((2,) * (2 * n), dtype=np.int64)
    for idx, v in vals.items():
        arr[idx] = int(v * den)
    _cache[signs] = (arr, den)
    return arr, den

def contract(strands):
    """strands: list of closed loops; a loop is a list of (link, sign) steps.
    A loop contributes tr(prod of g^sign). Returns exact Fraction of the Haar integral."""
    occ = {}   # link -> list of (sign, rowindex, colindex)
    nidx = 0
    for loop in strands:
        m = len(loop)
        base = nidx; nidx += m
        for j, (l, s) in enumerate(loop):
            occ.setdefault(l, []).append((s, base + j, base + (j + 1) % m))
    assert nidx <= 52
    letters = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ'
    ops, subs, den = [], [], 1
    for l, lst in occ.items():
        arr, d = link_tensor(tuple(s for s, _, _ in lst))
        den *= d
        ops.append(arr)
        subs.append(''.join(letters[r] + letters[c] for _, r, c in lst))
    # own pairwise elimination: every index sits on exactly two legs
    tens = [(a, list(sub)) for a, sub in zip(ops, subs)]
    def selftrace(a, ix):
        while True:
            dup = [x for x in set(ix) if ix.count(x) == 2]
            if not dup:
                return a, ix
            x = dup[0]; i = ix.index(x); j = ix.index(x, i + 1)
            a = np.trace(a, axis1=i, axis2=j)
            ix = [y for y in ix if y != x]
    tens = [selftrace(a, ix) for a, ix in tens]
    while len(tens) > 1:
        best = None
        for i in range(len(tens)):
            for j in range(i + 1, len(tens)):
                sh = set(tens[i][1]) & set(tens[j][1])
                if not sh:
                    continue
                size = len(tens[i][1]) + len(tens[j][1]) - 2 * len(sh)
                if best is None or size < best[0]:
                    best = (size, i, j, sh)
        if best is None:      # disconnected pieces: scalars multiply
            a, ix = tens.pop(); b, jx = tens.pop()
            assert not ix and not jx
            tens.append((a * b, []))
            continue
        size, i, j, sh = best
        assert size <= 22
        a, ix = tens[i]; b, jx = tens[j]
        sh = list(sh)
        c = np.tensordot(a, b, axes=([ix.index(x) for x in sh], [jx.index(x) for x in sh]))
        kx = [x for x in ix if x not in sh] + [x for x in jx if x not in sh]
        tens = [t for k, t in enumerate(tens) if k not in (i, j)] + [selftrace(c, kx)]
    val = tens[0][0]
    assert tens[0][1] == []
    return Fr(int(val), den)

def face_loop(v0, e1, e2):
    """plaquette at vertex v0 spanned by unit vectors e1,e2; steps as (link, sign).
    link = (lower endpoint, axis)."""
    def add(v, e): return tuple(x + y for x, y in zip(v, e))
    ax1, ax2 = e1.index(1), e2.index(1)
    v1 = add(v0, e1); v3 = add(v0, e2)
    return [((v0, ax1), +1), ((v1, ax2), +1), ((v3, ax1), -1), ((v0, ax2), -1)]

def cube_faces(origin, axes, dim=4):
    """six faces of the unit cube at origin spanned by three axes; returns dict key->loop"""
    def unit(a): return tuple(1 if i == a else 0 for i in range(dim))
    faces = {}
    for (a, b) in itertools.combinations(axes, 2):
        c = [x for x in axes if x not in (a, b)][0]
        for h in (0, 1):
            v0 = tuple(o + (h if i == c else 0) for i, o in enumerate(origin))
            faces[(v0, a, b)] = face_loop(v0, unit(a), unit(b))
    return faces

def main():
    out = []
    O = (0, 0, 0, 0)
    A = cube_faces(O, (0, 1, 2))
    v = contract(list(A.values()))
    out.append(('cube, all labels 1', v)); assert v == Fr(1, 16)

    # two cubes sharing the face x0 = 1 (straight): B at origin (1,0,0,0)
    B = cube_faces((1, 0, 0, 0), (0, 1, 2))
    mid = [k for k in A if k in B]
    assert len(mid) == 1
    m = mid[0]
    outer = [f for k, f in A.items() if k != m] + [f for k, f in B.items() if k != m]
    v = contract(outer); out.append(('straight ten-face shell', v))
    v = contract(outer + [A[m]]); out.append(('straight, middle label 1 kept', v))
    # chi_2(U) = (tr(U)^2 + tr(U^2))/2
    n1 = contract(outer + [A[m], A[m]])
    n2 = contract(outer + [A[m] + A[m]])
    v = (n1 + n2) / 2
    out.append(('straight, middle label 2: tr^2 network', n1))
    out.append(('straight, middle label 2: tr(U^2) network', n2))
    out.append(('straight, middle label 2: chi_2 value', v))
    straight = v

    # bent pair: B' spanned by axes (1,2,3) at origin O shares the face (O;1,2) with A
    Bb = cube_faces(O, (1, 2, 3))
    mid = [k for k in A if k in Bb]
    assert len(mid) == 1
    m = mid[0]
    outer = [f for k, f in A.items() if k != m] + [f for k, f in Bb.items() if k != m]
    v = contract(outer); out.append(('bent ten-face shell', v))
    n1 = contract(outer + [A[m], A[m]]); n2 = contract(outer + [A[m] + A[m]])
    bent = (n1 + n2) / 2
    out.append(('bent, middle label 2: chi_2 value', bent))

    # two cubes meeting in exactly one link: A and the cube at (0,-1,-1,0)... use axes (0,1,3) shifted
    # contact link ((0,0,0,0), axis 0); second cube spanned by (0,1,2) at origin (0,-1,-1,0)
    C = cube_faces((0, -1, -1, 0), (0, 1, 2))
    assert not [k for k in A if k in C]
    la = {s[0] for f in A.values() for s in f}; lc = {s[0] for f in C.values() for s in f}
    assert la & lc == {((0, 0, 0, 0), 0)}
    v = contract(list(A.values()) + list(C.values()))
    out.append(('two cubes meeting in one link', v)); assert v == Fr(1, 256)

    for name, v in out:
        print(f'{name}: {v}')
    assert straight == Fr(1, 256) and bent == Fr(1, 256)
    print('CHECK PASS: middle label 2 value 1/256 on straight and bent pairs')

if __name__ == '__main__':
    main()
