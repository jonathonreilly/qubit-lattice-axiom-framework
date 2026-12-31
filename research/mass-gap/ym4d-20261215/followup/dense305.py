"""DB305. Exact noncommuting chord derivative, path sums and parity controls."""
from fractions import Fraction as Q
from itertools import product


def add(x, y):
    return tuple(a+b for a, b in zip(x, y))


def scale(c, x):
    return tuple(c*a for a in x)


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def cross(x, y):
    return tuple(x[j]*y[k]-x[k]*y[j] for j, k in ((1,2),(2,0),(0,1)))


def mul(x, y):
    return (x[0]*y[0]-dot(x[1:], y[1:]),) + add(
        add(scale(x[0], y[1:]), scale(y[0], x[1:])), cross(x[1:], y[1:]))


def rotations():
    q, u = Q(3,5), (Q(12,25),Q(16,25),Q(0))
    z = (q,)+u
    assert dot(z,z) == 1
    for i in ((1,0,0),(0,1,0),(0,0,1)):
        for a, b in ((5,-1),(2,2),(0,1)):
            dz = add(scale(a, mul((0,)+i,z)), scale(-b,mul(z,(0,)+i)))
            assert dz[1:] == add(scale((a-b)*q, i), scale(a+b,cross(i,u)))
            goal = scale(a-b,i)
            e = add(goal,scale(-1,dz[1:]))
            # M(r)=qr+r cross u, inverse at unit z.
            r = add(add(scale(q,e),scale(-1,cross(e,u))),scale(dot(e,u)/q,u))
            assert add(dz[1:],mul((0,)+r,z)[1:]) == goal
            assert dz[1:] != goal  # even when the two path sums agree


def parity():
    rows = list(product((-1,1), repeat=4))
    def p(x):
        return x[0]*x[1]*x[2]*x[3]
    for r in (Q(1,2),Q(999,1000),Q(1)):
        for x in rows:
            kernel = [(1+r*p(x)*p(y))/16 for y in rows]
            assert sum(kernel) == 1
            for j in range(4):
                assert sum(k for k,y in zip(kernel,rows)
                           if y[:j]+y[j+1:] == (1,1,1)) == Q(1,8)
            assert sum(k*p(y) for k,y in zip(kernel,rows)) == r*p(x)
            for t in product((-1,1), repeat=3):
                cond = sum(8*k*y[-1] for k,y in zip(kernel,rows) if y[:3] == t)
                assert abs(cond) == r


if __name__ == "__main__":
    rotations()
    parity()
    print("DB305 finite identities passed")
