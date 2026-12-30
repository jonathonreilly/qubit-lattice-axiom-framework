"""Check the high-power estimate using exact finite transfer matrices.

Expand every product of the shared part and the remainder directly.
Use the correlation from two insertions in the doubled period.
"""
from fractions import Fraction as F
from itertools import product
from resource import RUSAGE_SELF, getrusage


def check(t, s, k, n):
    indices = range(len(t))

    def arr(f):
        return [[f(i, j) for j in indices] for i in indices]

    def mul(x, y):
        return arr(lambda i, j: sum(x[i][p]*y[p][j] for p in indices))

    def inner(x, y):
        return sum(x[i][j]*y[i][j] for i, j in product(indices, repeat=2))

    b, tail = 2*s, 2*s+1
    h = n*k+tail-s
    mark = [1, -1, 0]
    power = [arr(lambda i, j: int(i == j))]
    for _ in range(2*h):
        power.append(mul(t, power[-1]))

    def marked(length):
        return mul(arr(lambda i, j: power[b][i][j]*mark[j]), power[length-b])

    a = power[k]
    common = arr(lambda i, j: min(a[i][j], power[k-2*s][i][j]))
    loss = arr(lambda i, j: a[i][j]-common[i][j])
    small, large = power[h-s], power[h+s]
    marked_short, marked_long = marked(h-s), marked(h+s)
    pred = arr(lambda i, j: marked_short[i][j]/small[i][j])
    reference = sum(power[2*b][i][j]*power[2*h-2*b][i][j]*mark[i]*mark[j]
                    for i, j in product(indices, repeat=2))
    assert reference == inner(marked_long, marked_short)
    far = reference-sum(small[i][j]*marked_long[i][j]**2/large[i][j]
                        for i, j in product(indices, repeat=2))
    assert 0 <= far <= sum(large[i][j]*small[i][j]*pred[i][j]**2
                           for i, j in product(indices, repeat=2))-reference
    z = 2
    loaded = arr(lambda i, j: F(0))
    for word in product((0, 1), repeat=n):
        x = power[tail]
        for bit in word:
            x = mul(loss if bit else common, x)
        loaded = arr(lambda i, j: loaded[i][j]+z**sum(word)*x[i][j])
    r = (h-s-b)//s
    early = power[h-s-r*s]
    for d in (1, 2, 3):
        factor = F(3, 2)
        assert z**d <= factor**r and n <= (n-d+1)*factor
        assert all(z**d*((n-d+1)*large[i][j]-n*small[i][j]) <=
                   (n+1)*loaded[i][j] for i, j in product(indices, repeat=2))
        assert (n-d+1)*z**d*(far-(factor**2-1)*reference) <= (
            (n+1)*inner(small, loaded)+n*inner(early, early))
    assert getrusage(RUSAGE_SELF).ru_maxrss < 2_000_000_000
    print(s, k, n, h, r, mul(common, loss) != mul(loss, common))


if __name__ == "__main__":
    for matrix in (((7, 1, 2), (1, 8, 1), (2, 1, 7)),
                   ((4, 3, 3), (3, 5, 2), (3, 2, 5)),
                   ((3, 3, 3), (3, 3, 3), (3, 3, 3))):
        norm = sum(matrix[0])
        transition = [[F(v, norm) for v in row] for row in matrix]
        for step in (1, 2):
            check(transition, step, 2*step+2, 7)
