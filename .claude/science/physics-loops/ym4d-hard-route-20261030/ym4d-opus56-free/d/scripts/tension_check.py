# expected 12-string tension at large beta_12 = y: -log(I_2(y)/I_1(y)) against 3/(2y) and 3/(8y)
from math import factorial, log, exp, sqrt, pi, cos, sin
def ive(nu,y,n=20000):
    # exp(-y) I_nu(y) = (1/pi) int_0^pi exp(y(cos t -1)) cos(nu t) dt  (integer nu), Simpson
    h=pi/n; s=0.0
    for i in range(n+1):
        t=i*h; w=1 if i in (0,n) else (4 if i%2 else 2)
        s+=w*exp(y*(cos(t)-1))*cos(nu*t)
    return s*h/3/pi
for y in (5,20,100,1000):
    r=ive(2,y)/ive(1,y)
    print(y, -log(r), 3/(2*y), 3/(8*y))
