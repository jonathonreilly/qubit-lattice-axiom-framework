"""LP245 finite controls. Run with assertions enabled and Python 3.10+."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import exp, sqrt, log


def cell():
    # Build vertices first, then infer every edge from nearest-neighbor incidence.
    return {(x, y) for x in range(7) for y in range(7)
            if x in (0, 2, 6) or y in (0, 6)}


def adjacency(v):
    x, y = v
    return [(x+1, y), (x-1, y), (x, y+1), (x, y-1)]


def graph(k):
    vertices = set()
    for i, j in product(range(k), repeat=2):
        x, y = 10*i, 10*j
        vertices.update((x+a, y+b) for a, b in cell())
        if i+1 < k:
            vertices.update((x+a, y+3) for a in (7, 8, 9))
        if j+1 < k:
            vertices.update((x+3, y+a) for a in (7, 8, 9))
    edges = {(v, w) for v in vertices for w in adjacency(v)
             if w in vertices and v < w}
    return vertices, edges


def transport_test():
    vertices, edges = graph(1)
    # Rotate about i across the left side, and j across the right.
    cuts = [((0, 2), (0, 3)), ((6, 2), (6, 3))]
    tree = edges - set(cuts)
    seen = {(0, 0)}
    while True:
        nxt = seen | {v for v in vertices if any(
            w in seen and tuple(sorted((v,w))) in tree for w in adjacency(v))}
        if seen == nxt:
            break
        seen = nxt
    assert seen == vertices and len(tree) == len(vertices)-1
    # Fixed axes in imaginary coordinates under quaternion conjugation.
    actions = [(1,-1,-1), (-1,1,-1)]
    assert not any(all(row[i] == 1 for row in actions) for i in range(3))
    assert any(actions[0][i] == 1 for i in range(3))  # one holonomy fails


def pin_test(k):
    vertices, edges = graph(k)
    degree = Counter(v for e in edges for v in e)
    assert set(degree.values()) == {2,3} and set(degree) == vertices
    assert len(vertices) == 29*k*k + 6*k*(k-1)
    assert len(edges) == 30*k*k + 8*k*(k-1)
    # (a,b) encodes (a + i b sqrt(3))/2. Enumerate actual missing incidences.
    one, z, zbar = (2,0), (-1,1), (-1,-1)
    pins, fields, wall = set(), {}, {}
    for t in (0, 1):
        for e in edges:
            for layer in (0, 1):
                pins.add(('wall', t, layer, e))
        for v in vertices:
            missing = [w for w in adjacency(v) if w not in vertices]
            outside = ( -2,0 ) if len(missing) == 1 else zbar
            fields[t,v] = [outside]
            pins.add(('cross', 3*t-1, v))
            for w, a in zip(missing, [one, z]):
                e = tuple(sorted((v,w)))
                # Stored positive wall direction, reverse fields use its conjugate.
                wall[t,e] = a if v < w else (a[0], -a[1])
                pins.add(('cross', t, w))
                for layer in (0, 1):
                    pins.add(('wall', t, layer, e))
        for v in vertices:
            for w in adjacency(v):
                if w in vertices:
                    continue
                a, b = wall[t,tuple(sorted((v,w)))]
                fields[t,v].append((a,b if v<w else -b))
            h = fields[t,v]
            assert all(a*a+3*b*b == 4 for a,b in h)
            assert sum(a for a,b in h) == sum(b for a,b in h) == 0
            assert sum(a for a,b in h[:-1])**2 + 3*sum(b for a,b in h[:-1])**2 == 4
        for i,j in product(range(k),repeat=2):
            v=(10*i+2,10*j+3)
            assert fields[t,v] == [zbar,one,z]
            a,b = (sum(p[d] for p in fields[t,v][1:]) for d in (0,1))
            assert a*a+3*b*b == 4
    assert len(pins) <= 1000*k*k
    return len(vertices), len(edges), len(pins)


def signs():
    # Each cell is assigned a constant central sign in this restricted check.
    # A corridor in a sign field pays exactly 2 for unlike ends at its minimum.
    k=2
    boxes=list(product(range(k),repeat=2))
    e=[(v,w) for v in boxes for w in boxes if v<w and w in adjacency(v)]
    minimum=10**6
    for a,b in product(product((-1,1),repeat=k*k),repeat=2):
        if abs(sum(a)) > 2 and abs(sum(b)) > 2 and sum(a)*sum(b)>0:
            continue
        spatial=sum(2*(h[boxes.index(v)] != h[boxes.index(w)])
                    for h in (a,b) for v,w in e)
        temporal=2*len(cell())*sum(u != v for u,v in zip(a,b))
        minimum=min(minimum, spatial+temporal)
    assert minimum > 0
    # Without the temporal bonds, (+,+,+,+), (-,-,-,-) is a bad zero cost pair.
    return minimum


def gate(m, g):
    # Full transfer in states (gate, sign). Extract its odd block by matrix action.
    p = Q(1,m*m)
    r0 = 1-Q(g,m)
    r1 = 1-Q(1,m**5)
    st=list(product((0,1),(-1,1)))
    pi=[(p if a else 1-p)/2 for a,s in st]
    P=[[pi[j]*(1+s*t*(r1 if a*b else r0))
        for j,(b,t) in enumerate(st)] for a,s in st]
    assert all(sum(row)==1 and min(row)>0 for row in P)
    assert all(pi[i]*P[i][j]==pi[j]*P[j][i] for i,j in product(range(4),repeat=2))
    R=[[sum(P[i][j]*t for j,(b,t) in enumerate(st) if b==mode)
        for mode in range(2)] for i in (1,3)]
    tr=R[0][0]+R[1][1]
    det=R[0][0]*R[1][1]-R[0][1]*R[1][0]
    assert det>=0 and tr>0
    top=(float(tr)+sqrt(float(tr*tr-4*det)))/2
    assert float(r0)-1e-14 <= top <= float(r0+(r1-r0)*p)+1e-14
    # Distinct posterior weights. Check the rectangular conditional singular norm.
    for a,b in product([Q(1,10),Q(2,5),Q(9,10)],repeat=2):
        frob2=r0*r0*(1-a*b)+r1*r1*a*b
        det2=a*(1-a)*b*(1-b)*r0*r0*(r1-r0)**2
        norm=sqrt((float(frob2)+sqrt(float(frob2*frob2-4*det2)))/2)
        assert norm <= float(r0)+float(r1-r0)*sqrt(float(a*b))+1e-14
    return -m*log(top),float(m*(1-r1*r1))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('enable assertions')
    transport_test()
    print('k, free vertices per row, free edges per row, total pinned links')
    for k in (1,2,4):
        print(k,*pin_test(k))
    print('minimum restricted bad energy',signs())
    for m in (20,80,320):
        a,b=gate(m,1)
        c,d=gate(m,Q(1,m))
        assert a > .98 and c < 2/m and b==d
        print(f'm={m} physical edges {a:.8g} {c:.8g}, shared rare scaled loss {b:.8g}')
