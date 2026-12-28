"""CF242 finite controls. Only the standard library is used."""
from fractions import Fraction as F
from itertools import product


def cross(a, b):
    return tuple(a[i-2]*b[i-1] - a[i-1]*b[i-2] for i in range(3))


def plus(*vs):
    return tuple(map(sum, zip(*vs)))


def mul(a, b):
    x, u, y, v = a[0], a[1:], b[0], b[1:]
    return (x*y-sum(i*j for i, j in zip(u, v)), *plus(
        [x*i for i in v], [y*i for i in u], cross(u, v)))


def norm(a):
    return sum(x*x for x in a)


def moments():
    # Compare the differentiated quaternion with two separate signed maps.
    u = (F(4, 5), 0, 0)
    s = F(3, 5)
    h = (s, *u)
    v, w = (1, -2, 4), (3, -1, 2)
    rot = (F(5, 13), 0, F(12, 13), 0)
    rbar = (rot[0], 0, -rot[2], 0)
    d = mul(mul(rbar, (0, *w)), rot)[1:]
    diff = plus(mul((0, *[-z for z in v]), h), mul(h, (0, *d)))[1:]
    T = plus([s*x for x in d], cross(u, d))
    L = plus([s*x for x in v], [-x for x in cross(u, v)])
    assert diff == plus(T, [-x for x in L])
    assert norm(T) <= norm(w) and norm(L) <= norm(v)
    assert diff != tuple(s*(j-i) for i, j in zip(v, d))

    # No smallness or sign on the individual allocations.
    for x, y, a, b, cost in product(range(-2, 3), repeat=5):
        common = F(3, 8)
        MF, MB = cost, 1-cost
        left = common*(x-y)+MF
        right = common*(b-a)-MB
        assert left-right == common*((x+a)-(y+b))+1
        assert left**2+right**2 >= (left-right)**2/2
        if cost == 1:
            assert left+right != common*((x+a)-(y+b))+1 or a == b


def spread():
    N = 60
    beta = 6
    z = F(beta-1, beta)
    a = [F(i*(N-i)) if N//3 <= i < 2*N//3 else F(0) for i in range(N)]
    for p in [F(0), F(1), F(1, 2), F(-2)]:
        Fwd, Rev = [F(0)]*(N+1), [F(0)]*(N+1)
        for i in range(N):
            j = N-1-i
            Fwd[i+1] = z*Fwd[i]+(p*a[i])**2/beta
            Rev[j] = z*Rev[j+1]+((1-p)*a[j])**2/beta
        assert sum(Fwd)+sum(Rev) >= z**(beta-1)*norm(a)/2
    # Without adaptedness two opposite copies can cancel.
    assert sum((u+v)**2 for u, v in product([-1, 1], repeat=2))/4 == 2
    assert sum((u-u)**2 for u in [-1, 1])/2 == 0


if __name__ == "__main__":
    moments()
    spread()
    print("CF242 quaternion, split and two-sided propagation checks passed")
