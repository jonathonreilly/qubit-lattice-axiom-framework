"""MS219. Test the crossed sign by truncated Taylor kernels on unit quaternions."""
from fractions import Fraction as F
from itertools import product
from math import factorial


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def mul(x, y):
    a, b, c, d = x
    e, f, g, h = y
    return (a*e-b*f-c*g-d*h, a*f+b*e+c*h-d*g,
            a*g-b*h+c*e+d*f, a*h+b*g-c*f+d*e)


def conj(x):
    a, b, c, d = x
    return (a, -b, -c, -d)


def axis(p, i):
    return mul(mul(conj(p), tuple(int(k == i) for k in range(4))), p)


def check():
    links = [(F(1), 0, 0, 0), (F(3, 5), F(4, 5), 0, 0),
             (F(1, 2),)*4, (0, 0, F(3, 5), F(-4, 5))]
    count = 0
    for x, y, p, q in product(links, repeat=4):
        b = mul(x, conj(y))
        left = mul(mul(p, b), conj(p))[1:]
        right = mul(mul(q, b), conj(q))[1:]
        u, h = F(0), F(0)
        for i in range(1, 4):
            dx, dy = mul(axis(p, i), x), mul(axis(q, i), y)
            u += dot(dx, y)*dot(x, dy)
            h += dot(dx, dy)
        assert u == -dot(left, right)
        assert abs(h) <= 3
        # Direct product expansion of exp(<x+s dx,y+t dy>) through st.
        m = 5
        series = [sum(dot(x, y)**i/F(factorial(i)) for i in range(n+1))
                  for n in range(m+1)]
        direct = F(0)
        for i in range(1, 4):
            dx, dy = mul(axis(p, i), x), mul(axis(q, i), y)
            coeff = [F(1), F(0), F(0), F(0)]
            base = [dot(x, y), dot(dx, y), dot(x, dy), dot(dx, dy)]
            for n in range(1, m+1):
                coeff = [sum(coeff[a]*base[j-a] for a in range(4)
                             if a & j == a) for j in range(4)]
                direct += coeff[3]/factorial(n)
        cross = dot(left, right)*series[m-2]
        assert direct == h*series[m-1]-cross
        count += direct != h*series[m-1]+cross
    assert count > 0
    print("256 crossed tests, reversed sign rejected in", count)

    # Two bounded positive differences tensor independently. Reusing a link
    # can yield a negative determinant instead for the entrywise ratio.
    c = [[F(1), F(1, 2)], [F(1, 2), F(1)]]
    a = [[F(3, 4), F(3, 4)], [F(3, 4), F(3, 4)]]

    def det(b):
        return b[0][0]*b[1][1]-b[0][1]*b[1][0]

    assert det(a) == 0 and det([[x-y for x, y in zip(i, j)]
                                for i, j in zip(c, a)]) == 0
    assert det([[y*y/x for x, y in zip(i, j)] for i, j in zip(c, a)]) < 0
    print("Double use of the same links can fail positive order")


if __name__ == "__main__":
    check()
