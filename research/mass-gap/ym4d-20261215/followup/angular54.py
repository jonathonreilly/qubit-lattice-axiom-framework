"""AW54. Scalar probes, no continuum simulation or interval claims."""
from math import sin, cos, pi, exp, expm1, asinh, sinh, sqrt, tan, log

def phi(y,L,u=0.):
    return 2*L*asinh(sqrt(sinh(u/(2*L))**2+sin(y/(2*L))**2))
def D(y):
    return 2*sin(2*y)**2
def bisect(fn):
    lo,hi=pi/8,pi/4
    for _ in range(65):
        mid=(lo+hi)/2
        if fn(mid)<0: lo=mid
        else: hi=mid
    return (hi+lo)/2

y=bisect(lambda s: tan(2*s)+4*expm1(-s))
d=expm1(y)/D(y)
coef=exp(y)*y**3/(12*D(y))
cu=exp(y)/(2*y*D(y))
print("y*, d*, cutoff and mass coefficients", *(round(v,8) for v in (y,d,coef,cu)))
for L in [1,2,4,8,32,128,512]:
    def first(s):
        z=s/(2*L)
        return cos(z)/sqrt(1+sin(z)**2)
    z=bisect(lambda s: tan(2*s)+4*expm1(-phi(s,L))/first(s))
    dl=expm1(phi(z,L))/D(z)
    assert y<=z and (1-exp(pi/4)*(pi/4)**2/(12*L**2))*d <= dl < d
    assert abs((d-dl)*L**2-coef) < .02/L**2
    print("L, y_L, d_L, scaled correction",L,*(round(v,8) for v in (z,dl,(d-dl)*L**2)))
    for i in range(1,1001):
        for s in [i*pi/4000,i*pi*L/1000]:
            ph=phi(s,L)
            # Check the whole principal-frequency interval. Capping t
            # in expm1 only lowers the tested deficit.
            for extra in (0., .01, .5, 2.):
                slack=1-dl*D(s)/expm1(min(500.,ph+extra))
                assert slack+1e-13 >= .01*min(1,(s-z)**2+extra)
    # A massive free mode can spoil the bound obtained by ignoring
    # the discretization error entirely at a coarse cutoff.
    if L==1:
        assert expm1(phi(z,L,.01)) / D(z)<d
for u in [.1,.01,.001]:
    w=bisect(lambda s: tan(2*s)+4*sqrt(s*s+u*u)*expm1(-sqrt(s*s+u*u))/s)
    du=expm1(sqrt(w*w+u*u))/D(w)
    assert abs((du-d)/u**2-cu)<10*u*u
print("continuum curvature and transverse localization")
for r in (1e-2,1e-3,1e-4):
    loss=0.
    deficit=0.
    # Localized massless one-particle momenta with weight dy.
    for i in range(-4,5):
        p=y+i*r/4
        for j in range(-4,5):
            for k in range(-4,5):
                energy=sqrt(p*p+(j*r/4)**2+(k*r/4)**2)
                loss+=1-exp(-energy)
                deficit+=1-exp(-energy)*(1+d*D(p))
    assert 0.1 < deficit/loss/r**2 < 10
    print("radius, relative deficit/radius^2",r, round(deficit/loss/r**2,6))
