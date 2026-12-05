"""Exact finite checks for row 2130. Run with python3 -I -B. No samples."""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'ym4d-exercise-fable'))
from graph import colour, neighbours  # Neon's colour formula as used by row 2128


def move(site, axis, distance=1):
    coordinates = list(site)
    coordinates[axis] += distance
    return tuple(coordinates)


def link(first, last):
    axis, = (i for i in range(4) if first[i] != last[i])
    assert abs(first[axis] - last[axis]) == 1
    return min(first, last), axis


def phase(first, last):
    base, axis = link(first, last)
    angle = sum(base[j] for j in range(axis) if (axis ^ j) in (1, 2))
    return angle if first == base else -angle


def endpoints(base, axis, pair):
    other = move(base, axis)
    even, odd = (base, other) if sum(base) % 2 == 0 else (other, base)
    colour_id = colour(base, axis)
    assert colour_id in pair
    sigma = (axis in (1, 2)) ^ (colour_id == pair[1])
    return (odd, even) if sigma else (even, odd)


def transported_phase(base, axis, transverse, shift, pair):
    corner = move(base, transverse, shift)
    i, j = sorted((axis, transverse))
    square = (corner, move(corner, i), move(move(corner, i), j), move(corner, j))
    x, y = endpoints(base, axis, pair)
    start = square.index(x)
    step = 1 if square[(start + 1) % 4] == y else -1
    walk = [square[(start + m * step) % 4] for m in range(5)]
    assert walk[1] == y
    edges = list(zip(walk, walk[1:]))
    other, = (k for k in range(1, 4) if colour(*link(*edges[k])) in pair)
    xw, yw = endpoints(*link(*edges[other]), pair)
    assert edges[other] == (yw, xw)
    y_word = sum(phase(*edge) for edge in edges[1:other])
    x_word = sum(phase(*edge) for edge in edges[other + 1:])
    return (phase(xw, yw) - phase(x, y) - x_word - y_word) % 12


def check_parity_quotient():
    seen = set()
    for start, axes in (((0, 0, 0, 0), '02310231'), ((0, 0, 0, 1), '01320132')):
        site = start
        for axis_char in axes:
            axis = int(axis_char)
            assert colour(site, axis) in (0, 1) and site not in seen
            seen.add(site)
            site = tuple(x ^ int(i == axis) for i, x in enumerate(site))
        assert site == start and set(axes) == set('0123')
    assert len(seen) == 16
    print('Complementary graph: two parity cycles of length eight, both meeting all axes.')


def check_flux():
    centres = stars = 0
    for centre in product(range(2), repeat=4):
        for pair in ((0, 1), (2, 3)):
            axes = [i for i in range(4) if colour(centre, i) in pair]
            i, j = axes
            corner = move(move(centre, i, -1), j, -1)
            flux = 0
            for axis, sign in ((i, 1), (j, 1), (i, -1), (j, -1)):
                for _ in range(2):
                    other = move(corner, axis, sign)
                    assert colour(*link(corner, other)) not in pair
                    flux += phase(corner, other)
                    corner = other
            assert flux % 12 == 4
            centre_is_x = {
                endpoints(move(centre, axis, shift), axis, pair)[0] == centre
                for axis in axes for shift in (0, -1)
            }
            assert len(centre_is_x) == 1
            centres += 1
            for axis in axes:
                phases = [transported_phase(centre, axis, j, shift, pair)
                          for j in range(4) if j != axis for shift in (0, -1)]
                assert sorted(phases) == [0, 0, 1, 1, 11, 11]
                stars += 1
    print(f'Periodic flux 2pi/3: {centres} centre classes, {stars} oriented link stars.')


def check_box():
    root = (0, 0, 0, 0, 0)
    incoming = next(v for v, _ in neighbours(root) if v[4] != root[4])
    lost = 0
    for axis, sign in product(range(4), (-1, 1)):
        def extremum(v):
            return v[axis] + int(v[4] == axis) if sign > 0 else -v[axis]

        paths = [(incoming, root)]
        for _ in range(11):
            paths = [(v, w) for prev, v in paths for w, _ in neighbours(v)
                     if w != prev and extremum(w) == extremum(v) + 1]
        boundary = 11 if sign > 0 else 10
        lost += sum(extremum(w) > boundary for _, w in paths)
    assert lost == 1
    print('Box of 22 sites: one escaping path at step eleven for the chosen adjacent arc.')


def ratio_bounds(b):
    square = b * b
    lower = b / (4 + square / (6 + square / (8 + square / 10)))
    upper = b / (4 + square / (6 + square / 8))
    return lower, upper


def ball_bounds(d):
    area = 2*d**3/3 - 2*d**5/15 + 4*d**7/315
    return (area - 2*d**9/2835) / Q(22, 7), area / Q(25, 8)


def check_row(b, d, p, a, factor, sites, passes):
    b, d, p, a, factor = map(Q, (b, d, p, a, factor))
    r_low, r_high = ratio_bounds(b)
    p_low, p_high = ball_bounds(d)
    x = d / 4
    adjacency_low = 6 - 2*x*x
    pencil = 1/a + 5*a
    if passes:
        assert r_high < a and p_high < p
        assert p*p*factor < Q(1, 50**sites)
        assert pencil - adjacency_low - x**4/6 > Q(1, 6000)
    else:
        assert a < r_low and p < p_low
        assert p*p*factor > Q(1, 50**sites)
        assert adjacency_low - pencil > Q(1, 20000)
        assert factor == 1 or factor < 1 + 11*b*b/48
    print(f'b={b}, d={d}, price power {sites}: {"pass" if passes else "fail"}.')


def check_constants():
    moment = Q(1)
    for m in range(1, 6):
        moment *= Q(2*m-1, 2*m+2)
        if m == 1:
            assert moment == Q(1, 4)
    assert moment == Q(21, 512)
    assert Q(19, 11)**2 < 3
    assert 2 + 2*Q(19, 11) > Q(17, 4) + Q(20, 17)
    assert Q(17, 4)*Q(6, 25) == Q(51, 50) and Q(8, 4**11) < Q(1, 50)
    assert Q(277, 16) + Q(23, 10)/(1-Q(3, 10)) < 21
    assert Q(4, 189) > Q(1, 50) and Q(1, 9) > Q(1, 50)
    assert ratio_bounds(Q(96, 125))[1] < Q(3, 16) and 2 * 15**11 < 16**11
    u = Q(63, 25)
    assert u*u/4 < Q(8, 5) and ratio_bounds(u)[1] < Q(13, 25)
    assert 1+Q(4, 5)+(Q(8, 5)**2/12)/(1-Q(2, 15)) < Q(41, 20)
    assert 1+4*Q(13, 25)**4/(1-Q(9, 64)) < Q(7, 6)**2
    assert Q(41, 20)**2 * Q(7, 6) < 5
    assert 16*(Q(1, 5)-Q(1, 375))-Q(4, 239) > Q(25, 8)
    print('Haar moments, Bessel and box margins, flat partition bounds: verified.')


if __name__ == '__main__':
    check_parity_quotient()
    check_flux()
    check_box()
    check_constants()
    check_row('.835', '.685', '1/16', '.20294', '5', 1, True)
    check_row('.845', '.900', '.1314', '.205232', '29/25', 1, False)
    check_row('.847', '.934', '.142', '.20569', '1', 1, False)
    check_row('.8255', '.349', '.0089', '.200755', '5', 2, True)
    check_row('.828', '.456', '.019', '.20132', '23/20', 2, False)
    check_row('.829', '.480', '.022', '.20155', '1', 2, False)
