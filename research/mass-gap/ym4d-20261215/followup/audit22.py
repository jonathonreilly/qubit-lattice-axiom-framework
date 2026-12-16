from fractions import Fraction
from itertools import product
from math import prod
# Ferromagnetic two-state transfer on an even circle. Reflection t -> -t
# (mod L). I at site 2, conditioned on neighbors 1,3, is entirely positive
# time and theta I uses only 6 and its neighbors 5,7. No composition of
# stationary/non-stationary normalizations.
L=8
states=list(product((-1,1), repeat=L))
def edge(x,y):
    return 3 if x==y else 1
def weight(s):
    return prod(edge(s[i],s[(i+1)%L]) for i in range(L))
Z=sum(map(weight, states))
def E(f):
    return sum(weight(s)*f(s) for s in states)/Fraction(Z)
def predictor(s,i):
    w=[edge(s[(i-1)%L],x)*edge(x,s[(i+1)%L]) for x in (-1,1)]
    return Fraction(w[1]-w[0],sum(w))
def I(s,i):
    return s[i]-predictor(s,i)
assert E(lambda s: I(s,2)**2)>0
assert E(lambda s: I(s,2)*I(s,6))==0
assert E(lambda s: I(s,2)*s[6])==0
assert E(lambda s: predictor(s,2)*predictor(s,6))==E(lambda s: s[2]*s[6])>0
assert E(lambda s: (I(s,2)+I(s,6))**2)==2*E(lambda s: I(s,2)**2)
# Conditional mean exact for all four boundary configurations.
for l,r in product((-1,1),repeat=2):
    s=[1]*L
    s[1],s[3]=l,r
    assert sum(edge(l,x)*edge(x,r)*(x-predictor(s,2)) for x in (-1,1))==0
# Massless lattice Gaussian bridge (positive IR regulator m²): Markov precision
# diag 2+m², nearest neighbor -1. Exact rational inverse of finite circulant.
def gaussian_cov(m2):
    A=[[Fraction((2+m2) if i==j else (-1 if (i-j)%L in (1,L-1) else 0))
        for j in range(L)]+[Fraction(i==j) for j in range(L)] for i in range(L)]
    for i in range(L):
        pivot=A[i][i]
        A[i]=[u/pivot for u in A[i]]
        for j in range(L):
            if i!=j:
                a=A[j][i]
                A[j]=[x-a*y for x,y in zip(A[j],A[i])]
    return [row[L:] for row in A]
for m2 in [Fraction(1),Fraction(1,64),Fraction(1,1024)]:
    cov=gaussian_cov(m2)
    w=[Fraction(0)]*L;w[2]=1;w[1]=w[3]=-1/(2+m2)
    u=[w[(-i)%L] for i in range(L)]
    def bilinear(x,y):
        return sum(x[i]*y[j]*cov[i][j] for i in range(L) for j in range(L))
    assert bilinear(w,w)==1/(2+m2)>0
    assert bilinear(w,u)==0
    assert cov[2][6]>0
# Spherical moment-to-action conversion with Gaussian variance 1/2.
v=Fraction(1,2)
ex2=v;ex4=3*v*v
energy_mean=3*ex2/2
energy_second=5*ex4/4
assert energy_mean==Fraction(3,4)
assert energy_second-energy_mean**2==Fraction(3,8)
print("Exact normalized finite exterior predictor, reflected-null innovations and live collar state: pass")
print("Regulated Gaussian bridge ordinary variance and zero reflected norm; full correlation survives: pass")
print("Rotational one-color moment conversion yields action variance 3/8: pass")
