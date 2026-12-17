from fractions import Fraction as R
from math import log
def phi(x):
    return (x-1)**2/(1+x)
def f(x):
    return phi(x) if x<=1 else (x-1)**2/x
def df(x):
    return 1-4/(1+x)**2 if x<=1 else 1-1/x**2
for a in range(1,101):
    for b in range(1,101):
        x,y = R(a,31),R(b,37)
        assert f(x*y)-f(x)-df(x)*x*(y-1)<=3*phi(y)
print("prefix checks",10000)
for e in [0.01,0.001,0.0001]:
    p=e**2/4
    d=1-2*e+p
    z=e-p
    I=d*log(d/(1-e)**2)+2*z*log(z/(e*(1-e)))+p*log(.25)
    D=2*(p*d-z*z)**2/(p*d+z*z)
    assert D>2*I and D<=1-(1-9*I/8)**2
    print("rare marginal, D/I",e,round(D/I,7))
