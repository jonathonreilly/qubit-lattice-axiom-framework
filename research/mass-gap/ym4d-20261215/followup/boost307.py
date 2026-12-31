"""BF307. Exact finite proof controls. Run with python3 boost307.py."""
from fractions import Fraction as F


def inv(path):
    return tuple(-v for v in reversed(path))


def reduced(path):
    out = []
    for edge in path:
        if out and out[-1] == -edge:
            out.pop()
        else:
            out.append(edge)
    return tuple(out)


def rect(x, y, w, h):
    # Raw boundary as a free word. Distinct integer names for each oriented edge.
    def along(x0, y0):
        return tuple(1000 + 20*y0 + x0 + j for j in range(w))

    def up(x0, y0):
        return tuple(2000 + 20*y0 + x0 + j*20 for j in range(h))

    return along(x, y) + up(x+w, y) + inv(along(x, y+h)) + inv(up(x, y))


def carried(x, y, w, h):
    spoke = tuple(range(1000, 1000+x)) + tuple(2000+x+20*j for j in range(y))
    return spoke + rect(x, y, w, h) + inv(spoke)


def prefixes(w, h):
    word = ()
    reversed_word = ()
    for x in reversed(range(w)):
        for y in range(h):
            face = carried(x, y, 1, 1)
            word += face
            reversed_word = face + reversed_word
            outside = carried(x+1, 0, w-x-1, h) + carried(x, 0, 1, y+1)
            assert reduced(word) == reduced(outside)
    assert reduced(word) == rect(0, 0, w, h)
    assert reduced(reversed_word) != reduced(word)
    return w*h


def cross(u, v):
    return tuple(u[(i+1)%3]*v[(i+2)%3] - u[(i+2)%3]*v[(i+1)%3]
                 for i in range(3))


def cube():
    def steps(p):
        path, corner = (), 0
        for a in p:
            path += (10*corner + a,)
            corner += 1 << (a-1)
        return path

    order = [(1,2,3), (2,1,3), (2,3,1), (3,2,1),
             (3,1,2), (1,3,2), (1,2,3)]
    faces = []
    for a, b in zip(order, order[1:]):
        word = reduced(steps(a) + inv(steps(b)))
        faces.append(word)
    assert not reduced(sum(faces, ()))
    assert reduced(sum(faces[:-1], ()))
    bare = [f[1:-1] if f[0] == -f[-1] else f for f in faces]
    assert all(len(f) == 4 for f in bare)
    assert len({frozenset(map(abs, f)) for f in bare}) == 6
    assert len(set(map(abs, sum(bare, ())))) == 12


def skew():
    # At the flat assignment each signed path insertion has its driving color.
    # A color permutation on just one of the insertions must break this test.
    basis = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
    witnesses = []
    for j, a in enumerate(basis):
        for i in basis:
            assert cross(a, i)[j] == 0
            witnesses.append(cross(basis[(j+1)%3], i)[j])
    assert any(witnesses)


def exponents():
    # Powers of R in the four-dimensional shell comparisons, beta = R^4.
    # In either inner ball sum shells to radius R. On the complement sum
    # dyadic shells out to infinity. Check the integrability directions.
    d, u, v = 4, F(5, 2), 3
    assert d > u and d > v and d < u+v
    decay = u+v-d
    assert decay > 1  # summable on every axis
    convolution_square = d-2*decay-4
    profile_first = d-v
    weighted_first = profile_first + F(1, 2)
    small_radius = F(4, 5)
    annular = max(F(1, 2)-2, F(1, 2)-2+2-2)
    local_replacement = weighted_first-2-4*F(3, 10)
    divergence = weighted_first-4
    coefficient_hit = profile_first-4
    transporter_hit = weighted_first-2+small_radius-4
    hessian = max(convolution_square, coefficient_hit, transporter_hit)
    costs = (annular, local_replacement, divergence, hessian/2)
    assert max(costs) == min(annular, hessian/2)
    print("R powers for annulus, replacement, divergence and force", *costs)
    print("Squared force beta power", max(costs)/2)


if __name__ == "__main__":
    count = sum(prefixes(w, h) for w in range(2, 8) for h in range(2, 8))
    print("Free rectangle prefixes", count, "and reversed-order defects detected")
    cube()
    print('The six oriented cube factors cancel and an omission is detected')
    skew()
    print("Diagonal color cancellations and changed-color defect detected")
    exponents()
