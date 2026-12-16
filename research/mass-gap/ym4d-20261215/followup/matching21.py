"""Finite algebra and exponent checks for QW21 (not proof verification)."""
from fractions import Fraction as F
from itertools import product
from math import log2, sqrt, pi, sin, cos, exp

def qadd(a,b): return tuple(x+y for x,y in zip(a,b))
def qmul(a,b):
    w,x,y,z=a; W,X,Y,Z=b
    return (w*W-x*X-y*Y-z*Z,w*X+x*W+y*Z-z*Y,w*Y-x*Z+y*W+z*X,w*Z+x*Y-y*X+z*W)
def qs(c,a):return tuple(c*x for x in a)
one=(1,0,0,0); zero=(0,0,0,0)
colors=[(0,1,0,0),(0,0,1,0),(0,0,0,1)]
# formal product jets in variables t (time) up to degree 2 and e (edge perturbation) up to degree 1
def jmul(A,B):
    out={}
    for (i,j),a in A.items():
        for (k,l),b in B.items():
            if i+k<=2 and j+l<=1:
                key=i+k,j+l
                out[key]=qadd(out.get(key,zero),qmul(a,b))
    return out
for xi in colors:
    for side in product([0,1],repeat=4): # exponential before or after the edge
        hs=(2,-5,3,1)
        for pert in range(4):
            for color in colors:
                J={(0,0):one}
                for k,(h,placement) in enumerate(zip(hs,side)):
                    E={(0,0):one,(1,0):qs(h,xi),(2,0):qs(-F(h*h,2),one)}
                    U={(0,0):one}
                    if k==pert: U[(0,1)]=color
                    J=jmul(jmul(J,E),U) if placement==0 else jmul(jmul(J,U),E)
                dot=lambda a:sum(x*y for x,y in zip(xi,a))
                assert dot(J[1,1])==0 and J[2,1][0]==0
                assert dot(J[1,0])==sum(hs)
                assert -2*J[2,0][0]==sum(hs)**2
print("Same-color first-component and second-real derivative linear edge errors vanish exactly.")

for k in range(6,25):
    S=2**k;a=S//3
    for d in [2**j for j in range(3,k+1)]:
        assert min(a%d,d-a%d)>=d/8
print("Dyadic seam-avoidance offset at every tested scale.")

# Compare shell sums against asserted exponents, independently of maximum cutoff.
for B in [8,16,32,64,128]:
    lam=2.0**B
    for Rlog in [B//4,B,2*B,4*B]:
        s1=sum(2.0**(-2*j)*min(1.,2.0**(2*(j-B))) for j in range(Rlog+1))
        s2=sum(2.0**(-2*j)*2.0**min(0,2.5*j-2*B) for j in range(Rlog+1))
        assert s1<=4*(B+1)*lam**-2 and s2<=8*lam**-1.6
print("Capped Hessian shell estimates uniform beyond the balancing scale.")
# L8 interpolation power and optimized L4 Stokes scale.
assert F(5,4)+(F(2)-F(5,4))/2==F(13,8)
assert 2*F(13,8)==F(13,4)
assert -F(3,4)/2==F(5,4)/2-1==F(-3,8)
assert 2*F(-3,8)==F(-3,4)
assert 2*F(-3,4)==F(-3,2)
print("L8 interpolation, dyadic smooth residual and separated prediction exponents.")

# One SU(2) link: Haar polar coordinates, action H=1-Re U, D_h=h xi.
# Weighted expectation E sin^(2k)theta/(2k+1) is the xi-component moment.
for beta in [0.2,1.,5.,20.]:
    N=20000
    theta=[(i+.5)*pi/N for i in range(N)]
    w=[exp(beta*(cos(t)-1))*sin(t)**2 for t in theta]
    z=sum(w)
    expectation=lambda fun:sum(a*fun(t) for a,t in zip(w,theta))/z
    EX2=beta*expectation(lambda t:sin(t)**2/3)
    EC=expectation(cos)
    assert abs(EX2-EC)<2e-12
    for h in [-2.,.3,1.1]:
        assert abs(EX2-((1-h)**2*EX2+(2*h-h*h)*EC))<2e-12
        for k in [2,3,4]:
            EX2k=beta**k*expectation(lambda t:sin(t)**(2*k)/(2*k+1))
            EXlowerC=beta**(k-1)*expectation(lambda t:sin(t)**(2*k-2)*cos(t)/(2*k-1))
            lhs=(1-h)**(2*k)*EX2k
            rhs=(1-h)**(2*k-1)*EX2k-(2*k-1)*(1-h)**(2*k-2)*(h-h*h)*EXlowerC
            assert abs(lhs-rhs)<1e-10*max(1,abs(lhs))
print("Actual one-link SU(2) Haar quadratic and even-moment Ward identities numerically checked.")
