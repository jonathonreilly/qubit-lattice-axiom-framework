"""Row 2115. Exact falsifiers for the slab expansion. Run with python3 -I."""

from fractions import Fraction as F
from math import comb, factorial, prod


def coordinate_moment(power):
    """A single coordinate of uniform S^3, by beta integration."""
    if power % 2:
        return F(0)
    return prod((F(n - 1, n + 2) for n in range(2, power + 1, 2)), start=F(1))


def mixed_moment(p, q):
    """Two coordinate powers, using Gaussian angular and radial moments."""
    if p % 2 or q % 2:
        return F(0)
    return F(prod(range(1, p, 2)) * prod(range(1, q, 2)),
             2 ** ((p + q) // 2) * factorial(1 + (p + q) // 2))


def convolve(left, right):
    """Integrate f(x.z) g(z.y) in z, as a polynomial in t=x.y."""
    result = {}
    for p, cp in left.items():
        for q, cq in right.items():
            # Set x=e_0 and y=t e_0 + sqrt(1-t^2) e_1.
            for h in range(q // 2 + 1):
                coeff = cp * cq * comb(q, 2 * h) * mixed_moment(p + q - 2 * h, 2 * h)
                for k in range(h + 1):
                    degree = q - 2 * h + 2 * k
                    result[degree] = result.get(degree, 0) + coeff * (-1) ** k * comb(h, k)
    return {i: c for i, c in result.items() if c}


def integrate_product(polynomials):
    terms = {0: F(1)}
    for polynomial in polynomials:
        result = {}
        for i, a in terms.items():
            for j, b in polynomial.items():
                result[i + j] = result.get(i + j, 0) + a * b
        terms = result
    return sum(a * coordinate_moment(i) for i, a in terms.items())


def square_integral(polynomial):
    two = convolve(polynomial, polynomial)
    return integrate_product([two, two])


def u_polynomial(j):
    older, current = {}, {0: 1}
    for _ in range(j):
        next_poly = {i + 1: 2 * c for i, c in current.items()}
        for i, c in older.items():
            next_poly[i] = next_poly.get(i, 0) - c
        older, current = current, next_poly
    return current


def bond_cap(j, minimum_degree):
    return (j + 1) * sum(abs(c) for s, c in u_polynomial(j).items() if s >= minimum_degree)


def bessel_interval(n, beta, last=5):
    """Enclose I_n(beta) at positive rational beta by positive series terms."""
    h = beta / 2
    term = h ** n / factorial(n)
    subtotal = term
    for k in range(1, last + 1):
        term *= h * h / (k * (n + k))
        subtotal += term
    first = term * h * h / ((last + 1) * (n + last + 1))
    rho = h * h / ((last + 2) * (n + last + 2))
    assert 0 < rho < 1
    return subtotal, subtotal + first / (1 - rho)


def character_ratio(j, beta):
    nl, nu = bessel_interval(j + 1, beta)
    dl, du = bessel_interval(1, beta)
    return nl / du, nu / dl


def outward(interval, scale):
    left, right = (end * scale for end in interval)
    return (left.numerator // left.denominator,
            -(-right.numerator // right.denominator))


def square_support():
    """Spin support of the rooted recurrence, truncated above X^4 or Y^3."""
    one = {(0, 0)}
    def times(left, right):
        return {(i + k, j + l) for i, j in left for k, l in right
                if i + k <= 4 and j + l <= 3}

    def series(base):
        # exp, and a geometric resolvent, have the same exponent support.
        current = one
        while True:
            following = current | times(base, current)
            if following == current:
                return current
            current = following

    odd_square, even = {(4, 0)}, {(0, 1)}
    # Pure even cycles, B1, and odd tours of length >=6 vanish in this box.
    # A bridge has at least one even bond. For j=1,2 the odd dressing is one.
    bridge = times(even, series(even))
    child = set()
    while True:
        attachment = times(one | bridge, child)
        dressed = times(odd_square, series(attachment))
        four_with_child = times(dressed, attachment)
        multiple_tours = times(times(dressed, dressed), series(dressed))
        following = odd_square | four_with_child | multiple_tours
        if following == child:
            return following
        child = following


def periodic_arc(side, length):
    """Non-backtracking walk count to a neighbour, including every winding."""
    states = {((0, 0, 0), -1): 1}
    for _ in range(length):
        following = {}
        for (position, previous), multiplicity in states.items():
            for direction in range(6):
                if previous >= 0 and direction == (previous ^ 1):
                    continue
                axis, parity = divmod(direction, 2)
                endpoint = list(position)
                endpoint[axis] = (endpoint[axis] + 1 - 2 * parity) % side
                key = (tuple(endpoint), direction)
                following[key] = following.get(key, 0) + multiplicity
        states = following
    return sum(count for (p, _), count in states.items() if p == (1, 0, 0))


def padded_odd_enclosure(beta):
    # Carbon rounds numerator and denominator to 44 significant binary bits.
    # Each loses less than 2^-43 relatively. The factors below bound the
    # quotient's error, including when an operand is returned unchanged.
    up, down = F(1001, 1000), F(999, 1000)
    pad = F(1, 10**9)
    upper = up * (up * character_ratio(7, beta)[1] + pad)
    lower = down * beta * (1 - beta**2 / 12) / 4
    return 4 * pad / beta, upper / lower


def lattice_counts():
    """Enumerate elementary cycles in the periodic 10^3 slab, including the root."""
    side = 10
    directions = [(axis, shift) for axis in range(3) for shift in (-1, 1)]
    origin = (0, 0, 0)

    def step(point, axis, shift):
        new = list(point)
        new[axis] = (new[axis] + shift) % side
        return tuple(new)

    def edge(a, b):
        return tuple(sorted((a, b)))

    def cycle_edges(points):
        return frozenset(edge(a, b) for a, b in zip(points, points[1:] + points[:1]))

    def root_cycles(length):
        found = set()

        def extend(path):
            if len(path) == length:
                if any(step(path[-1], *d) == origin for d in directions):
                    found.add(cycle_edges(path))
                return
            for d in directions:
                new = step(path[-1], *d)
                if new not in path:
                    extend(path + [new])

        extend([origin])
        return found

    def vertices(edges):
        return {point for e in edges for point in e}

    def translate(edges, point):
        def move(x):
            return tuple((a + b) % side for a, b in zip(x, point))
        return frozenset(edge(move(a), move(b)) for a, b in edges)

    squares, hexagons = (root_cycles(n) for n in (4, 6))
    reps = []
    for family in (squares, hexagons):
        # Translate to remove the choice of root. Keep distinct rotations.
        reps.append({min(tuple(sorted(translate(shape, tuple(-i for i in v))))
                         for v in vertices(shape)) for shape in family})
    # An incompatible cycle has a vertex on the reference cycle. Translate a
    # rooted cycle to each such vertex and deduplicate by its undirected edges.
    unions = {}

    def meeting(v, length):
        key = v, length
        if key not in unions:
            local = squares if length == 4 else hexagons
            unions[key] = {translate(cycle, v) for cycle in local}
        return unions[key]

    maxima = tuple(tuple(max(len(set.union(*(meeting(v, length) for v in vertices(shape))))
                             for shape in shapes) for length in (4, 6)) for shapes in reps)
    by_edge = {}
    ears = set()
    for base in squares:
        for a, b in base:
            common = edge(a, b)
            if common not in by_edge:
                by_edge[common] = [other for other in meeting(a, 4) if common in other]
            for other in by_edge[common]:
                if other != base:
                    even_path = other - {common}
                    assert not (even_path & base)
                    ears.add((base, even_path))
    return (len(squares), len(hexagons)), maxima, len(ears)


def main():
    t = {1: F(1)}
    chi1, chi2, chi4 = (u_polynomial(j) for j in (1, 2, 4))
    for j, chi in ((1, chi1), (2, chi2), (4, chi4)):
        assert sum(chi.values()) == j + 1
        assert integrate_product([chi, chi]) == 1
    assert integrate_product([t, chi1]) / 2 == F(1, 4)
    assert integrate_product([t, t, chi2]) / 6 == F(1, 24)
    for d, known in ((1, F(1, 4)), (2, F(1, 8)), (5, F(21, 512))):
        assert mixed_moment(2 * d, 0) == coordinate_moment(2 * d) == known
    assert mixed_moment(2, 2) == F(1, 24)
    # First falsifier: direct polynomial integration on both four-edge lobes.
    monomial = square_integral(t) * square_integral({4: F(1)})
    assert monomial == (F(1, 8**4) + F(9, 16**4) + F(25, 80**4)) / 64
    assert square_integral(chi1) * square_integral(chi4) == F(1, 100)
    print("moments (2,4,10) =", F(1, 4), F(1, 8), F(21, 512))
    print("two-square bare monomial =", monomial, "; bare characters =", F(1, 100))

    beta = F(1, 2)
    r1 = character_ratio(1, beta)
    sq_interval = outward([4 * x**4 for x in r1], 10**15)
    assert square_integral(chi1) * 2**4 == 4
    print("sq1 norm at beta=1/2, numerator bounds over 10^15 =", sq_interval)

    # One odd square and a three-edge even ear: the three paths between
    # the two common vertices have lengths 1, 3 and 3 and labels 1, 1, 2.
    def three(f):
        return convolve(convolve(f, f), f)
    bare_theta = integrate_product([chi1, three(chi1), three(chi2)])
    weighted_theta = (2**4 * 3**3) * bare_theta
    assert bare_theta == F(1, 36) and weighted_theta == 12
    # First contract the two three-edge chains with their signs. Then the
    # reduced graph has a single copy of each of the three characters.
    abs_chi2 = {s: abs(c) for s, c in chi2.items()}
    theta_wick = 2 * 2 * 3 * integrate_product([chi1, chi1, abs_chi2])
    assert theta_wick == 36

    beta = F(123, 250)
    r1, r2 = (character_ratio(j, beta) for j in (1, 2))
    theta = [weighted_theta * r1[k]**4 * r2[k]**3 for k in (0, 1)]
    assert theta[0] > 0
    print("theta activity at beta=123/250, numerator bounds over 10^18 =", outward(theta, 10**18))
    print("theta, corrected absolute monomial price divided by r1^4 r2^3 =", theta_wick)
    print("uniform bond caps for j=1,...,8 =", tuple(bond_cap(j, 0) for j in range(1, 9)))
    print("even s>=2 caps =", tuple(bond_cap(j, 2) for j in (2, 4, 6, 8)))
    print("odd s>=3 caps =", tuple(bond_cap(j, 3) for j in (3, 5, 7)))
    roots, incompat, rooted_ears = lattice_counts()
    print("simple cycles per vertex =", roots, "; incompatibility maxima =", incompat)
    print("root on odd square, geometric placements =", rooted_ears)
    assert roots == (12, 132) and incompat == ((33, 340), (48, 478)) and rooted_ears == 144
    print("square with this ear, rooted sum over 10^15 =", outward([rooted_ears * x for x in theta], 10**15))
    support = square_support()
    assert support == {(4, 0)} and (4, 3) not in support
    print("N=8, spatial 10^3: required rooted slots =", rooted_ears,
          "; counted X^4 Y^3 =", (4, 3) in support)
    print("equation (5.2): fails activity coverage before the quotient")

    arc = periodic_arc(10, 19)
    quoted = 91_111_148_888
    assert arc - quoted == 1 + 4 * comb(19, 9)
    print("length-19 arc on 10^3 =", arc, "; printed arc table =", quoted)
    # In each slab four squares contain the chosen link. Self-pairs have
    # weight 1/2. Subtract pairs counted at both roots.
    pinned = 4
    pair_price = F(pinned * (incompat[0][0] - 1) - comb(pinned, 2)) + F(pinned, 2)
    dup_price = F(17, 32) * (2 * pinned)**2
    print("two slabs, square-square cluster coefficients =", 2 * pair_price, "; Dup coefficient =", dup_price)
    assert 2 * pair_price == 248 and dup_price == 34
    assert padded_odd_enclosure(F(1, 10**8))[0] >= F(2, 5)
    assert padded_odd_enclosure(F(1, 2))[1] < F(1, 10**6)
    small_beta = F(1, 10**13)
    trail_lower = small_beta * (3 * small_beta**2 / 25)**2 * (64 * F(1, 10**9) / small_beta)**12
    assert trail_lower > 1
    print("fixed spin-7 padding: ratio >= 2/5 at 10^-8 and < 10^-6 at 1/2")
    print("at beta=10^-13 the fixed-pad lower bound on 5*u_tail exceeds 1")

    a, s = 1_200_000, F(5001, 5000)
    required_margin = F(5000, 3) * 21504 * beta * s**2 * a**4 / 2**120
    print("seed condition on 1-q at 123/250, numerator bounds over 10^12 =",
          outward([required_margin, required_margin], 10**12))
    assert F(3, 4997) < F(1, 1650)


if __name__ == "__main__":
    main()
