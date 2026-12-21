"""Exact finite diagnostics for the local sign choice. Run with python3 -B -W error."""
from fractions import Fraction as Q
from itertools import combinations, product


def gf2rank(rows):
    basis = {}
    for x in rows:
        while x:
            p = x.bit_length()
            if p not in basis:
                basis[p] = x
                break
            x ^= basis[p]
    return len(basis)


def torus(n):
    sites = list(product(range(n), repeat=3))
    pairs = list(combinations(range(3), 2))
    index = {x: j for j, x in enumerate(sites)}

    def step(x, i):
        return tuple((a+(i == j)) % n for j, a in enumerate(x))

    def vector(x, i):
        return 1 << (3*index[x]+i)

    edge_faces = [0]*(3*n**3)
    face_cubes = [0]*(3*n**3)
    vertex_edges = [0]*n**3
    for x in sites:
        for i in range(3):
            b = vector(x, i)
            vertex_edges[index[x]] |= b
            vertex_edges[index[step(x, i)]] |= b
        for j, (a, b) in enumerate(pairs):
            f = vector(x, j)
            for y, i in ((x, a), (x, b), (step(x, a), b), (step(x, b), a)):
                edge_faces[3*index[y]+i] |= f
            k = 3-a-b
            for y in (x, tuple((v-(i == k)) % n for i, v in enumerate(x))):
                face_cubes[3*index[x]+j] |= 1 << index[y]
    V = n**3
    assert gf2rank(vertex_edges) == V-1
    assert gf2rank(edge_faces) == 2*V-2
    assert gf2rank(face_cubes) == V-1
    assert 3*V-gf2rank(face_cubes)-gf2rank(edge_faces) == 3
    assert all(x.bit_count() == 6 for x in vertex_edges)
    assert all(x.bit_count() == 4 for x in edge_faces)
    assert all(x.bit_count() == 2 for x in face_cubes)
    alpha = Q(2)**(V+2-3*V)
    assert alpha * Q(2)**(-V-2) == Q(2)**(-3*V)
    # Exact temporal gradients alone miss three holonomy bits.
    assert alpha * Q(2)**(-V+1) == 8*Q(2)**(-3*V)
    # One flipped preferred face cannot be the curvature of a lift.
    assert gf2rank(edge_faces+[1]) == gf2rank(edge_faces)+1
    return V


def local_check():
    # Toy dual graph. Three complete vertex constraints, with free ends.
    # Every allowed discrepancy has even degree at the constrained vertices.
    # Vertex indices 3,4 have no constraints.
    edges = [(0,1),(1,2),(2,0),(1,3),(2,4)]
    def allowed(t):
        return all(sum(t[i] for i,e in enumerate(edges) if v in e) % 2 == 0
                   for v in range(3))
    words = [w for w in product(range(2), repeat=len(edges)) if allowed(w)]
    saw = False
    for w in words:
        for h in product((0,1,2), repeat=len(edges)):
            def score(z):
                return sum((2-a if u ^ v else a) for u,v,a in zip(w,z,h))
            best = min(map(score,words))
            for z in words:
                if z[0] == w[0] or score(z) != best:
                    continue
                saw = True
                comp = {0}
                while True:
                    near = {j for j,e in enumerate(edges) if w[j] != z[j]
                            and any(set(e) & set(edges[i]) & {0,1,2} for i in comp)}
                    if near <= comp:
                        break
                    comp |= near
                flipped = tuple(v ^ (i in comp) for i,v in enumerate(z))
                assert allowed(flipped)
                assert sum(h[i] for i in comp) >= len(comp)
    assert saw


def mul(a,b):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]


def power(a,n):
    return a if n == 1 else mul(a, power(a,n-1))


def tr(a):
    return sum(row[i] for i,row in enumerate(a))


def spectral_check():
    # Positive entries, but the retained kernel need not be PSD.
    a = [[Q(1,2)]*2 for _ in range(2)]
    b = [[Q(49,100),Q(1,2)],[Q(1,2),Q(49,100)]]
    assert b[0][0]-b[0][1] < 0
    for t in (4,6,8,10):
        c,d = power(a,t//2),power(b,t//2)
        loss = tr(power(a,t))-tr(power(b,t))
        diff = sum((x-y)**2 for r,s in zip(c,d) for x,y in zip(r,s))
        assert 0 <= diff <= loss <= Q(t,100)
        assert tr(power(b,t))/Q(99,100)**t == 1+Q(1,99)**t
    # On a rare binary state the heat is independent of the vacuum mass.
    for r in (1, 10**8):
        a = [[Q(r*r,r*r+1),Q(r,r*r+1)],[Q(r,r*r+1),Q(1,r*r+1)]]
        for q in (Q(1,3),Q(99,100),Q(1)):
            b = [[(1-q)*a[i][j]+q*(i==j) for j in range(2)] for i in range(2)]
            assert tr(power(b,2)) == 1+q*q
            assert (tr(power(b,2)) < Q(5,4)) == (q == Q(1,3))


if __name__ == "__main__":
    assert __debug__
    for n in (4,8):
        print("cochain ranks and reference mass", torus(n))
    local_check()
    spectral_check()
    # cos(pi/8) > .92 by two half angles, hence c0 < 2.6.
    assert (4*Q(92,100)**2-2)**2 < 2
    assert Q(16,1)/Q(26,10)-4 > 2
    print("component toggle, powers, rare state and scale checks passed")
