"""Finite checks for OP127. Python standard library only."""

from itertools import product
from math import ceil, comb, exp, fsum, isclose, log, log2, prod, sqrt


def check(a, b):
    assert isclose(a, b, rel_tol=1e-11, abs_tol=1e-13), (a, b)


def square_laws(joint):
    m = q = 0.0
    for x, z in product(joint, repeat=2):
        for y, t in product(range(len(x)), repeat=2):
            direct, crossed = x[y] * z[t], x[t] * z[y]
            q += sqrt(direct * crossed)
            m += min(direct, crossed)
    return m, q


def next_bit(row, prefix):
    total = fsum(m for y, m in row.items() if y.startswith(prefix))
    yes = fsum(m for y, m in row.items() if y.startswith(prefix + "1"))
    return yes / total


def switch_path(first, second, path):
    law = weight = 1.0
    odds = energy = 0.0
    for left, right, bits in ((first, second, path[0]), (second, first, path[1])):
        for i, bit in enumerate(bits):
            p = next_bit(left, bits[:i])
            q = next_bit(right, bits[:i])
            energy += (p - q) ** 2
            if bit == "0":
                p, q = 1 - p, 1 - q
            r = p / (p + q)
            assert 1 / 16 <= r <= 15 / 16
            law *= (p + q) / 2
            weight *= 2 * sqrt(r * (1 - r))
            odds += log(r / (1 - r))
    assert exp(-137 * energy) <= weight + 1e-12
    assert weight <= exp(-0.14 * energy) + 1e-12
    return law, weight, weight * exp(-abs(odds) / 2)


def switched():
    rows = [[x / 60 for x in row] for row in [[11, 2, 8, 4], [3, 16, 2, 14]]]
    m, q = square_laws(rows)
    names = ("00", "01", "10", "11")
    total = affinity = minimum = 0.0
    lower = upper = 0.0
    for a, b in product(rows, repeat=2):
        first, second = dict(zip(names, a)), dict(zip(names, b))
        for bits in names:
            h = sum((next_bit(first, bits[:i]) - next_bit(second, bits[:i]))**2
                    for i in range(len(bits)))
            mass = first[bits] * sum(b)
            lower += mass * exp(-(256/45)*h)
            upper += mass * exp(-h/2)
        for path in product(names, repeat=2):
            law, w, loss = switch_path(first, second, path)
            mass = law * sum(a) * sum(b)
            total += mass
            affinity += mass * w
            minimum += mass * loss
    check(total, 1)
    check(affinity, q)
    check(minimum, m)
    assert lower**3 <= q <= upper**(1/3)
    print(f'Independent decoy  lower {lower**3:.9f}  upper {upper**(1/3):.9f}')
    print(f"Switched assignment  mass {total:.9f}  minimum {m:.9f}  affinity {q:.9f}")


def repetition():
    # Hamming count preserves both laws and the Gram for the binary repetition code.
    raw = [[0.64, 0.01], [0.03, 0.32]]
    m, q = square_laws(raw)
    for size in (3, 6, 12):
        channels = []
        for rate in (1 / 16, 15 / 16):
            channels.append([comb(size, k) * rate**k * (1 - rate)**(size-k)
                             for k in range(size + 1)])
        gram = sum(sqrt(u * v) for u, v in zip(*channels))
        check(gram, (sqrt(15) / 8) ** size)
        result = [[sum(raw[x][y] * channels[x][u] * channels[y][v]
                       for x, y in product(range(2), repeat=2))
                   for v in range(size + 1)] for u in range(size + 1)]
        m1, q1 = square_laws(result)
        alphabet = tuple(product(range(2), repeat=4))
        extra = 0.0
        for u, v in product(alphabet, repeat=2):
            if u == v:
                continue
            a = raw[u[0]][u[1]] * raw[u[2]][u[3]]
            b = raw[v[0]][v[3]] * raw[v[2]][v[1]]
            extra += sqrt(a*b) * prod(1 if i == j else gram for i, j in zip(u, v))
        ceiling = ((1 + gram)**4 - 1) * q
        assert -1e-12 <= m1 - m <= extra + 1e-12
        assert -1e-12 <= q1 - q <= extra + 1e-12
        assert extra <= ceiling + 1e-12
        print(f"Repetition {size:2d}  minimum increase {m1-m:.9g}  Gram bound {ceiling:.9g}")


def root_and_variance():
    for index in range(16, 241):
        r = index / 256
        zero, live = 0.0, 1.0
        for j in range(1, 601):
            live *= 1 - r
            zero += live / (2*j)
            live *= 1 - 1 / (2*j)
        check(1 - zero, sqrt(r))
        d = (sqrt(r) - sqrt(1-r))**2
        w = 2 * sqrt(r * (1-r))
        check(d, 1 - w)
        for n in (1, 2, 9, 128, 10**8):
            scale, last = log(2*n), ceil(log2(n))
            base = ceil(4096 * scale)
            possible = []
            for j in range(last + 1):
                count = base * 2**j
                if j > 0 and d > 288 * scale / count:
                    continue
                if j < last and d < 16 * scale / count:
                    continue
                possible.append(2**j * (d + 1/count)**2)
            upper = max(possible) + 16 * n * (last+1) * (2*n)**-8
            assert upper <= d*d + d/4 + 2/n
            assert 1 - 2*d + upper <= w * exp(8/n)
    print("Root series and pilot second moments  225 ratios and 5 lengths")


def parity():
    names = ["".join(b) for b in product("01", repeat=5)]
    rows = [{y: (1 + sign * (-1)**y.count("1") * 0.75) / 32
             for y in names} for sign in (1, -1)]
    for length in range(5):
        for bits in product("01", repeat=length):
            p, q = (next_bit(row, "".join(bits)) for row in rows)
            check(abs(p-q), 0 if length < 4 else 0.75)
    print("Parity gap by prefix length  0 0 0 0 0.75")


if __name__ == "__main__":
    switched()
    repetition()
    root_and_variance()
    parity()
