"""CI284. Integer enumeration on a single cycle and unequal blocks."""
from collections import Counter
from itertools import product

Q = 13
D = 4 * 9 * Q


def matrix(sizes, local=False):
    # alpha=8/9. The common denominator D is restored in powers.
    p = [[4] * Q for _ in range(Q)]
    start = 0
    for s in sizes:
        for x in range(s):
            i = start + x
            if local:
                # Deliberately broken refresh, rescaled separately below.
                p[i] = [0] * Q
                for y in range(s):
                    p[i][start+y] = 4 * Q * 40 // s
            for step in (-1, 0, 0, 1):
                p[i][start+(x+step) % s] += 8 * Q * (40 if local else 1)
        start += s
    assert all(sum(row) == D*(40 if local else 1) for row in p)
    return p


def mul(a, b):
    return [[sum(x*y for x, y in zip(row, col)) for col in zip(*b)]
            for row in a]


def powers(p):
    out = {1:p}
    for l in range(2, 7):
        out[l] = mul(out[l-1], p)
    return out


def law(p, edges):
    n = 1 + max(max(i, j) for i, j, _ in edges)
    return Counter(tuple(p[l][v[i]][v[j]] if l else int(v[i] == v[j])
                         for i, j, l in edges)
                   for v in product(range(Q), repeat=n))


def main():
    # One generator +1 on each cyclic group. No relation through h=4.
    a = powers(matrix([13]))
    b = powers(matrix([8, 5]))
    for l in range(1, 5):
        assert len({p[l][i][i] for p in (a, b) for i in range(Q)}) == 1
    for edges in (
        [(0,1,1),(1,2,1),(2,0,2)],
        [(0,1,1),(1,2,1),(2,3,1),(3,0,1),(1,0,1),(1,3,1)],
        [(0,1,2),(1,2,2),(2,3,2)],
        [(0,1,2),(1,2,2),(2,0,0)],
    ):
        assert law(a, edges) == law(b, edges)
    # A path of total length five still agrees. Its closing chord breaks it.
    path = [(0,1,2),(1,2,2),(2,3,1)]
    assert law(a, path) == law(b, path)
    assert law(a, path+[(3,0,0)]) != law(b, path+[(3,0,0)])
    assert law(a, [(0,1,2),(1,2,2),(2,0,1)]) != law(b, [(0,1,2),(1,2,2),(2,0,1)])
    assert sum(a[5][i][i] for i in range(Q)) < sum(b[5][i][i] for i in range(Q))
    wrong = matrix([8, 5], local=True)
    assert wrong[0][8] == 0 < b[1][0][8]
    assert len({wrong[i][i] for i in range(Q)}) == 2
    print("CI284 joint laws agree through circumference four.")
    print("Length five, an added equality chord and local refresh discriminate.")


if __name__ == "__main__":
    main()
