"""Exact arithmetic controls for DE64. No estimate of a Wilson gap."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import comb, prod


def mul(a, b):
    return [[sum(x*y for x, y in zip(row, col)) for col in zip(*b)]
            for row in a]


def power(a, n):
    p = [[1, 0], [0, 1]]
    for _ in range(n):
        p = mul(p, a)
    return p


def trace(a):
    return a[0][0]+a[1][1]


def circle(d):
    b = 2*d
    l = 2*b
    t = [[3, 1], [1, 2]]

    def odd(w, i):
        return (1+w[i])*(w[(i+1) % l]-w[i-1])

    states = list(product(range(2), repeat=l))
    weights = [prod(t[w[i-1]][w[i]] for i in range(l)) for w in states]
    z = sum(weights)
    assert z == trace(power(t, l))
    mark = [[sum(t[x][y]*t[y][u]*(1+y)*(u-x) for y in range(2))
             for u in range(2)] for x in range(2)]
    assert mark[0][1] == -mark[1][0] != 0
    c = []
    for n in range(2, b+1):
        direct = sum(a*odd(w, 0)*odd(w, n) for w, a in zip(states, weights))
        trans = trace(mul(mul(mark, power(t, n-2)), mul(mark, power(t, l-n-2))))
        assert direct == trans < 0
        c.append(Q(-direct, z))
    assert all(y*y <= x*w for x, y, w in zip(c, c[1:], c[2:]))
    assert c[-1]*c[0]**(b-3) >= c[1]**(b-2)
    assert c[-1] < c[0]
    count, first, last = Counter(), Counter(), Counter()
    for w, a in zip(states, weights):
        pins = w[::d]
        count[pins] += a
        first[pins] += a*odd(w, 0)
        last[pins] += a*odd(w, b)
    projected = sum(Q(first[k]*last[k], count[k]*z) for k in count)
    pred = sum(Q(first[k]**2, count[k]*z) for k in count)
    assert -projected == c[-1] <= pred
    print("Period", l, "positive odd correlation", c[-1],
          "bounded by squared prediction", pred)


def moment(n):
    # Catalan moments of one Haar quaternion coordinate.
    return Q(0) if n % 2 else Q(comb(n, n//2), (1+n//2)*2**n)


def sphere(d, cutoff=12):
    # With T=1+4rxy integrate the opposite pin z first. The scaled
    # difference is 16 (1-x^2)(y-w)^2 (1+4r^(2d)yw) divided by
    # (1+r^(4d))(1+4r^d xy)(1+4r^d xw). Expand both inverses.
    r = Q(1, 5)
    a = 4*r**d
    value = Q(0)
    for i, j in product(range(cutoff+1), repeat=2):
        xpart = moment(i+j)-moment(i+j+2)
        for k, factor in enumerate([1, 4*r**(2*d)]):
            u, v = i+k, j+k
            yw = (moment(u+2)*moment(v)-2*moment(u+1)*moment(v+1)
                  + moment(u)*moment(v+2))
            value += (-a)**(i+j)*xpart*yw*factor
    value *= Q(16)/(1+r**(4*d))
    error = 256*a**(cutoff+1)/(1-a)**2
    # f(x)=2x has integrated squared gradient 3. The two predictors
    # contribute twice that value in the limit.
    assert abs(value-6)+error < 40*a*a
    assert value-error > 3
    print("d", d, "scaled force", f"{float(value):.12g}",
          "series tail at most", f"{float(error):.2g}", "(rounded)")


if __name__ == "__main__":
    circle(2)
    circle(3)
    for gap in [2, 4, 8, 16]:
        sphere(gap)
