"""RE251 finite checks. Position law, transported frame costs and smoothing."""
from itertools import product
from fractions import Fraction as F
from math import cos, pi

def mul(x, y):
    a,b,c,d=x
    w,u,v,t=y
    return (a*w-b*u-c*v-d*t,a*u+b*w+c*t-d*v,
            a*v-b*t+c*w+d*u,a*t+b*v-c*u+d*w)
def inv(x):
    return (x[0],-x[1],-x[2],-x[3])
basis = [(1,0,0,0),(0,1,0,0),(0,0,1,0),(0,0,0,1)]
assert mul(basis[1],basis[2]) != mul(basis[2],basis[1])
for x, y, r, s in product(basis,repeat=4):
    rel = mul(inv(r),s)
    average = 0
    for q in basis:
        first = mul(r,mul(q,x))
        second = mul(s,mul(q,y))
        average += sum(a*b for a,b in zip(first,second))
    assert average == 4*rel[0]*mul(y,inv(x))[0]
for length in (1,2,3,17,123):
    for angle in (.02,.5,pi/2,pi):
        paid = length*(1-cos(angle/length))
        assert paid <= (pi/2)**2*(1-cos(angle))/length + 1e-12
        if length > 3:
            assert paid < 1-cos(angle)

# Exact smoothing of differently distributed short increments on a circle.
n = 27
def ball(x,r):
    return {(x+j)%n for j in range(-r,r+1)}
for d in (1,2,4,6):
    for original in ball(0,2*d):
        for frame in range(n):
            small = ball(frame,d)
            large = ball(frame+original,3*d)
            assert small <= large
            assert F(len(small),len(large)) >= F(1,3)
    assert not ball(0,d) <= ball(2*d,d)  # omitting displacement allowance
for r in (F(9,10),F(2,5),F(1),F(0)):
    for length in (1,2,63):
        assert 1-r**length <= length*(1-r)
print("RE251 frame, distributed cost, smoothing and displacement controls passed")

group=basis+[tuple(-t for t in x) for x in basis]
for a,b,c in product(group,repeat=3):
    s=mul(a,inv(b))
    assert 1-s[0]*c[0] <= (1-s[0])+(1-c[0])
# Two neighboring edges, shared frame, fixed root.
for z,w in product(group, repeat=2):
    targets={(mul(z,inv(b)),mul(mul(b,w),inv(c))) for b,c in product(group,repeat=2)}
    assert len(targets)==len(group)**2
print("RE251 simultaneous forest gauges passed")
