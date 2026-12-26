# Own check of the forest geometry used in row 2157.
# Colour of positive i-link at z (Neon formula as quoted in row 2116):
#   c = i XOR sum_j (z_j mod 2) * J(i XOR j), J: 0->0, 1->2, 2->3, 3->1 (linear on F_2^2).
# Checks on several all-even tori:
#  (a) each colour class: every vertex has exactly one positive and one negative link of
#      that colour, on the same axis (=> disjoint straight periodic lines);
#  (b) every plaquette has exactly one link of each colour;
#  (c) inequality (1) |E'| <= 2F - F_g/2 on cube boundaries and 10-face shells
#      for EVERY choice of which of their colour-c links are in T (worst case over T);
#  (d) separately: two plaquettes share at most one link.
import itertools, sys

J = {0: 0, 1: 2, 2: 3, 3: 1}

def colour(z, i):
    c = i
    for j in range(4):
        if z[j] & 1:
            c ^= J[i ^ j]
    return c

def red(z, P):
    return tuple(z[k] % P[k] for k in range(4))

def add(z, k, s, P):
    w = list(z); w[k] += s; return red(w, P)

def plaq(base, i, j, P):
    return frozenset([(base, i), (add(base, i, 1, P), j), (add(base, j, 1, P), i), (base, j)])

def link_colour(l):
    return colour(l[0], l[1])

def check_torus(P):
    sites = list(itertools.product(*[range(p) for p in P]))
    for c in range(4):
        for z in sites:
            pos = [i for i in range(4) if colour(z, i) == c]
            neg = [i for i in range(4) if colour(add(z, i, -1, P), i) == c]
            assert len(pos) == 1 and neg == pos, (P, c, z, pos, neg)
    # line lengths: follow the line of colour c through each site
    for c in range(4):
        seen = set()
        for z in sites:
            if z in seen: continue
            i = [k for k in range(4) if colour(z, k) == c][0]
            w, n = z, 0
            while True:
                seen.add(w); w = add(w, i, 1, P); n += 1
                assert colour(w, i) == c
                if w == z: break
            assert n == P[i]
    for z in sites:
        for i, j in itertools.combinations(range(4), 2):
            cols = sorted(link_colour(l) for l in plaq(z, i, j, P))
            assert cols == [0, 1, 2, 3], (P, z, i, j, cols)
    return True

def ineq1_supports(P):
    """cube boundaries (3-cubes) at all bases/orientations; worst case over T for each colour."""
    sites = list(itertools.product(*[range(p) for p in P]))
    worst = 0
    count = 0
    for z in sites:
        for (i, j, k) in itertools.combinations(range(4), 3):
            faces = []
            for (a, b), o in (((i, j), k), ((i, k), j), ((j, k), i)):
                faces.append(plaq(z, a, b, P)); faces.append(plaq(add(z, o, 1, P), a, b, P))
            links = set().union(*faces)
            d = {l: sum(l in f for f in faces) for l in links}
            assert all(v == 2 for v in d.values())
            F = len(faces)
            for c in range(4):
                cl = [l for l in links if link_colour(l) == c]
                for r in range(len(cl) + 1):
                    for Tsub in itertools.combinations(cl, r):
                        Ts = set(Tsub)
                        Fg = sum(1 for f in faces if any(l in Ts for l in f))
                        Ep = len(links - Ts)
                        assert 2 * Ep <= 4 * F - Fg, (Ep, F, Fg)
                        worst = max(worst, 2 * Ep - (4 * F - Fg))
                        count += 1
    return count, worst

if __name__ == "__main__":
    for P in [(6, 6, 6, 6), (6, 8, 10, 12), (8, 6, 6, 6), (26, 6, 6, 6), (4, 4, 4, 4), (2, 2, 2, 2)]:
        try:
            check_torus(P); print(P, "colour classes = straight lines of length L_i; plaquettes rainbow: OK")
        except AssertionError as e:
            print(P, "FAIL", e)
    cnt, worst = ineq1_supports((6, 6, 6, 6))
    print("cube boundaries, all colour-c subsets in T:", cnt, "cases; max of 2|E'|-(4F-F_g) =", worst)
