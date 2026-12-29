"""Rational tests for SV276. Run python3 survival276.py."""
from fractions import Fraction as F
from itertools import product

def transition(x,y,u):
    return (1+x*y*u)/2

# Bipartite sign ring. Displays are genuine half-step variables.
# Resample the interval between x and y containing z and retain its ends.
for u,j,b in product((F(1,3),F(3,4),F(19,20)),(16,32),(1,3,5)):
    if 4*b>=j:
        continue
    signs = (-1,1)
    Z=1+u**(2*j)
    p={(x,z,y):transition(x,z,u**b)*transition(z,y,u**b)*
       transition(y,x,u**(2*j-2*b))/Z for x,z,y in product(signs,repeat=3)}
    assert sum(p.values())==1
    def mean(x,y):
        return sum(z*p[x,z,y] for z in signs)/sum(p[x,z,y] for z in signs)
    S=sum(w*z*mean(x,y) for (x,z,y),w in p.items())
    # Read the opposite display directly with two independent conditional
    # redraws, separating input arcs by an intervening half-period.
    q={(z,w):transition(z,w,u**j)*transition(w,z,u**j)/Z
       for z,w in product(signs,repeat=2)}
    C=sum(z*w*t for (z,w),t in q.items())
    assert C==2*u**j/Z and S>=C
    out=sum(v*z1*w1*(1+z*z1*S)*(1+w*w1*S)/4
            for (z,w),v in q.items() for z1,w1 in product(signs,repeat=2))
    assert out==S*C*S and out>=C**3
    assert (Z-1)**3<=out**2
    assert 0<C and 0<C**3  # Unconditional full replacement fails the bound.
# Omitting the spectral projection in (1) would in general be wrong.
# C=diag(c,d), S=C+u*ones on two mean-zero axes. Both are contractions.
c,d,u=F(2,5),F(1,5),F(1,10)
a=c*(c+u)**2+d*u*u-c**3
b=d*(d+u)**2+c*u*u-d**3
cross=u*(c*(c+u)+d*(d+u))
assert a*b<cross**2
for x,y in product(range(-4,5),repeat=2):
    if not x and not y:
        continue
    n=x*x+y*y
    gamma=(c*x*x+d*y*y)/n
    gx,gy=c*x,d*y
    sx,sy=c*gx+u*(gx+gy),d*gy+u*(gx+gy)
    assert (c*sx*sx+d*sy*sy)/n>=gamma**5
# Extensive weak-channel control. (1+x)^n-1 <= nx/(1-nx).
for l in (8,16,32,64):
    N=l*l
    ratio=F(2*l,N+1)
    assert N*ratio**2>3
    assert N*ratio**6<64*F(1,N*N)
    assert (1+F(1,N))**N>=2
print("SV276 ring, independent redraw, noncommuting matrices and weak factors passed")
