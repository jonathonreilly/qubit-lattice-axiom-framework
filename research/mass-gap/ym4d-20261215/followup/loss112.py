"""Exact finite controls for FL112 and FA112, Python 3."""
from fractions import Fraction as Q
from itertools import product
from math import exp, log, cosh

n = 0
for a,b,J in product([Q(1),Q(9,10),Q(1,3),Q(1,100)],repeat=3):
    for j in [6,18,34]:
        seq = [b**(2*k-1)*a**(2*(j-k)-1) for k in range(1,j)]
        dev = [x-2*y+z for x,y,z in zip(seq,seq[1:],seq[2:])]
        assert min(dev)>=0 and sum(dev)<=seq[0]+seq[-1]
        n+=1
print("two-sided transfer differences",n)
assert Q(16)*4/17-3==Q(13,17)
assert (Q(4,5)-Q(13,17))/2==Q(3,170)
assert Q(13)*4/17-3==Q(1,17)
for V in [1,5,20]:
    # V independent binary scores, F'' >= V/cosh(1)^2 on [0,1].
    F = lambda t: V*log(cosh(t))
    c = V/cosh(1)**2
    for mesh in [[0,.25,.75,1],[0,.01,.91,1],[0,1]]:
        N = 0
        lr = 0
        for k,(a,b) in enumerate(zip(mesh,mesh[1:])):
            num = k+2
            l = F(2*b-a)+F(a)-2*F(b)
            assert l>=c*(b-a)**2/2-1e-12
            assert F((a+b)/2)-(F(a)+F(b))/2<=-c*(b-a)**2/8+1e-12
            N+=num
            lr+=log(1+(exp(l)-1)/num)
        assert lr>=c/(2*N)-1e-12
print("tilted products and affinities",9)
for i in range(9):
    gamma=Q(i,10)
    a=(1-gamma)/3
    sigma=(a+1-gamma)/2
    kappa=(gamma+1-sigma)/2
    assert gamma<kappa<1-sigma and (1+kappa)/2>kappa
    assert 1-a>gamma and 1-sigma-gamma>0
    assert 1-(1-gamma)-gamma==0
print("strict growth, outer decay and threshold controls",9)
# The two orientations of the outer density must be retained.
r = [Q(1),Q(1,2),Q(2,3)]
A = [[Q(1,8),Q(1,5),0],[0,Q(1,9),Q(1,7)],[Q(1,6),0,Q(1,10)]]
s,d,h = 80,3,9
direct = multiplier = wrong = 0
for b,a in product(range(3),repeat=2):
    v=A[b][a]
    direct+=v*v*(r[a]**h-r[b]**h)**4*r[a]**(s-2*d-4*h)
    multiplier+=v*v*(1-(r[b]/r[a])**h)**4*r[a]**(s-2*d)
    wrong+=v*v*(1-r[b]**h)**4*r[a]**(s-2*d)
assert direct==multiplier and direct!=wrong
print("periodic second difference and missing outer factor detected")
