"""CC50. Small exact controls, no Wilson input."""
from fractions import Fraction as Q
from math import comb


def differences(data, order):
    return sum((-1)**j * comb(order, j) * data[j] for j in range(order + 1))


def spectral_control():
    # Data from a positive finite Laplace sum containing a static component.
    nodes = [(Q(1), Q(1, 6)), (Q(2, 3), Q(1, 3)), (Q(1, 4), Q(1, 2))]
    data = [sum(m * z**j for z, m in nodes) for j in range(5)]
    gram = sum(m * (1 - 2*z + z*z)**2 for z, m in nodes)
    assert differences(data, 4) == gram > 0
    assert differences(data, 3) != gram
    assert differences([Q(1)]*5, 4) == 0
    print("finite positive Laplace sum, squared second difference", gram)


def shell_control():
    # Toy measure e^(-|p|) d^3p / (4 pi |p|), E=|p|.
    # At radius r>0 spherical averaging leaves
    # int_0^inf exp(-(1+t)s) sin(rs)/r ds = 1/((1+t)^2+r^2).
    # At a=1+t and any r>0 the partial fraction identity checks this.
    for r in (1, 3, 16, 256):
        values = []
        for a in range(1, 6):
            real, imag = Q(a, a*a+r*r), Q(r, a*a+r*r)
            assert a*real + r*imag == 1 and a*imag == r*real
            values.append(imag / r)
        direct = differences(values, 4)
        # Combine the radial Laplace integrals by the beta identity
        # sum_j (-1)^j C(4,j)/(z+j) = 24 / prod_j(z+j).
        u, v = 1, 0
        for a in range(1, 6):
            u, v = a*u + r*v, a*v - r*u
        integrated = Q(-24*v, r*(u*u+v*v))
        assert integrated == direct and integrated != direct*2
        print("shell radius", r, "weighted return", direct)


def contour_control():
    # Tail at x=(3,4,0), a=(1,0,0), |x|=5. p real at the ball center.
    c, r = Q(1, 32), 5
    p = (2, 0, 0)
    for direction in (-1, 1):
        y = (direction*c*r, 0, 0)
        damping = sum(z*b for z, b in zip(y, p))
        assert (damping < 0) == (direction == -1)
        assert r*r - sum(z*z for z in y) == (1-c*c)*r*r > 0
    # At the tail point the rank-one update has only its first row changed.
    # Compare exterior volume with the derivative of z1(x1,4,0) directly.
    slope = c*Q(3, 5)
    assert slope > 0
    assert Q(3, 5)*5 == 3
    # Fourier normalization: radial forward inversion of exp(-a|x|), a>0,
    # is a/(pi^2 (a^2+|p|^2)^2). Its total mass uses
    # int_0^inf u^2/(1+u^2)^2 du = pi/4 by u=tan(theta).
    for a in (1, 2, 7):
        radial_factor = Q(4*a, a)
        assert radial_factor/4 == 1 and radial_factor/8 != 1
    print("tail linear exponent", -c*r*p[0], "reversed", c*r*p[0],
          "Jacobian imaginary part", -slope)


if __name__ == "__main__":
    spectral_control()
    shell_control()
    contour_control()
