"""Additional finite controls. Run with the same environment as check67.py."""
from itertools import product
from math import log
from check67 import check, memory, np


def entropy(p):
    return -(p*np.log(p)).sum()


def info(p):
    return entropy(p.sum(1)) + entropy(p.sum(0)) - entropy(p)


def strict(t):
    # X, U1, Z, U2 on a circle of 2t rows, two bits in a row.
    transfer = np.array([[4., .4, .7, .5], [.4, 4.1, .6, .8],
                         [.7, .6, 4.3, .9], [.5, .8, .9, 4.2]])
    eigen = np.linalg.eigvalsh(transfer)
    assert eigen.min() > 0

    def heat(length):
        return log(((eigen / eigen.max())**length).sum())

    reach = np.linalg.matrix_power(transfer, t-1)
    table = np.einsum("xa,az,zb,bx->xazb", reach, transfer, transfer, reach)
    table /= table.sum()
    xz = table.sum((1, 3))
    mutual = info(xz)
    wide = info(table.sum(2).reshape(4, 16))
    one = info(table.sum(3).reshape(4, 16))
    defect = wide - mutual
    cond = table.sum(0)
    cond /= cond.sum(axis=1, keepdims=True)
    c = 4*cond.min()
    assert 0 < c < 1
    assert heat(2*t) <= mutual <= 2*heat(t)-heat(2*t)
    assert 0 < defect <= min(2*(one-mutual), 2*(heat(t-2)-heat(2*t)))
    if t == 4:
        # A single neighbour does not screen the reverse arc.
        dropped = info(table.sum((2, 3)))
        assert 2*(dropped-mutual) < defect
    for order in ([0, 1, 2, 3], [0, 2, 1, 3]):
        p = xz[np.ix_(order, order)]
        prefix = info(p.reshape(4, 2, 2).sum(2))-info(p.reshape(2, 2, 2, 2).sum((1, 3)))
        assert 0 < 2*prefix < mutual
        assert c*mutual <= (1+c)*prefix+(1-c)*defect
    memory()


def clipped(lengths):
    n = 1 << (max(lengths)-1).bit_length()
    levels = [1 << j for j in reversed(range(n.bit_length()-1))]
    par = {}
    for point in product(*(range(l) for l in lengths)):
        x = [0]*3
        for level in levels:
            for j in range(3):
                if point[j] & level:
                    for _ in range(level):
                        start = tuple(x)
                        x[j] += 1
                        assert par.setdefault(tuple(x), start) == start
                        assert x[j] < lengths[j]
    assert len(par) == np.prod(lengths)-1
    for axis in range(3):
        corner = [0]*3
        for i in range(1, lengths[axis]):
            old = tuple(corner)
            corner[axis] = i
            assert par[tuple(corner)] == old
    memory()


if __name__ == "__main__":
    for lag in range(4, 13):
        strict(lag)
    check(True, "ST67 information and heat charges under both bit orders")
    binary = np.array([[.375, .125], [.125, .375]])
    check(info(binary) > .1, "a noisy pair has positive information and empty strict past")
    for sides in product((8, 9, 12, 15), repeat=3):
        clipped(sides)
    check(True, "FT67 clipped trees retain every coordinate ray in 64 cuboids")
    for j in range(6, 31):
        # The moment loss occurs only above the smaller radius.
        cost = sum(1 if 2**k <= 2**j / j**1.5 else j**.5
                   for k in range(1, j+1))
        assert cost <= 3*j
        assert sum(2**k * (1+j-k) for k in range(j+1)) <= 4*2**j
    check(True, "BT67 two scale sums for the local and boundary path changes")
    print("finite controls only")
