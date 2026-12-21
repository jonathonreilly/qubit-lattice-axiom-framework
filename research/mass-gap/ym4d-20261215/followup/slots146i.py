"""Finite controls for SL146i. No simulation or external imports."""
import resource
import sys
from fractions import Fraction as F
from itertools import product
from math import comb, exp, log, sqrt


def memory():
    used = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    assert used * (1 if sys.platform == "darwin" else 1024) < 1_900_000_000


def means(n, negative, q):
    z = F(n-2*negative, n)
    a, b = F(1), z
    for j in range(1, q):
        a, b = b, (n*z*b-j*a)/(n-j)
    return b


def sampling():
    count = 0
    for n in range(4, 21):
        for q in range(2, n+1, 2):
            for neg in range(n+1):
                ref = sum((-1)**j*comb(neg, j)*comb(n-neg, q-j)
                          for j in range(q+1))
                assert means(n, neg, q) == F(ref, comb(n, q))
                count += 1
    # Test the two branches of the bound on either side of the root.
    for q in (2, 4, 16, 50):
        n = q*128**2
        for z in (0, 1, 2, 3, 16, 32, 64, 127, 128):
            for direction in (1, -1):
                neg = (128-direction*z)*n//256
                x = means(n, neg, q)
                if z >= 2:
                    assert x >= F(z, 256)**q
                else:
                    assert abs(x) <= F(4, 128)**q
                count += 1
    print("sign-list checks", count)


def spectral(s, b, w):
    # A positive circulant chain on four sites. Separate the constant, cosine,
    # sine and alternating modes. The alternating mode is close to static.
    r = (1., .998, .998, .997)
    basis = ((.5, .5, .5, .5),
             (1/sqrt(2), 0., -1/sqrt(2), 0.),
             (0., 1/sqrt(2), 0., -1/sqrt(2)),
             (.5, -.5, .5, -.5))
    indices = range(4)
    for x, y in product(indices, repeat=2):
        assert sum(basis[i][x]*basis[i][y]*r[i] for i in indices) > 0
    v = (2*(s//b)-1)*b
    midpoint = (v+b)//2

    def z(n):
        return sum(a**n for a in r)

    price = z(b)*z(v)/z(midpoint)**2
    # Translation by two sites is an order-two seam with signs +--+.
    twisted = sum(sign*a**s for sign, a in zip((1, -1, -1, 1), r))
    assert 0 < twisted < z(s)
    shift = log(z(s)/z(v))/(v-s)
    t = tuple(exp(shift)*a for a in r)
    assert t[0] > 1 > max(t[1:])

    def zp(n):
        return sum(a**n for a in t)

    assert abs(zp(s)-zp(v)) < 1e-11
    u = max(w, b//2)
    assert zp(2*u)/zp(s) <= price**2
    marks = []
    for x in indices:
        nxt = (x+1) % 4
        marks.append([[(t[i]*t[j])**(w/2)*.5*(
            basis[i][x]*basis[j][x]-basis[i][nxt]*basis[j][nxt])
                      for j in indices] for i in indices])
    half = s//2-2*w
    rect = sum(t[i]**half*t[j]**half*sum(a[k][i]*d[k][j] for k in indices)**2
               for a, d in product(marks, repeat=2)
               for i, j in product(indices, repeat=2))/(16*zp(s))
    for allowance in (.5*s*shift, 2*s*shift):
        keep = [i for i in indices if t[i] <= exp(allowance/s)]
        miss = sum(t[i]**s for i in indices if i not in keep)/zp(s)
        assert miss <= exp(-allowance*(v-s)/s)

        def signal(delay, subset):
            return sum(t[i]**(s-2*w-delay)*t[j]**delay*a[j][i]**2
                       for i in subset for j in indices for a in marks)/(4*zp(s))

        assert signal(w, indices)-signal(w, keep) <= sqrt(miss)+1e-14
        assert signal(0, keep) <= 1
        assert signal(u, keep) >= signal(w, keep)**(u/w)-1e-14
        q = [[sum(a[i][l]*a[j][l]*t[l]**(s-2*w-u)
                  for a in marks for l in keep)/(4*zp(s))
              for j in indices] for i in indices]
        weight = sum(t[i]**u*q[i][i] for i in indices)
        square = sum(e**2 for row in q for e in row)
        assert abs(weight-signal(u, keep)) < 1e-13
        assert square <= exp(allowance)*rect/zp(s)+1e-14
        assert weight**2 <= zp(2*u)*square+1e-14
        assert weight**2 <= exp(allowance)*price**2*rect+1e-14
        print(f"B={b}, u={u}, kept={len(keep)}, "
              f"log A={log(price):.7g}, rectangle={rect:.7g}")


if __name__ == "__main__":
    memory()
    sampling()
    for length in (8, 64, 128):
        spectral(1200, length, 16)
    memory()
