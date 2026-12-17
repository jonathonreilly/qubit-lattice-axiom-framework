"""GS54. Finite numerical comparisons only."""
from math import exp, cos, pi, hypot, log, sqrt, fsum

for L in [1,2,8,32]:
    def real(q):
        den=fsum(exp(-k*k/(4*L*L)) for k in range(-20*L,20*L+1))
        return fsum(exp(-k*k/(4*L*L))*cos(k*q)
                    for k in range(-20*L,20*L+1))/den
    def dual(q):
        return fsum(exp(-L*L*(q+2*pi*h)**2) for h in range(-8,9))
    for q in [k*pi/70 for k in range(-70,71)]:
        assert abs(real(q-1/L)-dual(q-1/L)/dual(0))<1e-13
    assert abs(real(.5/L)**4-real(2/L))>.25
print("truncated Fourier pairs and held-label failure checked")
def b(u):
    a,d=.5,1
    for _ in range(65):
        y=(a+d)/2
        if y/hypot(y,u)+2*(y-1)<0: a=y
        else: d=y
    return hypot(y,u)+(y-1)**2
for j in range(1,501):
    u=1/j
    assert u*u/(1+3*u*u)-1e-14<=b(u)-.75<=u*u+1e-14
for n in [100,1000,10000,100000,1000000]:
    scaled=fsum(exp(2*sqrt(n)-j*j-n*(b(1/j)-.75)) for j in range(1,101))
    assert .01<scaled<20
    print("n and rescaled exponential sum",n,round(scaled,6))
