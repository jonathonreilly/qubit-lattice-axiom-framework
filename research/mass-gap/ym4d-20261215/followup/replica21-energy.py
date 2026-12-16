"""Finite weighted single-layer incidence and supporting-line diagnostic (not proof)."""
from collections import Counter
from itertools import combinations,product
from math import pi,sin,cos,sqrt,asin
n=5
space=tuple(product(range(n),repeat=3))
def step(x,j):return tuple((a+(i==j))%n for i,a in enumerate(x))
# label spatial faces by layer endpoint, site, directions; temporal faces by layer,site,direction
mult=Counter()
for x in space:
    for i,j in combinations(range(3),2):
        faces=[('s',sl,x,i,j) for sl in (0,1)]+[('t',0,y,k) for y,k in ((x,i),(step(x,j),i),(x,j),(step(x,i),j))]
        assert len(set(faces))==6
        mult.update(faces)
assert max(v for f,v in mult.items() if f[0]=='s')==1
assert max(v for f,v in mult.items() if f[0]=='t')==4
h=lambda x:1-cos(x)
a=1/(4*sqrt(2)); d=asin(a)
gamma=h(pi/4)+2*(h(d)-a*d)
lower=h(pi/4)-pi*pi/256
assert gamma>=lower>1/4>(6-3*sqrt(3))/4
for i in range(2001):
    t=pi*i/2000
    assert h(t)>=h(pi/4)+sin(pi/4)*(t-pi/4)-1e-14
    assert h(t)-a*t>=h(d)-a*d-1e-14
    if t<=pi/2: assert h(t)>=4*t*t/(pi*pi)-1e-14
print('REn21 single-layer spatial incidence one, temporal incidence four, global supporting tangent and strict gamma improvement: pass')
