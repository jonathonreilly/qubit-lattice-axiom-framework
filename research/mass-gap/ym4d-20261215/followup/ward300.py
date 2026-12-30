"""WT300 finite algebra controls, no Wilson estimates imported."""
from math import cos, sin, sqrt, pi, exp, fsum, isclose
from cmath import exp as cexp
from itertools import product


def sub(a, b):
    return tuple(x-y for x, y in zip(a, b))


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def norm(a):
    return sqrt(dot(a, a))


def mul(a, b):
    r, i, j, k = a
    s, x, y, z = b
    return (r*s-i*x-j*y-k*z, r*x+i*s+j*z-k*y,
            r*y-i*z+j*s+k*x, r*z+i*y-j*x+k*s)


def inv(a):
    return (a[0], -a[1], -a[2], -a[3])


one = (1., 0., 0., 0.)
axis = (0., 1., 0., 0.)
later = (0., 0., 1., 0.)


def ward():
    # Common one-vertex orbit on the entire suffix. The only crossing
    # depends on g, whereas the later face has both g and g^{-1}.
    terms, divs, broken = [], [], []
    count = 256
    beta = 2.0
    initial = (cos(.4), sin(.4), 0., 0.)
    for i in range(count):
        t = 2*pi*i/count
        g = (cos(t), sin(t), 0., 0.)
        face = mul(mul(g, later), inv(g))
        chi = face[3]
        dchi = sub(mul(axis, face), mul(face, axis))[3]
        w = exp(beta*dot(initial, g))
        score = beta*dot(sub(initial, g), mul(axis, g))
        terms.append(w*score*chi)
        divs.append(w*dchi)
        broken.append(w*beta*dot(sub(initial, g), axis)*chi)
    # The trapezoidal rule tests a periodic analytic identity.
    assert abs(fsum(terms+divs)/count) < 1e-12
    assert abs(fsum(terms)/count) > 0.1
    assert abs(fsum(broken+divs)/count) > 0.02
    print("orbit score, derivative and total",
          fsum(terms)/count, fsum(divs)/count, fsum(terms+divs)/count)
    for u in (axis, later, one):
        for w in (axis, later, one):
            difference = sub(w, u)
            assert dot(difference, mul(axis, difference)) == 0


def word():
    def quat(z):
        return cos(z), sin(z)/3, 2*sin(z)/3, 2*sin(z)/3

    def oriented(seq):
        return seq[0], seq[1], inv(seq[2]), inv(seq[3])

    def plaquette(seq):
        a, b, c, d = oriented(seq)
        return mul(mul(a, b), mul(c, d))

    base = [quat(.3), axis, quat(-.2), later]
    moved = [mul(quat(.2), x) for x in base]
    # An inverted link acts on the other side after conjugation.
    exact = sub(plaquette(moved), plaquette(base))
    increments = [sub(b, a) for a, b in zip(oriented(base), oriented(moved))]
    linear = tuple(sum(row[i] for row in increments) for i in range(4))
    scale = sum(norm(sub(a, b)) for a, b in zip(base, moved))
    size = sum(norm(sub(a, one)) for a in base+moved)
    assert norm(sub(exact, linear)) <= scale*size
    assert norm(sub(exact, linear)) > 1e-3


def smoothing():
    # Compare the heat integral with the transverse Fourier multiplier
    # on every spatial character. Constants belong to the retained part.
    side, r = 11, 4
    for idx in product(range(side), repeat=3):
        angles = [2*pi*x/side for x in idx]
        grad = [1-cexp(1j*x) for x in angles]
        z = sum(abs(x)**2 for x in grad)
        avg = 1.
        for a in angles:
            avg *= abs(sum(cexp(1j*a*l) for l in range(r))/r)**2
        if not z:
            assert avg == 1
            continue
        assert 0 <= 1-avg+1e-14 <= min(1., r*r*z)+1e-12
        vec = [1., -2., 3.]
        longitudinal = sum(a.conjugate()*b for a, b in zip(grad, vec))/z
        curl = [[grad[i]*vec[j]-grad[j]*vec[i] for j in range(3)]
                for i in range(3)]
        for j in range(3):
            adj = sum(grad[i].conjugate()*curl[i][j] for i in range(3))
            retained = avg*vec[j] + (1-avg)*adj/z
            assert abs(retained-(vec[j]-(1-avg)*grad[j]*longitudinal)) < 1e-12


def scales():
    for k in (2, 8, 32, 128, 512):
        beta = k**5
        r = int(sqrt(k-1))+1
        loss = k**-2
        assert isclose(loss, beta**(-2/5))
        assert r*sqrt(k)*beta**(-.75) <= 2*beta**(-.5)
        cost = fsum(r*n**1.5/beta for n in range(1, k+1))
        assert cost <= 2*loss
        assert sqrt(k/beta) <= loss
    assert fsum(k*n**1.5/beta for n in range(1, k+1)) > 5*loss


if __name__ == "__main__":
    ward()
    word()
    smoothing()
    scales()
