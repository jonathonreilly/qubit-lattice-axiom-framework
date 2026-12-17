"""VH45 exact finite tests and explicitly labelled numerical controls."""
import math
from fractions import Fraction as F
from itertools import product
import sympy as sp

x = sp.Symbol("x")
for j, p in ((2, 27-16*x), (3, 32*x**2-80*x+71)):
    d = j*j + (j+1)**2
    t = (-1)**j*(sp.chebyshevt(j,x)-sp.chebyshevt(j+1,x))
    assert sp.expand(d*(1-(1-x)**2/4)-2+t-(x+1)**2*p/4) == 0
    assert sp.diff(p,x).subs(x,1) < 0 and p.subs(x,1)>0
    assert (t.subs(x,-1)==2 and (-t).subs(x,-1)!=2)
    count=0
    for n in range(14,32,2):
        for m in (2,4):
            if n < (2*j+1)*m:
                continue
            for ell in range(1,j*m-m//2+1):
                for y in (F(0),F(1,9),F(2,3),F(1)):
                    def pair(k):
                        return y**(k*m-ell)+y**(n-k*m-ell)
                    c=pair(j)-pair(j+1)
                    assert c==y**(j*m-ell)*(1-y**m)*(1-y**(n-(2*j+1)*m))
                    assert c>=0 and 27*c*c<=4
                    count+=1
    print("axis",j,"ordered-pair checks", count)
d=2/(3*math.sqrt(3))
kappa=lambda j:1-(2-d)/(j**2+(j+1)**2)
M=(2/9)**2*kappa(3)*kappa(2)**2
a0=(1+1/math.pi)/6
M0=a0*a0*kappa(3)*kappa(2)**2
assert M0<M<1/16
print("numerical reserve",round(M0,9),round(M,9),round(1-M0/M,9))

# Hidden sign X at the cut. Letters are private-coin reads of X.
# Later Y crosses a binary transfer whose second eigenvalue is r.
r=F(7,10)
rho=F(1,4)
bits=(-1,1)
def law(word,y=None):
    return sum((F(1,2) if y is None else (1+r*y*t)/4)*
               math.prod((1+rho*t*a)/2 for a in word) for t in bits)
N=6
D=I=0.
cost1=cost2=F()
for word in product(bits,repeat=N):
    p=law(word)
    D+=float(p)*math.log(float(p*2**N))
    for y in bits:
        a=law(word,y)
        I+=float(a)*math.log(float(2*a/p))
for k in range(N):
    out={y:F() for y in bits}
    for w in product(bits,repeat=k):
        post=2*law(w+(1,))/law(w)-1
        cost1+=law(w)*post**2
        for y in bits:
            out[y]+=2*law(w,y)*post
    cost2+=sum((rho*r*y-out[y])**2/2 for y in bits)
assert 0<float(cost1)<2*D and 0<float(cost2)<2*I<2*math.log(float(1+r*r))
assert N*float((rho*r)**2)>2*I   # dropping own-history prediction
print("numerical prediction/innovation",round(float(cost1),9),round(float(cost2),9))
for L in (100,10**4,10**6):
    delay=16*math.log(L)
    def ret(t):
        return (1-L**-8)*math.exp(-t)+L**-8*math.exp(-t/L)
    assert ret(1)<.38 and ret(delay+1)/ret(delay)>.98
    E=.1
    charged=(ret(delay+1)-math.exp(-E)*ret(delay))/(1-math.exp(-E))
    assert 0<charged<=L**-8
L=10**8
T=12*math.log(L)
j=int(L/(12*T))
assert T*2*math.pi*math.sqrt(3)*j/L<1 and j**3>L**2*.001
upper=math.exp(-T/2)*(1+2/math.expm1(math.pi*T/L))**3/(1-math.exp(-T))
assert upper<1
print("numerical delayed takeover, massive and zero-oscillator-removed controls OK")
