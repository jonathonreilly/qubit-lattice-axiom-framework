"""CS43 finite algebraic tests, with a deliberately incorrect filter."""
from fractions import Fraction as F
from math import exp,log
def f(x):
    return x**4*(1-x)**2
u=[F(j,1200) for j in range(1201)]
assert max(f(x) for x in u)==F(16,729)
assert all(f(x)<f(y) for x,y in zip(u[:800],u[1:801]))
assert f(F(2,3))/16==F(1,729)
# The other inverse root could force an impossible lower bound on r_n.
assert f(F(1,2))==F(1,64) and F(1,2)<F(2,3)
assert F(1,2)**2*(1-F(1,2))**2 > f(F(1,2))
print("sphere-filter maximum",F(1,729),"at multiplier",F(2,3))
assert 112**3*4<178**3
for a in (F(1,4),F(1,2),F(2,3)):
    c0=2/(3*abs(log(float(a))))
    for k in range(1,11):
        c=c0*k/11
        eps=(1-1.5*c*abs(log(float(a))))
        assert 1-eps/2>1.5*c*abs(log(float(a)))
    assert 1<=1.5*1.01*c0*abs(log(float(a)))
    print("z, required q, upper coefficient (strict)",a,f(a)/16,f"{c0:.8f}")
# Model values satisfying equality on the dyadic propagation bound.
for j in range(8):
    p=2**j
    for x in [F(t,64) for t in range(1,33)]:
        upper=F(28,2048)*x**p
        assert upper<=x**p
        assert upper<x
print("dyadic comparisons",8*32)
for j in range(101,301):
    delta=F(1,j)
    eta=delta/3
    kappa=delta/5
    M=F(5,6)-kappa
    m=F(16,15)-delta
    new=(F(5,2)+eta)*m-2*M-1
    old=3*m-F(5,2)*M-1
    assert new<0<old
assert F(5,2)*F(16,15)-2*F(5,6)-1==0
print("tree-cost slack comparisons",200,"limit exponent",0)
from math import ceil
count=0
for m in (2,8,32,256,1024):
    for s in range(16,2049,8):
        w=F(s,m)
        a=F(ceil(s/(2+2*w)),s)
        alpha=1-a
        omega=(4*alpha-1)/3
        u=a/alpha
        assert (alpha*s).denominator==1
        assert 1/(2*(1+w))<=a<=F(1,2) and a*w<=1
        assert (alpha/omega-1)*w<=1
        assert 1/omega-1<=4*a
        assert 8*(1+F(1,2)/u)**3<=8/a**3
        assert 16384*8==131072 and 1/omega-1<=4*a
        count+=1
assert 12/exp(1)<5
print("variable secants and rounded periods",count)
