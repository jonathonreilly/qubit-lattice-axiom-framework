def test_cubic_covariance():
    """Exact fourth-order Gaussian cubature for the mixed-color estimate."""
    from fractions import Fraction as Q
    from itertools import product as selections
    from math import prod

    # Difference matrix on three sites with fixed left endpoint. Its inverse
    # sums along prefixes, so the covariance has entries min(i+1,j+1).
    # The one-dimensional law agrees with N(0,1) through degree four.
    one = ((0, Q(1, 2)), (-1, Q(1, 6)), (1, Q(1, 6)),
           (-2, Q(1, 12)), (2, Q(1, 12)))
    assert [sum(p*a**k for a, p in one) for k in range(5)] == [1, 0, 1, 0, 3]
    rows = []
    for triples in selections(one, repeat=3):
        dw, mass = zip(*triples)
        rows.append((dw, tuple(sum(dw[:i+1]) for i in range(3)), prod(mass)))

    def energy(x):
        # Compute the dual norm by the adjoint of the prefix-sum map.
        return sum(sum(x[i:])**2 for i in range(3))

    def term(dw, w):
        return (dw[0]*w[1], dw[1]*w[2], dw[2]*w[0])

    mixed = sum(p*q*energy(term(dw, w))
                for dw, _, p in rows for _, w, q in rows)
    same = sum(p*energy(term(dw, w)) for dw, w, p in rows)
    diagonal = sum((i+1)*(j+1) for i, j in enumerate((1, 2, 0)))
    assert mixed == diagonal and same != diagonal
    assert mixed != sum((j+1) for j in (1, 2, 0))  # losing the dual weight


def test_transverse_trace():
    """Solve a three-dimensional point source and check its variational norm."""
    from fractions import Fraction as Q
    from itertools import product as sites

    for side in (3, 4, 5):
        vertices = list(sites(range(1, side), repeat=3))
        pole = (side//2,)*3

        def adjacent(x, y):
            return sum(abs(a-b) for a, b in zip(x, y)) == 1

        a = [[Q(6 if x == y else -int(adjacent(x, y))) for y in vertices]
             + [Q(int(x == pole))] for x in vertices]
        for i, row in enumerate(a):
            den = row[i]
            assert den > 0
            a[i] = [v/den for v in row]
            for j, other in enumerate(a):
                if i != j and other[i]:
                    a[j] = [v-other[i]*w for v, w in zip(other, a[i])]
        g = {x: row[-1] for x, row in zip(vertices, a)}

        def energy(v, drop_boundary=False):
            value = Q(0)
            for x in sites(range(side+1), repeat=3):
                for i in range(3):
                    if x[i] == side:
                        continue
                    y = x[:i]+(x[i]+1,)+x[i+1:]
                    if drop_boundary and (x not in v or y not in v):
                        continue
                    value += (v.get(x, 0)-v.get(y, 0))**2
            return value

        assert 0 < g[pole] < 1
        assert energy(g) == g[pole]
        # Stack slices along one oriented run, testing the line evaluation.
        amplitudes = [2, -3, 5, 1]
        profiles = [{x: z*t for x, t in g.items()} for z in amplitudes]
        assert sum(v[pole]**2 for v in profiles) == (
            g[pole]*sum(energy(v) for v in profiles))
        assert energy(g, True) < g[pole]
        constant = dict.fromkeys(vertices, 1)
        assert energy(constant, True) == 0 and energy(constant) > 0


def test_tree_strips():
    """Check the same spatial paths on a slice and on a cap."""
    from itertools import product as sites

    def run(axis, distance):
        return ([axis] if distance >= 0 else [-axis])*abs(distance)

    def reduce_walk(word):
        stack = []
        for step in word:
            if stack and stack[-1] == -step:
                stack.pop()
            else:
                stack.append(step)
        return stack

    for side in (4, 8, 14):
        x0, y0, z0 = side//2, side//2, side//2
        root = (0, y0, z0)

        def move(v, step):
            return tuple(x+(1 if step > 0 else -1)*int(i == abs(step))
                         for i, x in enumerate(v, start=1))

        def interior(v):
            return all(0 < x < side for x in v)

        def path(v):
            x, y, z = v
            if interior(v):
                return (run(1, x0)+run(2, y-y0)+run(3, z-z0)
                        +run(1, x-x0))
            if x == side and 0 < y < side and 0 < z < side:
                return run(2, -y0)+run(3, z-z0)+run(1, x)+run(2, y)
            return run(2, y-y0)+run(3, z-z0)+run(1, x)

        vertices = list(sites(range(side+1), repeat=3))
        paths = {v: reduce_walk(path(v)) for v in vertices}
        inner = boundary = 0
        for v in vertices:
            w = root
            for i, step in enumerate(paths[v]):
                w = move(w, step)
                assert paths[w] == paths[v][:i+1]
            assert w == v
            # A time edge slides over the entire spatial path to the root.
            assert len(paths[v]) <= 4*side
            for axis in (1, 2, 3):
                if v[axis-1] == side:
                    continue
                z = move(v, axis)
                if not (interior(v) and interior(z)):
                    boundary += 1
                    continue
                inner += 1
                # Move the appended step back over the later axes of y,z,x.
                suffix = (0 if axis == 1 else
                          abs(v[0]-x0) + (abs(v[2]-z0) if axis == 2 else 0))
                word = path(v)+[axis]
                for k in range(suffix):
                    j = len(word)-1-k
                    assert abs(word[j-1]) != axis
                    word[j], word[j-1] = word[j-1], word[j]
                assert reduce_walk(word) == paths[z] and suffix <= 2*side
        assert inner == 3*(side-2)*(side-1)**2
        assert boundary <= 20*side**2
        # The far face at x=side has a new y-run off one boundary line.
        # Interior commuting alone cannot be applied across this last bond.
        a = (side-1, y0, z0)
        assert reduce_walk(path(a)+[1]) != paths[(side, y0, z0)]


def test_layer_weights():
    """The layer's total square bound alone permits boundary concentration."""
    for root in (3, 5, 7):
        side = root**2
        # Abstract saturations of the two per-edge strip upper bounds.
        sizes = (side**3, side**2)
        strips = (side, side**2)

        def cost(means):
            return sum(n*t*a for n, t, a in zip(sizes, strips, means))

        nominal = (1, 1)
        concentrated = (0, root)
        assert sum(n*a*a for n, a in zip(sizes, concentrated)) <= sum(sizes)
        assert cost(nominal) == 2*side**4
        assert cost(concentrated) > cost(nominal)
        assert sizes[1]*root**2 > side**2


if __name__ == "__main__":
    test_cubic_covariance()
    test_transverse_trace()
    test_tree_strips()
    test_layer_weights()
    print("mixed-color covariance, transverse trace, tree strips and layers passed")
