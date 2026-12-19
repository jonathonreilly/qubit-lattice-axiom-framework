"""LR97a. Exhaustive small circles, exact rational identities and analytic controls."""
from fractions import Fraction as F
from itertools import product
from math import fsum, log


def require(ok):
    if not ok:
        raise ArithmeticError("LR97a check failed")


def partial():
    # Two links, a spatial interaction and one face per bit across the step.
    states = tuple(product(range(2), repeat=2))

    def weight(x, y):
        cost = sum(a != b for a, b in zip(x, y))
        return F(1, 2**(cost + (x[0] != x[1]) + (y[0] != y[1])))

    x, z = (1, 0), (0, 1)
    sums = [F(0)]*3
    ratios = [F(0)]*2
    wrong = F(0)
    for path in product(states, repeat=4):
        middle = weight(path[1], path[2])*weight(path[2], path[3])
        ws = []
        for j in range(3):
            start = x[:j]+path[0][j:]
            end = z[:j]+path[0][j:]
            ws.append(weight(start, path[1])*middle*weight(path[3], end))
            sums[j] += ws[j]
        for j in (0, 1):
            ratios[j] += ws[j]*(ws[j+1]/ws[j])
        wrong += ws[0]*(ws[2]/ws[1])
    direct = 4*sum(weight(x, a)*weight(a, b)*weight(b, c)*weight(c, z)
                   for a, b, c in product(states, repeat=3))
    require((ratios[0]/sums[0])*(ratios[1]/sums[1]) == direct/sums[0])
    require((ratios[0]/sums[0])*(wrong/sums[0]) != direct/sums[0])
    print("Partial split: exact ratio on 256 loops, unmodified second law fails")


def path():
    # Ratios differ on two hidden states. Integrate the tilted force
    # using a midpoint grid and compare to the direct partition ratio.
    def f(t):
        return (2**t*log(2)+3*4**(-t)*log(.25))/(2**t+3*4**(-t))
    n = 4096
    value = fsum(f((i+.5)/n) for i in range(n))/n
    target = log((2+3/4)/4)
    require(abs(value-target) < 1e-8)
    require(abs(f(0)-target) > .25)
    print("Tilted signed increment agrees within 1e-8, frozen mean misses by > .25")


if __name__ == "__main__":
    partial()
    path()
