"""PL34. Exact finite controls, without a Wilson sampling interpretation."""

from fractions import Fraction as F


def covariance(a, B, u):
    # Independent formula from the score pairing and the slice spectral value.
    z = u*u
    ss = B/(1-a*z)
    mixed = B*(1-a)*u/(1-a*z)
    ff = F(1, 2) - B*(1-a)*(1-z)/(1-a*z)
    return ff, mixed, ss


def cases():
    for r in (F(1, 9), F(1, 3), F(4, 5), F(99, 100)):
        t, q, g = r*r, (1-r)**2/r, r/(1-r*r)
        a = 4*t/(1+t)**2
        B = (2+q)*g/2
        # Independent Wick covariance of F at lags 0,1 by its two variables.
        J = ((F(2+q, 4), F(-1, 2)), (F(-1, 2), F(2+q, 4)))
        def wick(l):
            return 2*g*g*sum(J[i][j]*J[k][m]*r**(abs(i-l-k)+abs(j-l-m))
                             for i in range(2) for j in range(2)
                             for k in range(2) for m in range(2))
        assert wick(2) == t * wick(1)
        assert wick(0) + 2*wick(1)/(1-t) == F(1, 2)
        assert wick(1) == B*(1-t)**3/(4*(1+t))
        for n in (2, 16, 128, 1024):
            s = 1-(1-t)/n
            ap = 4*s/(1+s)**2
            sig = B*(1+s)/(1-s)
            d = 1-ap
            noise = F(1, 2)-B*d
            cut = sig*(d*(1+s)/2)**2
            assert 0 < cut == B*(1-t)**3/(4*n**3*(1+s))
            assert 0 < noise and sig*(1-s)/(1+s) == B
            assert (1/s-s)*sig == 4*B/ap < 4*B/a
            assert (q/(q+2))**2*sig <= 2*n*q/(2*(q+4))
            for u in (F(0), F(1, 1000), F(1, 3), F(2, 3), F(99, 100), F(1)):
                z = u*u
                old = covariance(a, B, u)
                ff, h, bb = covariance(ap, B, u)
                # Direct AR covariance and symmetric moving average plus noise.
                ar = sig*(1-s*s)/(1-2*s*(2*z-1)+s*s)
                assert (ff, h, bb) == (noise+z*d*d*ar, u*d*ar, ar)
                assert ff*bb > h*h
                assert u*ff+(1-z)*h == u/2
                assert u*h+(1-z)*bb == B
                delta = B*(ap-a)/((1-a*z)*(1-ap*z))
                x, y, w = ff-old[0], h-old[1], bb-old[2]
                assert x == delta*(1-z)**2 and w == delta*z
                assert y == -delta*u*(1-z) and x*w == y*y
                if 0 < u < 1:
                    # Retaining a falsely larger mixed defect breaks positivity.
                    assert x*w < (F(101, 100)*y)**2
    print("Wick contact, exact AR replacement and preserved alternating score")
    print("rank-one excess at every tested frequency, larger mixed defect fails")
    print("bounded hard moment, local comparison cost and cubic cut suppression")


if __name__ == "__main__":
    cases()
