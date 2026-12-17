"""Finite checks for PX51. No sampled lattice data."""
from itertools import product
from fractions import Fraction as Q
from math import comb, factorial, exp, pi, cos, sinh

# Units here are fractions of grid pitch. A point denotes a link endpoint.
def reflect(point, axis, offset, diagonal=True):
    p = list(point)
    if diagonal:
        p[0], p[axis] = -offset-p[axis], -offset-p[0]
    else:
        p[axis] = -2*offset-p[axis]
    return tuple(p)


def placements(offsets, diagonal=True):
    # Extreme displacements suffice for these affine tests.
    w, d = Q(1, 2**17), Q(1, 2**16)
    arrays = []
    for x, y, z in product((-2, -1, 0, 1, 2), repeat=3):
        if (x, y, z) > (0, 0, 0):
            continue
        group = next((i for i, v in enumerate((x, y, z), 1) if v), 4)
        for signs in product((-w, w), repeat=3):
            u = tuple(v+t for v, t in zip((x,y,z), signs))
            for t in ((-w, 0) if group < 4 else (-d, w+d)):
                arrays.append((group, (), (t,)+u))
    margins = []
    for axis, offset in enumerate(offsets, 1):
        new = []
        gaps = []
        for group, image, point in arrays:
            level = point[axis]+offset+(point[0] if diagonal else 0)
            gaps.append(-level if group == axis else level)
            if group > axis:
                new.extend([(group, image, point),
                            (group, image+(axis,), reflect(point, axis, offset, diagonal))])
        arrays = new
        margins.append(min(gaps))
    assert {g for g, _, _ in arrays} == {4}
    assert len(set(image for _, image, _ in arrays)) == 8
    return margins, -max(p[0] for _, image, p in arrays if image)


def main():
    offsets = (Q(1,8), Q(1,4), Q(1,2))
    margins, gap = placements(offsets)
    assert min(margins)>Q(1,10) and gap>Q(1,16)
    assert min(placements(tuple(reversed(offsets)))[0]) < 0
    assert placements(offsets, False)[1] <= 0
    print("three signed cut margins", *margins, "seven-image gap", gap)
    print("reversed cuts and purely spatial cuts rejected")

    # A unit-l1 annihilator. Moving the reflected copy along with the
    # original inside one signed sum would consume the wrong cancellation.
    for k in (1, 2, 4, 8):
        a = [Q((-1)**i*comb(k,i), 2**k) for i in range(k+1)]
        z = [Q(2*i-k, k*4096) for i in range(k+1)]
        assert sum(map(abs,a)) == 1
        assert all(sum(u*v**j for u,v in zip(a,z)) == 0 for j in range(k))
        assert abs(sum(u*v**k for u,v in zip(a,z))) == Q(factorial(k),(4096*k)**k)
        cost = abs(sum(u/(1-v) for u,v in zip(a,z)))
        assert cost < Q(2,4096**k)
    print("signed Taylor tests through degree", k)

    # Exact expansion with the first set of signs kept as a single group.
    choices = list(product((-1,1), repeat=3))
    for x in (-1,1):
        def p(v):
            y,z,w = v
            return Q(1 if x*y + z + y*w >= 1 else -1)
        def monomial(b,v):
            return v[0]**b[0]*v[1]**b[1]*v[2]**b[2]
        coeff = {b:sum(p(v)*monomial(b,v) for v in choices)/8
                 for b in product((0,1),repeat=3)}
        assert max(map(abs,coeff.values())) <= 1
        for v in choices:
            assert sum(c*monomial(b,v) for b,c in coeff.items()) == p(v)
    print("same-plane Walsh expansion retains earlier-plane dependence")

    # In units W=1, k(t)=e^{-t²/2}e^{iEt} / sqrt(2pi) is a rounded
    # Gaussian filter. The horizontal shift needs the exterior 2W.
    E, W, h = 4., 1., 2.
    import cmath
    def vertical(y, step):
        return sum(cmath.exp(-.5*(i*step+1j*y)**2+1j*E*(i*step+1j*y))
                   *cmath.exp(1j*h*i*step) for i in range(-1200,1201))*step/(2*pi)**.5
    value = vertical(2*W, .01)
    expected = exp(2*W*h-(E+h)**2/2)
    assert abs(value-expected)<1.e-12 and abs(value-vertical(W,.01))>1.e-7
    print("negative frequency with combined shift %.10g" % value.real)
    # Propagation from a real segment. This is a finite algebra control.
    for r in (16, 64, 256, 1024):
        hh = cos(pi/4)*sinh(pi/r)/sinh(pi*(2+1/r))
        assert .005 < hh*r < .009
    print("side barrier, r times lower value %.8f" % (hh*r,))


if __name__ == "__main__":
    main()
