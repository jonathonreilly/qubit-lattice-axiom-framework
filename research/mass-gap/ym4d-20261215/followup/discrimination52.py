"""DS52. Exact finite polynomials and scalar checks. Standard library."""
from fractions import Fraction as Q
from math import exp, log, factorial, floor, pi, sqrt

def mul(a, b):
    c = [Q(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            c[i+j] += x*y
    return c

def finite(depth, multiplicity):
    a = [Q(-1)]
    for k in range(1,depth+1):
        t = 4**k
        factor = [Q(t,t-1),Q(-1,t-1)]
        for _ in range(multiplicity):
            a = mul(a,factor)
    return a

for depth in [2,4,8,12]:
    a = finite(depth,2)
    mutant = finite(depth,1)
    assert sum(a)==sum(mutant)==-1
    for k in range(1,depth+1):
        for b in (a,mutant):
            assert sum(x*4**(k*j) for j,x in enumerate(b))==0
            logmoment = sum(x*j*4**(k*j) for j,x in enumerate(b))
            assert (logmoment==0)==(b is a)
    assert sum(x*4**((depth+1)*j) for j,x in enumerate(a))!=0
    assert all(Q(1,2) < 1+x/16 < Q(3,2) for x in a)
    print("double and simple roots",depth,"exact, total variation of b",
          format(float(sum(map(abs,a))),".8f"))

# Closed-form model for the radial power at fixed direction. This is a
# diagnostic for the leading powers only, with a scalar large-energy cutoff.
def ret(t,eta,power):
    return exp(-t) + eta*factorial(power-1)/(t+1)**power
eta=1.e-30
assert ret(10,eta,16)==ret(10,0,16)
assert ret(1000,eta,16)>0
for t in (10,100,1000,1000000):
    r = ret(t,eta,16)
    print("wait, fixed increment ratio, double ratio",t,
          format(ret(t+1,eta,16)/r,".9f"),format(ret(2*t,eta,16)/r,".9g"))
assert abs(ret(t+1,eta,16)/r-1)<2e-5
assert abs(2**16*ret(2*t,eta,16)/r-1)<1.e-5
assert abs(2**16*ret(2*t,eta,14)/ret(t,eta,14)-1)>2

# Explicit lower bound from a cube of light momenta versus a geometric
# upper bound for massive logarithmic heat.
for L in (10**5,10**7,10**9):
    tau=8*log(L)
    k=floor(L/(2*pi*sqrt(3)*tau))
    assert tau*sqrt(L**(-2)+(2*pi*k/L)**2*3)<=2
    lower=(2*k+1)**3 * (-log(1-exp(-2)))
    a=exp(-tau/sqrt(2))
    b=exp(-2*pi*tau/(sqrt(6)*L))
    upper=a/(1-a)*((1+b)/(1-b))**3/(1-exp(-tau))
    assert lower>L and upper<1
    print("side, massive upper, light lower",L,
          format(upper,".6g"),format(lower,".6g"))

# Finite-mesh transfer energy inequalities and covariance normalization.
from math import asinh, sinh, sin, cosh
for a in (1., .5, .125, 1/128):
    for mass in (1/1000,1.,1/a):
        for ratio in (0., .125, .5, 1.):
            p=pi*ratio/a
            omega=sqrt(mass**2+12*sin(a*p/2)**2/a**2)
            e=2*asinh(a*omega/2)/a
            assert e >= (mass+sqrt(3)*p)*4/(pi*sqrt(34))
            assert e<=sqrt(mass**2+3*p*p)+1e-12
            v=a/(2*sinh(a*e))
            assert abs(2*(cosh(a*e)-exp(-a*e))*v/a - 1)<1.e-9
print("finite lattice dispersion and source normalization pass")

# CR52 Gaussian exact finite factors, both parities. Radial sums in the
# refinement limit. Only the series identity uses exact arithmetic here.
from math import log1p
def continuum(z):
    y=exp(-z)
    return log1p(2*y/(1-y)),z*y/(1-y*y)
def exact(z,j):
    s=(j-1)//2
    r=j-s-1
    x=exp(-z/j)
    f=x**(s+1)*sqrt(2/(1+x))
    g=x**r*sqrt((1+x)/2)
    q=x**j
    assert abs(f*g-q)<1e-14
    b=(f+g)/(1+q)
    v=2*x/(1-x)*(1+q)/(1-q)
    return -.5*log1p(-b*b),j*log1p(b*b/((1-b*b)*(1+2*v)))
for z in (.1,.5,1.,3.,7.,10.):
    i,l=continuum(z)
    assert i<=2*l/z+1e-14
    for j in (1000000,1000001):
        I,L=exact(z,j)
        assert abs(I/i-1)<1e-5 and abs(L/l-1)<1e-5
print("Gaussian tilted factors, both parities pass")
for size in (1,5,100):
    I=sum(Q(4,k**4) for k in range(1,2*size,2))
    L=sum(Q(6,k**4) for k in range(1,2*size,2))
    assert I/L==Q(2,3)
for step in (.02,.005):
    I=L=0
    for j in range(round(50/step)):
        z=(j+.5)*step
        i,l=continuum(z)
        I+=i*z*z
        L+=l*z*z
    assert abs(I/L-2/3)<2e-7
    print("radial quotient at spacing",step,format(I/L,".11g"))
