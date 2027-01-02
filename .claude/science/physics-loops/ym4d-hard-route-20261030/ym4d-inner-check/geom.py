"""Own geometry for the two-colour graph G (row 2166 check). Coded from the text of
library/gap-sfsheet-repair-astra62.md (Two link colours): colour of positive i-link at z is
 i XOR  XOR_j (z_j mod 2) J(i XOR j),  J: 0->0, 1->2, 2->3, 3->1.
Links are (z0,z1,z2,z3,i) with z in Z^4 (or reduced mod periods L)."""
J = {0: 0, 1: 2, 2: 3, 3: 1}
E = [(1,0,0,0),(0,1,0,0),(0,0,1,0),(0,0,0,1)]

def colour(z, i):
    c = i
    for j in range(4):
        if z[j] % 2:
            c ^= J[i ^ j]
    return c

def add(z, e, L=None):
    w = tuple(a + b for a, b in zip(z, e))
    if L is not None:
        w = tuple(a % l for a, l in zip(w, L))
    return w

def plaq_sides(z, i, j, L=None):
    """sides of the plaquette based at z in plane (i,j), i<j: four links (z',axis)"""
    return [(z, i), (add(z, E[i], L), j), (add(z, E[j], L), i), (z, j)]

def plaqs_at_link(z, i, L=None):
    """the six plaquettes containing positive link (z,i): (base, a, b) with a<b"""
    out = []
    for j in range(4):
        if j == i:
            continue
        a, b = min(i, j), max(i, j)
        out.append((z, a, b))
        zm = add(z, tuple(-x for x in E[j]), L)
        out.append((zm, a, b))
    return out

SEL = (0, 1)

def split(p, L=None, sel=SEL):
    """returns (selected sides [2], unselected sides [2]) of plaquette p"""
    z, a, b = p
    sides = plaq_sides(z, a, b, L)
    cols = [colour(s[0], s[1]) for s in sides]
    assert sorted(cols) == [0, 1, 2, 3], (p, cols)
    s = [sides[k] for k in range(4) if cols[k] in sel]
    u = [sides[k] for k in range(4) if cols[k] not in sel]
    return s, u
