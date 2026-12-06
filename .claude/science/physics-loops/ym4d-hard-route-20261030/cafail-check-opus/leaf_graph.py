"""Independent build of the axial one-row leaf contact graph (rows 1854/1885).

Links are (base_vertex, direction) in Z^4. Two links are in contact when they
lie in a common unit plaquette. Exact integer counts only.
"""
from fractions import Fraction as F
import itertools

def add(v, mu, s=1):
    w = list(v); w[mu] += s; return tuple(w)

def plaquettes_of(link):
    v, mu = link
    out = []
    for nu in range(4):
        if nu == mu:
            continue
        for s in (0, -1):
            base = add(v, nu, s) if s else v
            a, b = sorted((mu, nu))
            # plaquette with corner base in plane (mu,nu): links (base,mu),(base,nu),(base+mu,nu),(base+nu,mu)
            out.append((base, a, b))
    return out

def plaq_links(p):
    base, a, b = p
    return {(base, a), (base, b), (add(base, a), b), (add(base, b), a)}

def leaf(N):
    sites = [(t, 0, 0, 0) for t in range(N)]
    normals = []
    for v in sites:
        normals += [(v, 2), (v, 3), (add(v, 2, -1), 2), (add(v, 3, -1), 3)]
    join = [(add(v, 1, -1), 1) for v in sites]
    outer = [(v, 1) for v in sites]
    ends = [((-1, 0, 0, 0), 0), ((N - 1, 0, 0, 0), 0)]
    free = normals + join + outer + ends
    return free, normals, join, sites

def contacts(free):
    fs = set(free)
    E = set()
    for l in free:
        for p in plaquettes_of(l):
            for m in plaq_links(p):
                if m != l and m in fs:
                    E.add(frozenset((l, m)))
    return E

ok = True
for N in (2, 3, 4, 8, 16):
    free, normals, join, sites = leaf(N)
    E = contacts(free)
    deg = {l: 0 for l in free}
    for e in E:
        for l in e:
            deg[l] += 1
    reg = set(deg.values()) == {6}
    pin = join[N // 2]
    E1 = {e for e in E if pin not in e}
    V1 = len(free) - 1
    # row 1885 pairs: P+ = {(v,2),(v,3)}, P- = {(v-e2,2),(v-e3,3)}
    pairs = []
    for v in sites:
        pairs.append(frozenset(((v, 2), (v, 3))))
        pairs.append(frozenset(((add(v, 2, -1), 2), (add(v, 3, -1), 3))))
    paired_in_E1 = [p for p in pairs if p in E1]
    E2 = E1 - set(pairs)
    # each pair face meets the block only in the pair
    pair_face_ok = True
    for v in sites:
        for p in [(v, 2, 3), (add(add(v, 2, -1), 3, -1), 2, 3)]:
            inter = plaq_links(p) & set(free)
            pair_face_ok &= len(inter) == 2
    rq1 = F(2 * len(E1), V1)
    rq2 = F(2 * len(E2), V1)
    c1 = (len(free) == 6 * N + 2 and reg and len(E1) == 18 * N and V1 == 6 * N + 1)
    c2 = len(E2) >= 16 * N and pair_face_ok
    # necessary bounds: x * rq < 1 with x = beta/4
    b1 = 4 / rq1; b2 = 4 / rq2
    c3 = b1 == F(6 * N + 1, 9 * N) and b2 <= F(6 * N + 1, 8 * N)
    ok &= c1 and c2 and c3
    print(f"N={N}: |V|={len(free)} 6-regular={reg} |E-pin|={len(E1)} V-pin={V1} "
          f"pairs deleted={len(paired_in_E1)} |E2|={len(E2)} pairfaces={pair_face_ok} "
          f"beta_1L<{b1} beta_2L<{b2} checks={c1 and c2 and c3}")
print("ALL PASS" if ok else "SOME FAIL")
