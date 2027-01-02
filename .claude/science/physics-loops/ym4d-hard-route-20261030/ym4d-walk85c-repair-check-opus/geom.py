"""Own geometry from the colour formula (no lane code). Links = (site tuple, axis)."""
J = (0, 2, 3, 1)

def colour(v, i):
    """Colour of the link along axis i at site v (either endpoint)."""
    h = sum(v) % 2
    b = 0
    for k in range(4):
        if v[k] % 2:
            b ^= J[k]
    return i ^ (J[i] if h else 0) ^ b

def colour_direct(v, i):
    """Row 2174 formula: i xor XOR_{j != i, v_j odd} J(i xor j); v = lower endpoint."""
    c = i
    for j in range(4):
        if j != i and v[j] % 2:
            c ^= J[i ^ j]
    return c

def add(v, k, s=1):
    w = list(v); w[k] += s; return tuple(w)

def link_key(v, i):
    return (v, i)  # lower endpoint convention

def plaquette_sides(v, i, j):
    """Plaquette with lower corner v in plane (i,j), i<j: four links (lower-endpoint keys)."""
    return [(v, i), (add(v, j), i), (v, j), (add(v, i), j)]

SEL = (0, 1)

def selected(l):
    return colour(l[0], l[1]) in SEL

def plaquettes_at(l):
    """The six plaquettes containing link l=(v,i), as (corner, i, j) normalized with i<j."""
    v, i = l
    out = []
    for j in range(4):
        if j == i: continue
        for s in (0, -1):
            c = add(v, j, s)
            a, b = min(i, j), max(i, j)
            out.append((c, a, b))
    return out

def sides(p):
    c, a, b = p
    return plaquette_sides(c, a, b)

def other_selected(p, l):
    ss = [s for s in sides(p) if selected(s)]
    assert len(ss) == 2 and l in ss, (p, l, ss)
    return ss[0] if ss[1] == l else ss[1]

def comp_sides(p):
    return [s for s in sides(p) if not selected(s)]

def arcs(l):
    """Out-arcs of selected link l: list of (plaquette, target link)."""
    return [(p, other_selected(p, l)) for p in plaquettes_at(l)]
