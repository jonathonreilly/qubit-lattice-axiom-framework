"""LC216 checks geometry, interpolation and branch cancellation, not a field construction."""
import cmath
from math import pi, sqrt, log, exp, isclose
from fractions import Fraction as Q

def radius_test():
    count = 0
    for r in (1., 2.5):
        for x in (0, .01, -.05):
            for y in (0, .07, -.10):
                z3 = x+1j*y
                rho = cmath.sqrt(r*r-z3*z3)
                for j in range(-18,19):
                    u = j*pi/17
                    for v in [-4., -.5, 0., 2.75]:
                        theta = u+1j*v
                        z1, z2 = rho*cmath.cos(theta), rho*cmath.sin(theta)
                        h1 = z1.real**2-z2.imag**2-y**2
                        h2 = z2.real**2-z1.imag**2-y**2
                        assert isclose(h1+h2, r*r-abs(z3)**2, abs_tol=1e-9)
                        assert isclose(h1, rho.real**2*cmath.cos(u).real**2-
                                       rho.imag**2*cmath.sin(u).real**2-y**2, abs_tol=1e-9)
                        assert max(h1,h2) > .48*r*r
                        count += 1
    # Coordinate cone alone can exhaust the margin on both sheets.
    theta = pi/4 + 5j
    x1,x2 = cmath.cos(theta),cmath.sin(theta)
    assert min(abs(x1.real)-abs(x2.imag),abs(x2.real)-abs(x1.imag)) < .01
    assert max(abs(x1.real)-abs(x2.imag),abs(x2.real)-abs(x1.imag)) < .01
    # At equal real components no original single-axis order reaches .9.
    assert max([1/sqrt(3)]*3)<.9<1
    return count

def interpolation():
    a,d,t0,t1,t2 = .05, 11., .5, .91, .96
    lam = .5 * log(t2/t1)/log(t2/t0)
    logD = log(a)+log(d/a)/lam
    base = t2**(1-lam)*t0**lam
    assert logD>log(d) and base>t1
    # Linear in the logarithm is attained by powers of the angle.
    for n in (1, 17, 108):
        assert abs(n*log(d)-n*((1-lam)*log(a)+lam*logD))<1.e-10
    delta, M = Q(1,100),Q(2000)
    for n in range(31):
        for k in range(31):
            x,y = M**(-n)*(delta/2)**(-k), (delta/2)**(-n)*M**(-k)
            assert min(x,y)**2 <= (M*delta/2)**(-(n+k))
    assert M*delta/2>2**2
    # A single cylinder does not give the claimed symmetric radius.
    assert (delta/2)**(-2) > (M*delta/2)**(-1)

def sheets():
    for x in [Q(0),Q(1,2),Q(3,5),Q(1)]:
        v = 1-x*x
        for y in (Q(0),Q(2,3)):
            z2_sq = v-y*y
            t = 1-z2_sq-y*y
            f = lambda z: 3+z**2*y+5*z+7*z**3+z**5
            a = 3+t*y
            b = 5+7*t+t*t
            assert f(x)==a+x*b and f(-x)==a-x*b
            assert f(x)+f(-x)==2*a
            if x:
                assert (f(x)-f(-x))/(2*x)==b
            else:
                assert b==5

if __name__=='__main__':
    n=radius_test()
    interpolation()
    sheets()
    print('LC216 finite angle tests', n, 'interpolation and both sheets passed')
