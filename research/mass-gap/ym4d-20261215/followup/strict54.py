"""ST54. Diagnostics only, mpmath and Python 3."""
from math import exp, sin, cos, pi, hypot, sqrt, prod
from cmath import exp as cexp
from itertools import permutations, product
import mpmath as mp
mp.mp.dps = 55

# Resolve the sharp arc of the Poisson kernel on each side of the origin.
for A in [mp.mpf('.25'), mp.mpf('.90')]:
    J = int(mp.ceil(8/(1-A)))
    q = 1 - mp.exp(-J)
    kap = (1-A)*mp.log((1+q)/(1-q))/mp.pi-2
    def f(z):
        w = q*mp.exp(1j*z)
        return 2j*w/(1-w)
    # Both sides. A*b_- - b_+ is Lipschitz with constant one.
    pts = [0]+[mp.exp(-i) for i in range(J, -1, -4)]+[mp.pi]
    avg = lambda h: mp.fsum(mp.quad(lambda z: h(f(z)), [a,b])
                         for a,b in zip(pts,pts[1:]))/(2*mp.pi)
    it = avg(lambda z: -z.real)
    iu = 2*avg(lambda z: abs(z.imag))
    assert abs(it - mp.log((1+q)/(1-q))/mp.pi) < mp.mpf('1e-20')
    assert iu <= 2 and kap > 0
    print("A, log scale, kappa, mean abs(u) below 2", float(A), J,
          "%.7f" % float(kap), True)

# Project out all signed permutations except identity as in (7).
def parity(g):
    return (-1)**sum(g[i]>g[j] for i in range(3) for j in range(i+1,3))
group = [(g,t) for g in permutations(range(3))
         for t in product((-1,1),repeat=3) if parity(g)*prod(t)==1]
assert len(group)==24
E,p1,p2,h,x = 1.,.93,.20,.33,.4
def mult(i,s,z):
    return exp(-s*z*E) if i==0 else cexp(1j*s*z*[0,p1,p2][i])
def polyQ(z):
    return (z-exp(-h*E))*prod(z*z-2*cos(h*p)*z+1 for p in [p1,p2])
def polyW(z):
    return (z-cexp(-1j*x*p1))*(z*z-2*cos(x*p2)*z+1)
fixed = 0
for g,t in group:
    u = mult(g[0],t[0],-h)
    v = mult(g[1],t[1],x)
    if abs(polyQ(u)*polyW(v)) > 1e-13:
        assert (g,t) == ((0,1,2),(1,1,1))
        assert abs(polyQ(u)) >= 2*(h*E)**5
        assert abs(polyW(v)) >= 2*(2*x/pi)**3*p1*(p1**2-p2**2)
        fixed += 1
assert fixed==1
print("signed permutations, retained",len(group),fixed)

def D(y,u):
    return exp(-hypot(y,u))*(1-cos(y))
def maxD(u):
    lo,hi = pi/2,pi
    for _ in range(65):
        z = (lo+hi)/2
        if sin(z) * hypot(z,u) > z*(1-cos(z)):
            lo=z
        else:
            hi=z
    return D((lo+hi)/2,u)
old=1.
for u in [0., .01, .1, .4, 1., 3.]:
    new=maxD(u)
    assert new<old
    assert max(D(i*pi/3000,u) for i in range(30001)) <= new + 1e-13
    print("u, supremum",u,"%.9f" % new)
    old=new
assert abs(maxD(0)-exp(-pi/2))<1e-15
# Single visible mixture hides the light term, its span can recover it.
eps=1e-12
heavy, light = maxD(1),maxD(0)
assert (heavy + eps*light)/(1+eps) < .18 < light
print("heavy plus tiny light term misses saturation without linear combinations")
