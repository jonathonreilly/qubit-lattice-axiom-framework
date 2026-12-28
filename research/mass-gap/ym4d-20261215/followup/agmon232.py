"""Exact diagnostics for EA232. Run with Python 3, no dependencies."""

from fractions import Fraction as Q
from itertools import product


def localized_redraw():
    states = list(product(range(3), repeat=4))
    mass = {x: 1 + (x[0] + x[2])**2 + (x[1] - x[3])**2 for x in states}
    total = sum(mass.values())
    g = {x: 2*x[0] - 3*x[1] + x[2]*x[3] - 1 for x in states}
    w = {x: Q(11, 10)**max(x) for x in states}
    u = {x: w[x]*g[x] for x in states}
    energy = linear = error = Q(0)
    for x in states:
        for j in range(4):
            ys = [x[:j] + (a,) + x[j+1:] for a in range(3)]
            z = sum(mass[y] for y in ys)
            hg, hu, comm = Q(0), Q(0), Q(0)
            for y in ys:
                p = Q(mass[y], z)
                pair = p*Q(mass[x], total)
                energy += pair*(u[x] - u[y])**2/2
                error += pair*(w[x] - w[y])**2*g[x]*g[y]/2
                hg += p*(g[x] - g[y])
                hu += p*(u[x] - u[y])
                comm += p*(w[y] - w[x])*g[y]
                if w[x] > w[y]:
                    assert j == x.index(max(x))
                    assert w[x] <= Q(121, 100)*w[y]
            linear += Q(mass[x], total)*w[x]**2*g[x]*hg
            assert w[x]*hg - hu == comm
    assert energy == linear + error
    assert error != 0 and energy != linear - error


def asymmetric_control():
    # At the all-zero state, every coordinate can increase the maximum.
    # At a strictly higher endpoint only one coordinate can lower it.
    n = 31
    x = (0,)*n
    ys = [x[:j] + (1,) + x[j+1:] for j in range(n)]
    assert sum(max(y) > max(x) for y in ys) == n
    assert all(sum(y) == 1 for y in ys)
    p = Q(1, 10000)
    assert p*100**2 == 1 and (p*100)**2 == p


def placement():
    for r in (1, 2, 4, 16, 128):
        n = 4*r + 4
        count = (n-1)*n**3
        assert (n-2*r-2)**4 * 16 >= count
        # Pairs of edges in a chosen plane reduce to interval intersections.
        coords = [(0, 0), (1, 0), (0, 1), (1, 1)]
        edges = [(0, 1), (2, 3), (0, 2), (1, 3)]
        for e, f in product(edges, repeat=2):
            vertices = [coords[j] for j in e+f]
            widths = [max(axis) - min(axis) for axis in zip(*vertices)]
            overlap = (n-widths[0])*(n-widths[1])*n**2
            assert count - n**3 <= overlap <= count


if __name__ == "__main__":
    localized_redraw()
    asymmetric_control()
    placement()
    print("EA232 exact redraw, maximum and overlap controls passed")
