from math import cosh,sinh,sqrt,exp,log,tanh
from fractions import Fraction as Q
for q in [Q(101,100),Q(5,4),Q(3,2)]:
    w=lambda i:(q**i-q**(-i))/2
    c=lambda i:w(i)-w(i-1)
    z=(q+1/q)/2
    for i in range(1,26):
        assert (c(i)**2+c(i+1)**2)/4==z*(z-1)*w(i)**2+(z*z-1)/2
        assert (c(i)**2+c(i+1)**2)/4>z*(z-1)*w(i)**2
print("75 rational hyperbolic weights, omission of boundary charge rejected")
for j in (10,50,200):
    m=40
    h=1/j
    k=2*cosh(h)*(cosh(h)-1)
    gamma=sqrt(28)*k/(1-k)
    n=4*m*j
    assert 2*(cosh(1/n)-1)<gamma<2*(cosh(4/j)-1)
    low=-log(1-exp(-.5))
    info=-log(tanh(.25))
    assert info>low>log(2)
    assert -log(tanh(1/n))/sinh((m*j-1)*h)**2<1e-25
    print("j, scaled threshold, soft information",j,round(gamma*j*j,6),round(info,7))
