"""PM42. Finite checks of the planar estimate and the powers in the proof."""
from fractions import Fraction as F
from itertools import product


def plane():
    # A side-l square swept once in a 4d grid. Pair each point with l^2
    # points on a second square. Any sup ball has at most (2r+1)^2 hits.
    for l in (4, 8, 16, 32):
        weight = l**2
        def size(r, dim):
            return min(l, 2*r + 1)**dim
        for r in (1, 2, l//2, l):
            assert weight*size(r, 2) <= weight*(2*r+1)**2
        # The sum of k_2 over this square at a corner, by exact shells.
        energy = sum(F(weight*(2*r+1), (1+r)**2) for r in range(l))
        direct = sum(F(weight, (1+max(i,j))**2)
                     for i,j in product(range(l), repeat=2))
        assert direct == energy <= 2*weight*l.bit_length()
        # Same mass l^4 and same per-point maximum l^2, now packed in four
        # dimensions. At radius sqrt(l) the claimed plane count can fail.
        if l == 16:
            assert 4**4*weight == l**4
            assert 4**4*weight > weight*(2*4+1)**2
    print("square shell energy checked through l=32, dense 4d control rejected")


def powers(v):
    # All entries are affine or maxima of affine functions of the power v.
    # Thus the two endpoints test the whole interval, up to fixed log powers.
    T, d, S, L, u = F(4,7), F(1,7), F(2,7), F(2,7), F(1,2)
    B = max(v, 5*v/2-1)
    b = max(v/2, 2*v-1)-1
    row = [b, (v-1)/2, 3*v/2+b-1]
    div = [T+v-1, T+v/2+B-2, T+B-F(3,2), B-1, B+3*T/2-2]
    deletion = [-S/2, v-1, b, -3*v/2+2*S, S-1]
    omitted = [-d, -F(1,3), T-1, 1-2*T]
    near = [u+3*d/2+B-3*v, d-1, -3*v/2+2*d]
    cubic = [-3*v/2, -v, -1, b, -2*v]
    signed = deletion + omitted + near + cubic
    large = [2*v-1-L, 4*v-3, 2*v+L-2]
    small = [v+2*L-1, 2*v+5*L/2-2]
    real = [2*(b+1)-1]
    assert max(row) <= 0
    assert max(div+large+small+real) <= v/2
    assert max(signed) <= -F(1,7)
    assert 3*v-2+max(signed) <= v/2
    return max(row), max(div)-v/2, max(signed), max(large+small+real)-v/2


if __name__ == "__main__":
    plane()
    for v in (F(4,5), F(6,7)):
        print("v exponent", v, "row and divergence excess, signed power, merge excess",
              *powers(v))
    L = F(2,7)
    assert v+3*L-1-v/2 == F(2,7)  # old estimate, no planar improvement
    assert 3*v-2-v/2 == F(1,7)    # old absolute plane cost
    assert 4*(v+F(1,1000))-3 > (v+F(1,1000))/2
    print("older estimates exceed the endpoint budget by powers 2/7 and 1/7")

