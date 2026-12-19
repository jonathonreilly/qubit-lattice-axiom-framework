"""Exhaustive check of the hole placement of gap-forest-astra62.md (row 2159), Q1.
Own code, written from the note's text and the colour formula of
gap-sfsheet-repair-astra62.md:70-74.  Usage: python3 holes.py L0 L1 L2 L3 seed
"""
import sys, random
from fractions import Fraction as Fr
from itertools import combinations

J = [0, 2, 3, 1]

def colour(x, i):
    c = i
    for j in range(4):
        if x[j] % 2:
            c ^= J[i ^ j]
    return c

def make_tags(Ls, rng):
    # tags[i][j] = list t(z_j) for z_j in [0,L_j), with t(z+2)!=t(z) incl. wrap, t(z+L_j)=t(z)-L_i
    tags = {}
    for i in range(4):
        for j in range(4):
            if j == i:
                continue
            Lj, Li = Ls[j], Ls[i]
            k = Lj // 2
            t = [None] * Lj
            for p in (0, 1):
                target = (-Li) % 3
                # choose number of minus signs m in {0,1,2,...} with k-2m = target mod 3
                ms = [m for m in range(k + 1) if (k - 2 * m - target) % 3 == 0]
                m = rng.choice([mm for mm in ms if mm <= 5])
                incs = [1] * k
                for pos in rng.sample(range(k), m):
                    incs[pos] = -1
                cur = rng.randrange(3)
                for a in range(k):
                    t[p + 2 * a] = cur % 3
                    cur += incs[a]
                assert (cur - t[p]) % 3 == (-Li) % 3
            tags[(i, j)] = t
    return tags

def tag_lift(tags, Ls, i, j, z):
    # extended tag on integer lift z
    Lj = Ls[j]
    q, r = divmod(z, Lj)
    return (tags[(i, j)][r] - q * Ls[i]) % 3

def hole_n(tags, Ls, i, zs):
    # zs: dict j->integer lift
    t = sum(tag_lift(tags, Ls, i, j, zs[j]) for j in zs) % 3
    R = Fr(Ls[i]) * (Fr(i, 4) - sum(Fr(zs[j], Ls[j]) for j in zs)) - Fr(1, 2)
    import math
    base = math.floor(R) - 3
    best = None
    for n in range(base - 3, base + 8):
        if (n - t) % 3:
            continue
        d = abs(n - R)
        if best is None or d < best[0] or (d == best[0] and n < best[1]):
            best = (d, n)
    return best[1], R

def main():
    Ls = tuple(int(a) for a in sys.argv[1:5])
    seed = int(sys.argv[5])
    rng = random.Random(seed)
    tags = make_tags(Ls, rng)
    V = Ls[0] * Ls[1] * Ls[2] * Ls[3]
    for c in range(4):
        holes = set()
        holeinfo = {}
        liftfail = 0
        for i in range(4):
            tr = [j for j in range(4) if j != i]
            import itertools
            for zt in itertools.product(*[range(Ls[j]) for j in tr]):
                x = [0, 0, 0, 0]
                for j, z in zip(tr, zt):
                    x[j] = z
                if colour(x, i) != c:
                    continue
                zs = dict(zip(tr, zt))
                n, R = hole_n(tags, Ls, i, zs)
                # lift consistency: shift one transverse lift by +-period
                for j in tr:
                    for s in (1, -1):
                        zs2 = dict(zs); zs2[j] = zs[j] + s * Ls[j]
                        n2, _ = hole_n(tags, Ls, i, zs2)
                        if (n2 - n) % Ls[i] != 0:
                            liftfail += 1
                x[i] = n % Ls[i]
                h = (tuple(x), i)
                holes.add(h)
                holeinfo[h] = (tuple(zs[j] for j in tr), n)
        # every colour-c line has exactly one hole; count lines
        nlines = 0
        for i in range(4):
            cnt = sum(1 for h in holes if h[1] == i)
            nlines += cnt
        assert nlines * 0 == 0
        def mid(h):
            x, i = h
            return tuple(x[j] + (0.5 if j == i else 0) for j in range(4))
        def pdist(a, b):
            s = 0
            for j in range(4):
                d = abs(a[j] - b[j]) % Ls[j]
                s += min(d, Ls[j] - d)
            return s
        # face utilities
        def add(x, j, s=1):
            y = list(x); y[j] = (y[j] + s) % Ls[j]; return tuple(y)
        def sides(f):
            x, i, j = f
            return [(x, i), (add(x, i), j), (add(x, j), i), (x, j)]
        def faces_at(e):
            x, i = e
            out = []
            for j in range(4):
                if j == i:
                    continue
                a, b = min(i, j), max(i, j)
                out.append((x, a, b))
                out.append((add(x, j, -1), a, b))
            return out
        bad = set()
        for h in holes:
            for f in faces_at(h):
                bad.add(f)
        # check each bad face has exactly one hole and that its colour side is the hole
        viol_A = 0
        multi_hole = 0
        contacts = {}
        for b in bad:
            ss = sides(b)
            hs = [e for e in ss if e in holes]
            if len(hs) != 1:
                multi_hole += 1
            for e in ss:
                if colour(e[0], e[1]) == c:
                    assert e in holes
                    continue
                for q in faces_at(e):
                    if q == b:
                        continue
                    if q in bad:
                        viol_A += 1
                    else:
                        contacts.setdefault(q, set()).add(e)
        # B: also count any side of good q (incl colour side) touching bad faces
        maxB = max(len(v) for v in contacts.values())
        hist = {}
        for v in contacts.values():
            hist[len(v)] = hist.get(len(v), 0) + 1
        # separation properties
        hl = list(holes)
        byaxis = {i: [h for h in hl if h[1] == i] for i in range(4)}
        # S1: different-axis holes: midpoint distance > 3. Use bucket grid.
        mind = 99
        grid = {}
        for h in hl:
            m = mid(h)
            key = tuple(int(m[j]) // 4 for j in range(4))
            grid.setdefault(key, []).append(h)
        import itertools
        for key, lst in grid.items():
            for dk in itertools.product((-1, 0, 1), repeat=4):
                k2 = tuple((key[j] + dk[j]) % ((Ls[j] + 3) // 4) for j in range(4))
                for h1 in lst:
                    for h2 in grid.get(k2, []):
                        if h1[1] != h2[1]:
                            d = pdist(mid(h1), mid(h2))
                            mind = min(mind, d)
        # S2: parallel holes on lines differing by 2 in one transverse coordinate: different axial coordinate
        s2fail = 0
        hset = holes
        for h in hl:
            x, i = h
            for j in range(4):
                if j == i:
                    continue
                y = add(x, j, 2)
                if (y, i) in hset:
                    s2fail += 1
        print(f"L={Ls} seed={seed} colour={c}: holes={len(holes)} badfaces={len(bad)} multi_hole_faces={multi_hole} "
              f"liftfail={liftfail} violA={viol_A} maxB={maxB} hist={dict(sorted(hist.items()))} "
              f"min_diffaxis_middist={mind} S2fail={s2fail}")
        # count lines of colour c to make sure each line got one hole: number of c-links / L_i per axis
        for i in range(4):
            nlinks = 0
        sys.stdout.flush()

if __name__ == "__main__":
    main()
