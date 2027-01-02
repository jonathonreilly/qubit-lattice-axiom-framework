"""Compare the written formulas with the ordered exponential series over Q.

Each letter denotes an arbitrary anti-Hermitian matrix. This diagnostic uses
cyclic real trace and word reversal. It supplies no proof by computation.
"""

from collections import defaultdict
from fractions import Fraction


def letter(name):
    return {(name,): Fraction(1)}


def scaled(poly, factor):
    return {word: value * factor for word, value in poly.items()}


def add(*polys):
    result = defaultdict(Fraction)
    for poly in polys:
        for word, value in poly.items():
            result[word] += value
    return {word: value for word, value in result.items() if value}


def product(left, right, limit=None):
    result = defaultdict(Fraction)
    for a, a_value in left.items():
        for b, b_value in right.items():
            if limit is None or len(a) + len(b) <= limit:
                result[a + b] += a_value * b_value
    return dict(result)


def difference(left, right):
    return add(left, scaled(right, -1))


def bracket(left, right):
    return difference(product(left, right), product(right, left))


def exp_coefficient(factors, degree):
    unit = {(): Fraction(1)}
    series = unit
    for linear in factors:
        term = unit
        factor = unit
        for k in range(1, degree + 1):
            term = scaled(product(term, linear), Fraction(1, k))
            factor = add(factor, term)
        series = product(series, factor, degree)
    return {word: value for word, value in series.items() if len(word) == degree}


def least_rotation(word):
    return min(word[k:] + word[:k] for k in range(len(word)))


def compare_traces(description, direct, proposed):
    residual = defaultdict(Fraction)
    for word, value in difference(direct, proposed).items():
        forward = least_rotation(word)
        backward = least_rotation(word[::-1])
        sign = (-1) ** len(word)
        if forward == backward and sign == -1:
            continue
        key = min(forward, backward)
        residual[key] += value if key == forward else sign * value
    if any(residual.values()):
        raise AssertionError(description)
    print("Exact word check passed — " + description)


def frame(root, edge, tip):
    linear = difference(add(root, edge), tip)
    quadratic = difference(bracket(root, edge), add(bracket(root, tip), bracket(edge, tip)))
    return linear, scaled(quadratic, Fraction(1, 2))


def main():
    a, b = letter("A0"), letter("B0")
    staples = []
    staple_logs = []
    for i in ("1", "2"):
        u, v = letter("U" + i), letter("V" + i)
        a_tip, b_tip = letter("A" + i), letter("B" + i)
        x, q = frame(a, u, a_tip)
        y, t = frame(b, v, b_tip)
        path = [a, u, scaled(a_tip, -1), b_tip, scaled(v, -1), scaled(b, -1)]
        direct = exp_coefficient(path, 3)
        compare_traces("raw plane " + i, direct, product(difference(x, y), difference(q, t)))
        h = letter("H" + i)
        staples.append([u, h, scaled(v, -1)])
        staple_logs.append(frame(u, h, v))

    (s1, t1), (s2, t2) = staple_logs
    mean = scaled(add(s1, s2), Fraction(1, 2))
    direct = add(*(exp_coefficient(path + [scaled(mean, -1)], 3) for path in staples))
    sewn = scaled(product(difference(s1, s2), difference(t1, t2)), Fraction(1, 2))
    compare_traces("sewn common-link cubic at the Gaussian mean", direct, sewn)

    x, y = letter("X"), letter("Y")
    relative = [x, scaled(y, -1)]
    compare_traces("recoded cubic", exp_coefficient(relative, 3), {})
    delta = difference(x, y)
    square = product(delta, delta)
    comm = bracket(x, y)
    quartic = difference(product(square, square), product(comm, comm))
    compare_traces("recoded quartic", scaled(exp_coefficient(relative, 4), 24), quartic)

    curl = letter("C")
    affine = [a, add(x, curl), scaled(a, -1), scaled(x, -1)]
    compare_traces("affine Dirichlet plaquette", exp_coefficient(affine, 3),
                   product(bracket(a, x), curl))


if __name__ == "__main__":
    main()
