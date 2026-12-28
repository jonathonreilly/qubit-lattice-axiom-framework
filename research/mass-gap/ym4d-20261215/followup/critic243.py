"""CC243. Finite algebra and failure controls. No infinite-volume simulation."""
from cmath import exp
from fractions import Fraction as F
from itertools import combinations, product
from math import cos, sin, pi


def face_vertex_test():
    # Unit cube has 24 faces. Products of independent signs are orthogonal
    # exactly when their sets of vertices differ.
    axes = range(4)
    faces = {}
    vertices = set(product((0, 1), repeat=4))
    for a in combinations(axes, 2):
        b = sorted(set(axes) - set(a))
        faces[a] = [frozenset(v for v in vertices if (v[b[0]], v[b[1]]) == z)
                    for z in product((0, 1), repeat=2)]
        assert all(len(k) == 4 for k in faces[a])
        assert set().union(*faces[a]) == vertices
    assert len(set().union(*[set(v) for v in faces.values()])) == 24
    q = (0.32, -0.76, 1.12, -0.53)
    phase = lambda v: exp(1j * sum(v[i] * q[i] for i in axes))
    # Direct sum over corners against the product of Fourier averages.
    target = sum(map(phase, vertices))/16
    unsmoothed = []
    for a, corners in faces.items():
        z = sum(map(phase, corners[0]))/4
        unsmoothed.append(z)
        for i in sorted(set(axes) - set(a)):
            z *= (1 + exp(1j*q[i]))/2
        assert abs(z - target) < 1e-13
    assert abs(unsmoothed[0] - unsmoothed[1]) > 0.1
    # Two traceless coefficient weights with a common missing axis.
    # Alternation on n cubes in this axis leaves just two end planes.
    for n in (2, 8, 128):
        w = [0]*(n+1)
        for j in range(n):
            w[j] += (-1)**j
            w[j+1] += (-1)**j
        assert sum(v*v for v in w) == 2
        assert n >= 2


def alias_test():
    # The pushforward in the two angles keeps both preimages. The odd
    # contribution below cancels exactly. Dropping a branch corrupts J.
    def density(x, y):
        return 3 + cos(x) + cos(y) - cos(2*(x-y))/2
    for s, t in product((0., 0.32, -1.91), (0., 0.7, -2.6)):
        x, y = (s+t)/2, (s-t)/2
        both = (density(x, y) + density(x+pi, y+pi))/2
        assert abs(both - (3 - cos(2*t)/2)) < 1e-13
        assert both >= 2.5 - 1e-13
    assert density(0, 0) > 2.5 + 1


def drops():
    # cos(u)=(1-x^2)/(1+x^2), sin(u)=2x/(1+x^2).
    def angle(x):
        return (1-x*x)/(1+x*x), 2*x/(1+x*x)
    def kernel(z, x):
        c, _ = angle(x)
        return 2*(c-z)/(1-2*z*c+z*z)
    def drop(z, x):
        c, _ = angle(x)
        return 2*(1+z)*(1-c)/((1-z)*((1-z)**2+2*z*(1-c)))
    for i, j, k in product(range(1, 8), range(7), range(1, 9)):
        d = F(1, 2**i)
        r = d/2**j
        z = 1-d*k/4
        for x in (d, r):
            assert drop(z, x) == kernel(z, F(0)) - kernel(z, x)
        assert drop(z, r) <= 80*(r/d)**2*drop(z, d)
        c, s = angle(r)
        slope = 2*(1-z*z)*s/((1-z)**2+2*z*(1-c))**2
        assert slope*d <= 200*drop(z, d)
    # Remove the cone trigger. Both ratios can diverge.
    d, r = F(1, 4), F(1, 1024)
    z = 1-r
    assert drop(z, r) > 1000*(r/d)**2*drop(z, d)
    c, s = angle(r)
    slope = 2*(1-z*z)*s/((1-z)**2+2*z*(1-c))**2
    assert slope*d > 10*drop(z, d)


def sphere():
    # S^3 radial quadrature. Longitudinal variance alone decays too fast.
    for k in (0., 2., 12., 100., 1000.):
        wt = mom = sq = tr = 0.
        for i in range(2000):
            theta = pi*(i+0.5)/2000
            d = 1-cos(theta)
            a = sin(theta)**2 * exp(-k*d).real
            wt += a
            mom += d*a
            sq += d*d*a
            tr += a*sin(theta)**2
        longitudinal = sq/wt - (mom/wt)**2
        transverse = tr/(3*wt)
        assert 0.1 < (1+k)**2*longitudinal < 4
        assert 0.1 < (1+k)*transverse < 2
        assert longitudinal >= 0.1*(3*transverse)/(1+k)
    assert (1+k)*longitudinal < 0.01


if __name__ == "__main__":
    face_vertex_test()
    alias_test()
    drops()
    sphere()
    print("CC243 faces, overlap, two branches, cone drops and radial variances passed")



def scalar_reduction_test():
    """CC243 extension. Fourier masks, time reflection and a lost phase."""
    from cmath import exp
    from itertools import combinations
    from math import pi, prod, sin

    faces = tuple(combinations(range(4), 2))
    # Include both one-plane and two-plane zeros without inverting M.
    samples = ((0., 0., 0., 0.), (pi, 0., 0., 0.),
               (0.85, -0.2, 1.31, -1.82), (pi, pi, 1., 0.))

    def split(q, w):
        # Independently construct the face average from the four offsets.
        z = tuple(-1 if abs(t) == pi else exp(1j*t) for t in q)
        m = []
        for a in faces:
            i, j = sorted(set(range(4)) - set(a))
            m.append((1 + z[i] + z[j] + z[i]*z[j])/4)
        d = prod(m)
        b = [d.conjugate()*prod(m[:i]+m[i+1:])*v for i, v in enumerate(w)]
        mean = sum(b)/6
        scalar = [a*mean for a in m]
        traceless = [a*(v-mean) for a,v in zip(m,b)]
        # Each axis occurs in three complementary masks.
        hp = 1 - prod((1 - sin(t/2)**2)**3 for t in q)
        high = [hp*v for v in w]
        assert abs(sum(v-mean for v in b)) < 1.e-12
        for i in range(6):
            assert abs(scalar[i]+traceless[i]+high[i]-w[i]) < 1.e-12
        return scalar, traceless, high

    w = [complex(i-2, i % 2) for i in range(6)]
    for q in samples:
        parts = split(q, w)
        rev = (-q[0], *q[1:])

        def reflect(coeff):
            return [v*exp(-1j*q[0]*(0 in a)) for v,a in zip(coeff, faces)]

        for actual, original in zip(split(q, reflect(w)), split(rev, w)):
            assert max(abs(v-u) for v,u in zip(actual, reflect(original))) < 1.e-12
        if not any(q):
            assert all(abs(v-sum(w)/6) < 1.e-12 for v in parts[0])
            assert not any(parts[2])
        if pi in q:
            assert all(abs(v) < 1.e-12 for v in parts[0]+parts[1])

    for u in (0.1, 0.01, 0.001):
        # det M=( (1+exp(iu))/2 )^3 on this axis.
        _, _, high = split((u, 0., 0., 0.), [1]*6)
        assert 0.74 < high[0]/(u*u) < 0.751
        # Without the conjugate determinant the residual can have order u.
        wrong = 1 - ((1+exp(1j*u))/2)**3
        assert abs(wrong)/u > 1.45
    print("CC243 scalar split, mask zeros, reflection and phase control passed")


if __name__ == "__main__":
    scalar_reduction_test()
