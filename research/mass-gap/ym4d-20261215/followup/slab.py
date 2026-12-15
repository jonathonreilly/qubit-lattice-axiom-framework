"""Exact finite tests of the weak-Wilson plaquette argument in slab.md."""
from fractions import Fraction as Q
from itertools import product


def unit_times(a, b):
    return (a[0]*b[0] - sum(a[i]*b[i] for i in (1, 2, 3)),
            a[0]*b[1] + a[1]*b[0] + a[2]*b[3] - a[3]*b[2],
            a[0]*b[2] + a[2]*b[0] + a[3]*b[1] - a[1]*b[3],
            a[0]*b[3] + a[3]*b[0] + a[1]*b[2] - a[2]*b[1])


def check_mixed_derivative():
    basis = [(0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)]
    failure = 0
    for p in product(range(-2, 3), repeat=3):
        n = sum(v*v for v in p)
        g = tuple(Q(x, 1+n) for x in (1-n, *[2*v for v in p]))
        assert sum(x*x for x in g) == 1
        terms = [unit_times(unit_times(g, a), b)[0]**2 for a, b in product(basis, repeat=2)]
        assert sum(terms) == 2 + g[0]**2
        failure += (sum(terms)-terms[1] < 2)
    assert failure  # dropping an off-diagonal entry breaks the lower bound


def check_pivots(L=4):
    """Tree gauge and seam inventory on an actual four-torus."""
    all_sites = list(product(range(L), repeat=4))
    all_edges = {(x, j) for x in all_sites for j in range(4)}
    def forward(x, j):
        return x[:j] + ((x[j]+1) % L,) + x[j+1:]
    def square(x, i, j):
        return {(x, i), (forward(x, i), j), (forward(x, j), i), (x, j)}
    faces = {(x, i, j): square(x, i, j)
             for x in all_sites for i in range(4) for j in range(i+1, 4)}
    incidence = {e: set() for e in all_edges}
    for p, f in faces.items():
        assert len(f) == 4
        for e in f:
            incidence[e].add(p)
    assert {len(v) for v in incidence.values()} == {6}
    for (x, i, j), f in faces.items():
        assert incidence[x, i] & incidence[forward(x, i), j] == {(x, i, j)}
    tree = {(x, j) for x, j in all_edges if not any(x[:j]) and x[j] < L-1}
    assert len(tree) == L**4 - 1
    roots = {(x, j) for x, j in all_edges
             if x[j] == L-1 and sum(x) == L-1}
    assert len(roots) == 4
    known = tree | roots
    pivots = []
    for i in reversed(range(4)):
        for x in all_sites:
            if any(x[:i]) or x[i] == L-1:
                continue
            for j in range(i+1, 4):
                p = (x, i, j)
                new = (forward(x, i), j)
                assert faces[p] - known == {new}
                pivots.append(p)
                known.add(new)
        # A transverse tree edge attaches the next unknown winding link.
        for x, j in sorted(tree, key=lambda y: sum(y[0])):
            if j <= i:
                continue
            z = x[:i] + (L-1,) + x[i+1:]
            p = (z, i, j)
            new = (forward(z, j), i)
            assert faces[p] - known == {new}
            pivots.append(p)
            known.add(new)
    assert known == all_edges
    assert len(set(pivots)) == len(pivots) == 3*L**4 - 3
    return len(pivots)


def check_strip():
    for a in product(range(-2, 3), repeat=5):
        if sum(a):
            continue
        b = [sum(a[:i+1]) for i in range(5)]
        assert [b[i]-b[i-1] for i in range(5)] == list(a)
        assert sum(x*x for x in b) <= 25*sum(x*x for x in a)
    # Check cyclic transfer interpolation for finite sums of moments.
    L = 8
    eig = [Q(1), Q(3, 4), Q(1, 2), Q(0)]
    corr = [sum(x**j*y**(L-j) for x, y in product(eig, repeat=2))
            for j in range(L+1)]
    for r in range(1, L+1):
        assert corr[0] <= sum(corr[:r])/r + Q(r-1, 2)*(corr[0]-corr[1])


def check_noniteration():
    fast, slow = Q(1, 4), Q(255, 256)
    def transition(x, y, eigen):
        return (1 + x*y*eigen)/2
    conditional_variances = []
    for l, r in product((-1, 1), repeat=2):
        weights = [transition(l, u, fast)*transition(u, r, fast) for u in (-1, 1)]
        conditional_variances.append(4*weights[0]*weights[1]/sum(weights)**2)
    assert min(conditional_variances)/2 == Q(225, 578)
    states = list(product((-1, 1), repeat=2))
    read = {s: sum(s) for s in states}
    evolve = read.copy()
    for n in range(1, 33):
        evolve = {s: sum(transition(s[0], v[0], fast)*transition(s[1], v[1], slow)
                         *evolve[v] for v in states) for s in states}
        actual = sum(read[s]*evolve[s] for s in states)/8
        assert actual == (fast**n + slow**n)/2
        if n > 1:
            assert actual > ((fast+slow)/2)**n
    assert actual > Q(2, 5) and ((fast+slow)/2)**32 < Q(1, 1000000)



def check_concentration():
    # Six equidistant phases, recorded by increasing absolute phase.
    cosine = [Q(1), Q(1,2), Q(-1,2), Q(-1), Q(-1,2), Q(1,2)]
    multiplicity = [1, 2, 2, 1]
    for lam in [Q(0), Q(1,4), Q(1,2), Q(255,256)]:
        u = [2-2*c for c in cosine[:4]]
        poisson = [(1-lam**2)/((1-lam)**2+lam*t) for t in u]
        gain = [k*t for k,t in zip(poisson,u)]
        assert gain == sorted(gain)
        if lam == Q(255,256):
            assert poisson[0] > 100*sum(w*k for w,k in zip(multiplicity[1:],poisson[1:]))
        for a in product(range(-2, 3), repeat=3):
            poly = [sum(a[i]*a[j]*cosine[(i-j)*p%6]
                        for i,j in product(range(3), repeat=2)) for p in range(4)]
            weights = [w*x for w,x in zip(multiplicity,poly)]
            assert sum(weights) == 6*sum(x*x for x in a)
            assert min(poly) >= 0 and max(poly)*6 <= 3*sum(weights)
            after = [g*w for g,w in zip(gain,weights)]
            for i in range(1,4):
                assert sum(after[:i])*sum(weights) <= sum(weights[:i])*sum(after)


if __name__ == '__main__':
    check_mixed_derivative()
    pivots = check_pivots()
    check_strip()
    check_noniteration()
    check_concentration()
    print(f'{pivots} pivots, mixed Hessian, strip, Poisson and positive transfer controls passed')
