"""Exact finite DA33 diagnostics. No Wilson or continuum verification."""
from fractions import Fraction as F
from math import prod
import sympy as sp


def divergence():
    # Haar on the unit quaternions, with a strictly positive nonconstant tilt.
    w, x, y, z = variables = sp.symbols("w x y z", real=True)
    rotations = [(-x,w,-z,y), (-y,z,w,-x), (-z,-y,x,w)]

    def X(i, f):
        return sum(d*sp.diff(f, v) for d, v in zip(rotations[i], variables))

    def haar(f):
        out = 0
        for powers, v in sp.Poly(sp.cancel(f), variables).terms():
            if any(p%2 for p in powers):
                continue
            num = prod(prod(range(1, p, 2)) for p in powers)
            den = prod(range(4, 4+sum(powers), 2))
            out += v*sp.Rational(num, den)
        return out
    density = (2+w)**2
    assert haar(1) == 1 and haar(w*w) == sp.Rational(1,4)
    a = [x+y+z, y+2*z+w, x+w*y]
    def star(i,f):
        return -X(i,f) - X(i,density)*f/density
    lhs = haar(density*sum(star(i,f) for i,f in enumerate(a))**2)
    potential = -sp.log(density)
    hess = mixed = bracket = 0
    for i, ai in enumerate(a):
        for j, aj in enumerate(a):
            hess += ai*aj*X(i, X(j, potential))
            mixed += X(j,ai)*X(i,aj)
            bracket -= ai*(X(i,X(j,aj))-X(j,X(i,aj)))
    rhs = [haar(density*v) for v in (hess, mixed, bracket)]
    assert lhs == sum(rhs) and rhs[-1] != 0
    assert X(0,y) == -z and X(0,x) == w
    print("noncommuting adjoint identity", lhs, "bracket contribution", rhs[-1])


def powers():
    a = F(5, 8)
    assert -1+F(11,9)*a-F(7,18) == -a
    assert min(1-a/2, 1-a/4, 2-2*a) >= a
    assert min(2-a, 1+a, 4*a) >= 2*a
    assert 1-a < a
    assert 1-2*a < 0
    assert F(65,12)**9 < 2**22
    # Cancel the cross term after doubling the bound on B.
    assert [2*2+1, 2*2+F(57,2), 2*4-8] == [5,F(65,2),0]
    assert F(65,2)/6 == F(65,12) and 5 < F(65,12)
    print("mean and action covariance power", 2*a, "unmatched derivative fails")


def seams():
    # Count all one-dimensional seam positions, without a histogram in 4D.
    for r in [4,8,16,32,64,128]:
        side = 64*r
        corner = side//3
        for d in [1 << j for j in range(3,side.bit_length())]:
            assert min(corner%d,d-corner%d) >= d//8
        sites = range(corner-r,corner+r)
        sizes = [2*(i & -i) for i in sites]
        for p in (F(4,3), F(11,9), F(2)):
            assert sum(s**float(p) for s in sizes)*(2*r)**3 < 2000*r**float(3+p)
    print("offsets and seam moment counts at six scales")


if __name__ == "__main__":
    divergence()
    powers()
    seams()
