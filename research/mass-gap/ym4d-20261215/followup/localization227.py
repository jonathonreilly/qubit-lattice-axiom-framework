"""Numerical controls on EW227. No Wilson gap assumed or tested."""
from math import cos, exp, pi, sin, sqrt

c = exp(.003)
gamma = 1/8
assert sqrt(c*gamma/2)+c*sqrt(.0022/.08)<.43
assert exp(.010)/(.9-c/2)<3
for m in (8,16,32,64,250):
    t = 1/m**2
    R = 100*m
    n = 4*R
    M = 6*R*(6*R+1)**3
    alpha = pi/(n+1)
    W = (sqrt(2/(n+1))*cos(alpha/2)/sin(alpha/2))**4
    wmax = (sqrt(2/(n+1))*cos(alpha/2))**4
    assert .08 < W**2/M
    assert .001+18*alpha**2/t < .0022
    assert wmax*(1+3*2*alpha/cos(alpha/2))/sqrt(100000) < gamma*W/M
    assert wmax*(1+3*2*alpha/sqrt(t)/cos(alpha/2))/sqrt(100000) < gamma*W/M
    assert (4/m)**2/(8+(4/m)**2)>t
    p = [0]+[sin(alpha*k) for k in range(1,n+1)]+[0]
    assert abs(sum(x*y for x,y in zip(p,p[1:]))/sum(x*x for x in p)-cos(alpha))<1e-11
print('coefficient, difference and cutoff checks')

m=64
R=100*m
N=50000*R
# Sum sin^2(k*theta) by a geometric progression, endpoints inclusive.
theta=pi/(N+1)
a=N//4
b=N+1-a
inner=((b-a+1)-cos((a+b)*theta)*sin((b-a+1)*theta)/sin(theta))/(N+1)
mu=m**(-2)
level=(mu**2+16*sin(theta/2)**2)/(8+mu**2)
assert level<1/(1000*m*m)
assert inner**4>.4>3*exp(-.001*a/R)
print('Gaussian violation',level,inner**4,3*exp(-.001*a/R))
