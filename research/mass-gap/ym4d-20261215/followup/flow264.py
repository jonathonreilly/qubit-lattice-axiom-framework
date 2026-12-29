"""PF264. Local rank, folded incidence and an exact two-sheet spin control.

No Wilson samples. The prime-field calculation certifies a nonzero real minor.
"""
from fractions import Fraction
from itertools import product


PRIME = 1009
SIZES = (2, 2, 2, 3)


def step(x, i, sign=1):
    return tuple(v + sign * (j == i) for j, v in enumerate(x))


def edges(p):
    x, i, j = p
    return ((x, i, 1), (step(x, i), j, 1),
            (step(x, j), i, -1), (x, j, -1))


def geometry(sizes):
    points = product(*(range(n) for n in sizes))
    free = {(x, i): 12*h + 3*i
            for h, x in enumerate(points) for i in range(4)}
    faces = {(y, min(i, j), max(i, j))
             for x, i in free for j in range(4) if i != j
             for y in (x, step(x, j, -1))}
    return free, sorted(faces)


def coefficient(x, i, k):
    n = 0
    for a in x:
        n = 5*n + a + 1
    return pow(12*n + 3*i + k + 1, PRIME - 2, PRIME)


def derivative(face, free, colors):
    boundary = edges(face)
    curl = [sum(sign*coefficient(x, i, k) for x, i, sign in boundary)
            % PRIME for k in range(colors)]
    return {free[x, i] + k: sign*v % PRIME
            for x, i, sign in boundary if (x, i) in free
            for k, v in enumerate(curl) if v}


def eliminate(sizes, colors=3):
    """Keep independent rows in their original order and pivot left to right."""
    free, faces = geometry(sizes)
    basis = {}
    determinant = 1
    for p in faces:
        row = derivative(p, free, colors)
        while row:
            j = min(row)
            c = row[j]
            if j not in basis:
                # Sign of sorting this pivot into column order.
                if sum(l > j for l in basis) % 2:
                    determinant = -determinant
                determinant = determinant*c % PRIME
                inv = pow(c, -1, PRIME)
                basis[j] = {l: a*inv % PRIME for l, a in row.items()}
                break
            for l, a in basis[j].items():
                b = (row.get(l, 0) - c*a) % PRIME
                if b:
                    row[l] = b
                else:
                    row.pop(l, None)
    omitted = tuple(i for i in range(3*len(free)) if i not in basis)
    return len(faces), 3*len(free), len(basis), determinant, omitted


def folded_incidence():
    """Test the minimum periods, including all spatial wraps at once."""
    s = m = 8
    free, faces = geometry(SIZES)
    offset = (m-2, s-1, s-1, s-1)

    def source(x, sheet):
        return (sheet, (offset[0]+x[0]) % m,
                *((a+b) % s for a, b in zip(offset[1:], x[1:])))

    def advance(x, i, swap):
        # x = (sheet, t, v_1, v_2, v_3). The sheet bit belongs to the tail.
        y = list(x)
        y[i+1] = (y[i+1]+1) % (m if i == 0 else s)
        if i == 0 and y[1] == 0 and swap:
            y[0] ^= 1
        return tuple(y)

    moving = {(source(x, 0), i) for x, i in free}
    assert all(x[1] in (m-2, m-1) for x, i in moving)
    expected = {(source(x, 0), i, j) for x, i, j in faces}
    for swap in (False, True):
        actual = set()
        for x in product(range(2), range(m), range(s), range(s), range(s)):
            for i in range(4):
                for j in range(i+1, 4):
                    boundary = ((x, i), (advance(x, i, swap), j),
                                (advance(x, j, swap), i), (x, j))
                    if any(e in moving for e in boundary):
                        actual.add((x, i, j))
        assert actual == expected
    assert all((source((1, 0, 0, 0), 0), 0, j) in expected
               for j in (1, 2, 3))


def bit_control(r, m):
    """Sew at the first equality and compare unnormalized path weights."""
    def weight(x, y, swap):
        z = Fraction(1)
        for a, b in ((x, y), (y, x)):
            last = b[0] if swap else a[0]
            for u, v in zip(a, (*a[1:], last)):
                z *= (1+r*u*v)/2
        return z

    separate = joined = disjoint = 0
    for data in product((-1, 1), repeat=2*m):
        x, y = data[:m], data[m:]
        w = weight(x, y, False)
        separate += w
        joined += weight(x, y, True)
        t = next((i for i in range(m) if x[i] == y[i]), None)
        if t is None:
            disjoint += w
        else:
            u = x[:t+1]+y[t+1:]
            v = y[:t+1]+x[t+1:]
            assert weight(u, v, True) == w
            assert all(sorted(a) == sorted(b)
                       for a, b in zip(zip(x, y), zip(u, v)))
    assert separate == (1+r**m)**2 and joined == 1+r**(2*m)
    assert disjoint == ((1+r*r)/2)**m + r**m


if __name__ == "__main__":
    rows, cols, rank, det, missing = eliminate(SIZES)
    print("rows columns rank determinant mod", PRIME, (rows, cols, rank, det))
    print("omitted columns", missing)
    assert (rows, cols, rank, det) == (276, 288, 276, 104)
    assert missing == (269, 271, 272, 273, 274, 275,
                       281, 283, 284, 285, 286, 287)
    small = eliminate((2, 2, 2, 2))
    planar = eliminate(SIZES, 2)
    assert small[:3] == (192, 192, 189)
    assert planar[2] <= 192 < planar[0]
    print("smaller box, planar ranks", small[2], planar[2])
    folded_incidence()
    for ratio in (Fraction(0), Fraction(1, 3), Fraction(1)):
        bit_control(ratio, 4)
    print("folded incidence and sign controls passed")
