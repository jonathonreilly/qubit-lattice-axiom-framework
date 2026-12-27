"""HG217. Exact controls for the angular projection, primitive and energy order."""
from fractions import Fraction as F
from math import factorial, comb


def projection():
    # Quadrature at y=1,2,3 with signed masses killing y^2 and y^4.
    y = [1, 2, 3]
    def mass(i):
        m = F(1, 3)
        for j in y:
            if i != j:
                m *= F(j*j, j*j-i*i)
        return m
    w = [mass(i) for i in y]
    assert sum(w) == F(1, 3)
    assert all(sum(a*x**k for a,x in zip(w,y)) == 0 for k in (2,4))
    for h in range(7):
        for t in (F(1,7), F(1), F(31)):
            a = [t**(h+3+j)/(h+3+j) for j in range(3)]
            values = [8*t*t*k**4*a[0] + 6*t*k*k*a[1] + 3*a[2] for k in y]
            assert sum(v*c for v,c in zip(values,w)) == a[2]
            assert sum(values)/9 > a[2]


def primitive():
    # F(-x)=x^j. Compare expansion of (Z-X)^10 and 11 differentiations.
    for j in range(18):
        c = sum(F((-1)**k * comb(10, k), j+12+k) for k in range(11)) / (j+5)
        d = c * factorial(j+22) / factorial(j+11)
        assert d == F(factorial(10), j+5)
        assert d * (j+5) == factorial(10)
        assert d * (j+4) != factorial(10)


def rate():
    # delta=1/b. e^(1/b) > 1+1/b yields a rational sufficient check.
    for b in [1, 5, 20, 100]:
        t = 512*b
        while (b+1)**t * 2**16 <= 2*(t+2)**16 * b**t:
            t *= 2
        assert (b+1)**t * 2**16 > 2*(t+2)**16 * b**t
        assert (b+1)*2**16 <= 2*3**16*b


def visibility():
    # Fast eigenvalue 1/2, slow eigenvalue 1. Initial weights w,1-w.
    # At the chosen horizon the slow fraction is tiny, and much later it dominates.
    for u in (3, 11, 27):
        w = F(1, 2**(4*u))
        def slow(j):
            return w/(w+(1-w)*F(1, 2)**(2*j))
        assert max(slow(j) for j in range(u+1)) <= F(1, 2**u)
        assert slow(3*u) > F(1, 2)


if __name__ == "__main__":
    visibility()
    projection()
    primitive()
    rate()
    print("HG217 finite angular, primitive and long-lag controls passed")
