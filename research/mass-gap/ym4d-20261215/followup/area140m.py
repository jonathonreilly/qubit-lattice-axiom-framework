"""AS140 finite diagnostics, exact and without Wilson samples."""
from collections import defaultdict, deque
from fractions import Fraction as Q
from itertools import product, combinations


def shifted(x, i, d=1):
    return x[:i]+(x[i]+d,)+x[i+1:]


def edge(a, b):
    return tuple(sorted((a, b)))


def square(x, i, j):
    y, z = shifted(x, i), shifted(x, j)
    t = shifted(y, j)
    return frozenset((edge(x, y), edge(z, t), edge(x, z), edge(y, t)))


def geometry(lengths):
    dirs = range(4)

    def inside(x):
        return all(0 <= a <= l for a, l in zip(x, lengths))

    def boundary(x):
        return inside(x) and any(a in (0, l) for a, l in zip(x, lengths))

    vertices = set()
    shell = set()
    tree = set()
    normals = set()
    for x in product(*(range(l+1) for l in lengths)):
        if not boundary(x):
            continue
        vertices.add(x)
        for i in dirs:
            if x[i] == 0:
                normals.add(edge(x, shifted(x, i, -1)))
            if x[i] == lengths[i]:
                normals.add(edge(x, shifted(x, i)))
            y = shifted(x, i)
            if not boundary(y):
                continue
            # For width 1 a normal chord can have both endpoints on the
            # boundary while missing every common facet.
            if not any(j != i and x[j] in (0, lengths[j]) for j in dirs):
                continue
            shell.add(edge(x, y))
            if i == 3:
                tree.add(edge(x, y))
            elif x[3] == 0 and all(x[j] == 0 for j in range(i)):
                tree.add(edge(x, y))
            elif (x[3] == lengths[3] and i == 0 and
                  all(0 < x[j] < lengths[j] for j in (1, 2)) and
                  y[0] < lengths[0]):
                tree.add(edge(x, y))
    # Test connectivity and acyclicity on the raw tree including spokes.
    graph = defaultdict(set)
    for x, y in tree | normals:
        graph[x].add(y)
        graph[y].add(x)
    seen, queue = set(), [next(iter(vertices))]
    while queue:
        x = queue.pop()
        if x not in seen:
            seen.add(x)
            queue.extend(graph[x]-seen)
    assert vertices <= seen and len(seen) == len(tree | normals)+1
    assert len(seen) == len(vertices)+len(normals)
    # Independently scan *every* square around the boundary rather than
    # generate only those predicted by the tree construction.
    faces = set()
    crossings = set()
    for i, j in combinations(dirs, 2):
        for x in product(*(range(-int(k in (i,j)), L+1)
                           for k, L in enumerate(lengths))):
            f = square(x, i, j)
            if f <= shell and any(k not in (i,j) and x[k] in (0, lengths[k])
                                  for k in dirs):
                faces.add(f)
            inner = [e for e in f if all(map(inside, e))]
            if 0 < len(inner) < 4:
                assert len(inner) == 1 and inner[0] in shell
                assert len(f & normals) == 2
                crossings.add(f)
    # Close all permitted squares in arbitrary order.
    waiting = defaultdict(list)
    for f in faces:
        for e in f:
            waiting[e].append(f)
    known, closing = set(tree), set()
    q = deque(faces)
    while q:
        f = q.popleft()
        if len(f-known) == 1:
            e = next(iter(f-known))
            known.add(e)
            assert f not in closing
            closing.add(f)
            q.extend(waiting[e])
    assert known == shell and len(closing) == len(known)-len(tree)
    assert all(len(f-(known | normals)) == 1 for f in crossings)


def poisson():
    # Track the mixed terms in the log face weight after adding the
    # negative Poisson rate. Wrong sign leaves a nonzero rectangular defect.
    u = [Q(1, 5), Q(2, 3)]
    v = [Q(1, 4), Q(5, 7)]
    for sign in [-1, 1]:
        logw = [[(3+x)*(-2+y)+sign*x*y for y in v] for x in u]
        defect = logw[0][0]+logw[1][1]-logw[0][1]-logw[1][0]
        assert (defect == 0) == (sign == -1)
    for n in (0, 1, 3, 7):
        f = [[(x*y)**n for y in v] for x in u]
        assert f[0][0]*f[1][1] == f[0][1]*f[1][0]


def stopping():
    # Two complete, separately observed internal bits are separators.
    # Visible success means bit zero, with the position also reported.
    w = [[Q(4, 5), Q(1, 5)], [Q(1, 3), Q(2, 3)]]
    tables = [[[Q(0)]*2 for _ in range(2)] for _ in range(3)]
    for x, y, z, t in product(range(2), repeat=4):
        i = 0 if not y else 1 if not z else 2
        tables[i][x][t] += w[x][y]*w[y][z]*w[z][t]/2

    def det(a):
        return a[0][0]*a[1][1]-a[0][1]*a[1][0]

    assert all(det(a) == 0 for a in tables[:2])
    collapsed = [[tables[0][x][t]+tables[1][x][t] for t in range(2)]
                 for x in range(2)]
    assert det(collapsed) != 0
    # A diagonal rare letter kills any inference from its small mass alone.
    p = Q(1, 2**40)
    assert sum(x*x/x**2 for x in (p, 1-p)) == 2
    assert p**2/p**4 == p**-2
    assert p**2 * (p**-2) == 1


if __name__ == "__main__":
    rectangles = list(product((1, 2, 3), repeat=4))+[(4, 5, 6, 4), (5, 3, 7, 9)]
    for shape in rectangles:
        geometry(shape)
    print("boundary tree, leaves, mixed squares and closings:", len(rectangles))
    poisson()
    stopping()
    print("shifted counts, stopping, collapsed and rare controls passed")
