"""RB120 finite orientation, load, and transfer checks. Standard Python 3."""
from fractions import Fraction as F
from math import exp, sqrt

one = (F(1), F(0), F(0), F(0))
def conj(x):
    return (x[0], -x[1], -x[2], -x[3])

def mul(x, y):
    a,b,c,d=x
    e,f,g,h=y
    return (a*e-b*f-c*g-d*h, a*f+b*e+c*h-d*g,
            a*g-b*h+c*e+d*f, a*h+b*g-c*f+d*e)

def dist2(x, y):
    return sum((a-b)**2 for a,b in zip(x,y))

def q(i):
    v=[F(0)]*4
    t=F(1, 10+i)
    v[0]=(1-t*t)/(1+t*t)
    v[i%3+1]=2*t/(1+t*t)
    return tuple(v)

X=Y=actual=wrong=one
linear=[F(0)]*4
cost=0
for i in range(12):
    x,y=q(2*i),q(2*i+1)
    z=mul(mul(X,mul(x,conj(y))),conj(X))
    actual=mul(z,actual)
    wrong=mul(wrong,z)
    X,Y=mul(X,x),mul(Y,y)
    assert actual==mul(X,conj(Y))
    cost+=dist2(one,z)
    for j in (1,2,3):
        linear[j]+=z[j]
    assert dist2(actual,[one[j]+linear[j] for j in range(4)]) <= ((i+1)*cost)**2
assert wrong!=actual
for b in range(1,101):
    beta=b**3
    assert b**3 <= beta
    assert F(beta,b*b)+b==2*b and b*sqrt(b/beta)<=1.0000000001
    assert sqrt(beta*b)==b*b
    for l in range(1,b+1):
        # The prefix sum counts each pair once, with total degree l-1.
        a=[(j*j+5)%11 for j in range(l)]
        assert sum(z*(sum(a[:i])) for i,z in enumerate(a))*2 <= (l-1)*sum(z*z for z in a)

# Returning law with a very rare state. Cauchy compares a one-sided
# multiplier to the two-sided positive transfer, with the actual denominator.
p=1.e-6
r=0.75
R=[[r+(1-r)*(1-p), (1-r)*sqrt(p*(1-p))],[(1-r)*sqrt(p*(1-p)), r+(1-r)*p]]
for f in [(0.,1.), (1.,0.), (sqrt(1-p),sqrt(p))]:
    w=[sum(a*b for a,b in zip(row,f)) for row in R]
    b=sum(x*y for x,y in zip(f,w))
    assert b>0.5
    M=[1.,exp(1)]
    a=R[0][0]
    d=R[1][1]*M[1]**2
    e=R[1][0]*M[1]
    op=(a+d+sqrt((a-d)**2+4*e*e))/2
    moment=sum(x*y*z for x,y,z in zip(f,w,M))/b
    assert moment**2 * b**2 <= op+1.e-12
    if f[1]==1:
        assert moment > 2*sum(t*u for t,u in zip([1-p,p],M))
print("RB120: strip orientation, nonlinear error, loads, scales, self-return denominator pass")
