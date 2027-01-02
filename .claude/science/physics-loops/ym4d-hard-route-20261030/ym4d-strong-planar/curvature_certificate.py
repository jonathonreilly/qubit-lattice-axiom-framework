"""Exact quadrature and covariance checks used in sections 2.2 and 2.3."""
from fractions import Fraction as F
from math import ceil, isqrt
from local_certificate import curvature_upper, guard, leaf_defect, susceptibility


def up(value, scale):
    return F(ceil(value*scale),scale)


def sqrt_upper(value):
    scale = 100000
    bound = F(isqrt(value.numerator*scale**2//value.denominator)+1,scale)
    assert bound**2 >= value
    return bound


def check():
    guard()
    b, low, small = F("0.525"),F("0.519"),F("0.515")
    defect, short = F("0.01051"),F("0.00467")
    assert leaf_defect(b) <= defect and b*b*(b+F(3,4))**2/96 <= short
    assert b+F(3,4)+b/4 <= F("1.41")
    assert F("0.007")*F(3,4)**2 >= F("0.014")*F("0.27")
    assert 1/(1+(1+b*b)/24) >= F("0.94")
    caps = [F("0.9975"),F("1.0011"),F("1.0047")]
    for n in range(1,4):
        extra = up(b*b*n*defect/(4*(1-n*defect)),100000)
        centre = susceptibility(n,defect)
        ordinary = centre*susceptibility(1,short,extra)
        bounds = [F("0.986")*centre*susceptibility(1,defect,extra),
                  F("0.986")*ordinary,(small/low)**2*ordinary]
        for k, saving in [(F("0.5"),F(0)),(F("1.41"),F("0.00658"))]:
            y0 = sqrt_upper((2+F(3,5)*k*k)/(96*(1+k*k/8)))
            r0 = sqrt_upper((F(1,8)+3*k*k/64)/(3*(1+k*k/8)))
            parts = []
            for l,u in [(F(0),F(".45")),(F(".45"),F(".75")),(F(".75"),F(1))]:
                tilt = n*defect+u*u*b*b/96
                cy,cr = y0/(1-tilt),r0/(1-tilt)
                gamma = (F(7,90)+F(1,4))/(1-tilt/4)
                inv = 1/(24+F(3,2)*(u*u+b*b))
                const = 1+gamma*n*defect-inv*small**2-saving
                lin = 16*cy*b/(48+6*(l*l+small**2))
                quad = inv-gamma*b*b/96-cr*b*(u+b)/24
                assert quad>0
                point = max(l,min(u,lin/(2*quad)))
                parts.append(const+lin*point-quad*point**2)
            bounds.append(max(parts))
            if n==1:
                print("unperturbed square-root caps at",k,":",y0*100000,r0*100000)
        assert max(bounds)<caps[n-1]
        print("five crossing columns at m =",n+1,[ceil(v*10**6) for v in bounds])
    print("curvature bounds through the top of the price interval:",
          [ceil(curvature_upper(k*b*b)*10**7) for k in (26,21,16)],"rounded defect",leaf_defect(b))


if __name__ == "__main__":
    check()
