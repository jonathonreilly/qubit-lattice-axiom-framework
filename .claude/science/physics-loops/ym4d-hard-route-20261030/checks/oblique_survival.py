"""Check the block estimate by summing the positive paths explicitly.

The signs and the two types on each wall give a joint law on 16 points.
Only the even row persists across full updates. Conditional on this row
the last column draw is fresh, so we integrate out that draw in the gate.
"""
from fractions import Fraction as F
from itertools import product
from math import prod


def check(e, t, data):
    wall = list(product((0, 1), (-1, 1)))
    mass = {((a, x), (b, y)): (e if a != b else 1-e)*(1+t[b]*x*y)/8
            for (a, x), (b, y) in product(wall, repeat=2)}
    assert sum(mass.values()) == 1 and min(mass.values()) > 0
    row = {i: sum(mass[i, j] for j in wall) for i in wall}
    col = {j: sum(mass[i, j] for i in wall) for j in wall}
    kernel = {(i, k): sum(mass[i, j]*mass[k, j]/(row[i]*col[j]) for j in wall)
              for i, k in product(wall, repeat=2)}

    def gate(i, j):
        a, x = i
        p, q = mass[i, j], mass[(a, -x), j]
        return 1-(1-((p-q)/(p+q))**2)**2/256

    survive = {i: sum(mass[i, j]*gate(i, j)/row[i] for j in wall) for i in wall}
    f = {(a, x): data[a]*x for a, x in wall}
    g = f
    energy = []
    for _ in range(7):
        energy.append(sum(row[i]*g[i]**2 for i in wall))
        odd = {j: sum(mass[i, j]*g[i] for i in wall)/col[j] for j in wall}
        g = {i: sum(mass[i, j]*odd[j] for j in wall)/row[i] for i in wall}

    for n in range(1, 4):
        total = discounted = F(0)
        for path in product(wall, repeat=2*n+1):
            weight = row[path[0]] * f[path[0]]**2
            weight *= prod(kernel[i, j] for i, j in zip(path, path[1:]))
            total += weight
            discounted += weight * prod(survive[i] for i in path[n:2*n])
        assert total == energy[0]
        assert energy[2*n] <= discounted + (energy[n]-energy[2*n])/32
    print(f"3 windows, e={e}, column coefficients={tuple(map(str, t))}")


if __name__ == "__main__":
    check(F(1, 3), (F(-2, 3), F(4, 5)), (1, -2))
    check(F(1, 10), (F(0), F(-1, 3)), (2, 3))
    tiny = F(1, 2**32)
    check(tiny, (F(1, 2), 1-tiny), (1, 0))
