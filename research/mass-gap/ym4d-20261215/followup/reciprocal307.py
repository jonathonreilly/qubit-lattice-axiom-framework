"""RC307. Exact finite controls. Run with python3 reciprocal307.py."""
from collections import Counter
from fractions import Fraction as F
from itertools import product

ONE = (1, 0, 0, 0)
ZERO = (0, 0, 0, 0)


def plus(*vs):
    return tuple(map(sum, zip(*vs)))


def times(c, v):
    return tuple(c*x for x in v)


def inv(a):
    return (a[0], *times(-1, a[1:]))


def mul(a, b):
    w, x, y, z = a
    t, i, j, k = b
    return (w*t-x*i-y*j-z*k, w*i+x*t+y*k-z*j,
            w*j-x*k+y*t+z*i, w*k+x*j-y*i+z*t)


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def unit(a, b, c):
    r = a*a + b*b + c*c
    return times(F(1, 1+r), (1-r, 2*a, 2*b, 2*c))


def frozen(reverse):
    # Product-rule jets on the original links versus exponentials at face base.
    links = [unit(1, 2, 3), unit(-1, 2, 0), unit(1, 1, 0), unit(0, -1, 1)]
    fields = [(0, 1, 0, 1), (0, 0, 2, 0), (0, -2, 1, 0), (0, 0, 2, 1)]
    p, dp, ddp = ONE, ZERO, ZERO
    transported = []
    for j, (a, z) in enumerate(zip(links, fields)):
        da, dda = mul(z, a), times(-dot(z, z), a)
        if j in reverse:
            a, da, dda = inv(a), inv(da), inv(dda)
            base = mul(p, a)
            z = times(-1, z)
        else:
            base = p
        transported.append(mul(mul(base, z), inv(base)))
        p, dp, ddp = (mul(p, a), plus(mul(dp, a), mul(p, da)),
                      plus(mul(ddp, a), times(2, mul(dp, da)), mul(p, dda)))
    total = plus(*transported)
    second = times(-dot(total, total), ONE)
    ordered = ZERO
    for j, a in enumerate(transported):
        for b in transported[j+1:]:
            ordered = plus(ordered, mul(a, b), times(-1, mul(b, a)))
    assert mul(plus(second, ordered), p) == ddp
    assert mul(second, p)[0] != ddp[0], "missing commutator went undetected"
    # Check the bound after squaring away the only square root.
    excess = max(0, abs(ddp[0]) - dot(total, total))
    assert excess**2 <= 9 * dot(p[1:], p[1:]) * sum(dot(x, x) for x in fields)**2


def shell(t, off):
    # K_3 along a finite axial run, shifted transversely by off.
    # Compare direct enumeration with counts of intersections of max-norm balls.
    run = [(i, off, 0, 0) for i in range(-t, t+1)]
    actual = Counter()
    for x in product(range(2-2*t, 2*t-1), repeat=4):
        r = 1 + max(map(abs, x))
        if t <= r < 2*t:
            for p in run:
                actual[max(abs(a-b) for a,b in zip(p, x))] += 1

    def count(p, a, m):
        n = 1
        for j in p:
            n *= max(0, min(a, j+m) - max(-a, j-m) + 1)
        return n

    total = F(0)
    for m in range(4*t + 1):
        hits = sum(count(p, 2*t-2, m) - count(p, 2*t-2, m-1) for p in run)
        hits -= sum(count(p, t-2, m) - count(p, t-2, m-1) for p in run)
        assert hits == actual[m]
        total += F(hits, (1+m)**3)
    assert total == sum(F(c, (1+m)**3) for m,c in actual.items())
    return total


def powers():
    # Negative powers of beta. The annular and discarded terms intersect
    # when 3r/2 = 1-2r. Keep L from the smaller-chart argument.
    r, l = 1 / (2+F(3, 2)), F(1, 4)
    boundary = -3*r/2
    discarded = 2*r-1
    replaced = 3*r/2-F(1, 2)-3*l/2
    squared = [-1, 3*r/2-F(3, 2), 5*l/2-F(3, 2), 2*l-F(3, 2),
               l+r-2, 3*r-2]
    assert max(squared) < 2*boundary
    assert replaced < boundary == discarded
    print("Squared force powers for surface error and integrated errors",
          2*boundary, max(squared))


if __name__ == "__main__":
    powers()
    for orientation in [(2, 3), (0, 1), (0, 3), (1, 2)]:
        frozen(orientation)
    print("Ordered Hessian agrees in four orientations. Omissions detected.")
    for size in (1, 2, 4):
        print("Axial sums at", size, "centered and displaced",
              shell(size, 0), shell(size, size))
