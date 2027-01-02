# Referee check of the lattice geometry in Theorem 8 (d), (e) and Remark 8.1 by enumeration on a torus of side bM.
import itertools

def add(a, i, L, n=1):
    b = list(a)
    b[i] = (b[i] + n) % L
    return tuple(b)

def links_of(pl, L):
    y, i, j = pl
    return frozenset([(y, i), (add(y, i, L), j), (add(y, j, L), i), (y, j)])

def sites_of(pl, L):
    y, i, j = pl
    return frozenset([y, add(y, i, L), add(y, j, L), add(add(y, i, L), j, L)])

def all_plaquettes(D, L):
    for y in itertools.product(range(L), repeat=D):
        for i in range(D):
            for j in range(i + 1, D):
                yield (y, i, j)

def single(D, b, M):
    return {(x, 0): (tuple(b * c for c in x), 0, 1) for x in itertools.product(range(M), repeat=D)}

def cube_faces(b, M):
    # central plaquettes of the six faces of the cube [0,3]^3 in each block
    out = {}
    for x in itertools.product(range(M), repeat=3):
        for ax in range(3):
            others = [i for i in range(3) if i != ax]
            for side in (0, 3):
                y = [b * c + 1 for c in x]
                y[ax] = b * x[ax] + side
                out[(x, (ax, side))] = (tuple(y), others[0], others[1])
    return out

def analyse(name, D, b, M, chosen):
    L = b * M
    pls = list(chosen.values())
    lk = [links_of(p, L) for p in pls]
    st = [sites_of(p, L) for p in pls]
    nl = sum(len(s) for s in lk)
    ns = sum(len(s) for s in st)
    dl = len(frozenset().union(*lk)) == nl
    ds = len(frozenset().union(*st)) == ns
    used = frozenset().union(*lk)
    tot = 0
    left = 0
    sharing = 0
    pset = set((p[0], p[1], p[2]) for p in pls)
    for p in all_plaquettes(D, L):
        tot += 1
        if links_of(p, L) & used:
            left += 1
            if p not in pset:
                sharing += 1
    # neighbours of one chosen plaquette
    nb = sum(1 for p in all_plaquettes(D, L) if p not in pset and links_of(p, L) & lk[0])
    # slices that contain links of the chosen plaquettes
    sl = [sorted(set(y[i] % b for (y, k) in used if k == i)) for i in range(D)]
    print("%-28s D=%d b=%d M=%d: links disjoint %s, sites disjoint %s; neighbours of one p_x: %d; left out %d of %d = %.4f per-block %.2f; 13/(3b^3) = %.4f, 26/b^3 = %.4f; slices (c mod b) with links of p_x: %s"
          % (name, D, b, M, dl, ds, nb, left, tot, left / tot, left / M ** D, 13 / (3 * b ** 3), 26 / b ** 3, sl))
    return left / tot

for b in (2, 3, 4, 5):
    f = analyse("one plaquette per block", 3, b, 4 if b < 4 else 2 if b > 4 else 3, single(3, b, 4 if b < 4 else 2 if b > 4 else 3))
for b in (4, 5, 6):
    f = analyse("Remark 8.1 (six per block)", 3, b, 2, cube_faces(b, 2))
analyse("one plaquette per block", 2, 2, 4, single(2, 2, 4))
analyse("one plaquette per block", 2, 3, 4, single(2, 3, 4))

# (d): number of good slices on the shorter way and on the longer way, compared with R(1-1/b)-1
bad = 0
for b in range(2, 8):
    for M in (4, 6):
        L = b * M
        for v in range(L):
            for R in range(1, L // 2 + 1):
                way1 = [(v + k) % L for k in range(R)]
                way2 = [(v + R + k) % L for k in range(L - R)]
                g1 = sum(1 for c in way1 if c % b)
                g2 = sum(1 for c in way2 if c % b)
                if min(g1, g2) < R * (1 - 1 / b) - 1 - 1e-12:
                    bad += 1
print("(d): violations of  min(good slices on the two ways) >= R(1-1/b)-1 :", bad)

# Remark 8.1: invariance of the set of bonds {<(x,kind),(x',kind)>} under the 48 rotations/reflections about the centre of a cube
def check_sym(b, M):
    L = b * M
    ch = cube_faces(b, M)
    inv = {}
    for key, p in ch.items():
        inv[sites_of(p, L)] = key
    bonds = set()
    for (x, kind) in ch:
        for i in range(3):
            bonds.add(frozenset([(x, kind), (add(x, i, M), kind)]))
    ok = True
    n = 0
    for perm in itertools.permutations(range(3)):
        for signs in itertools.product((1, -1), repeat=3):
            n += 1
            def g(y):
                z = [y[perm[i]] for i in range(3)]
                return tuple((z[i] if signs[i] == 1 else (3 - z[i])) % L for i in range(3))
            mp = {}
            for key, p in ch.items():
                im = frozenset(g(y) for y in sites_of(p, L))
                if im not in inv:
                    ok = False
                    break
                mp[key] = inv[im]
            if not ok:
                break
            img = set(frozenset(mp[k] for k in bd) for bd in bonds)
            if img != bonds:
                ok = False
        if not ok:
            break
    print("Remark 8.1 b=%d M=%d: V_j invariant under all %d rotations/reflections about a cube centre: %s" % (b, M, n, ok))
check_sym(4, 4)
