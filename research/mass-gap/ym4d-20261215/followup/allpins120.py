"""AS120 rational polynomial, plaquette incidence and mixed derivative checks."""
from fractions import Fraction as Q
from math import comb
from itertools import product


def coeffs(p, q):
    return [sum(a*b for i,a in enumerate(p) for j,b in enumerate(q) if i+j == k)
            for k in range(len(p)+len(q)-1)]


A, B, D = [14,0,10,0,2], [11,8,-15,4], [4,-4,2]
delta = [4*u-v for u,v in zip(coeffs(A,D),coeffs(B,B))]
assert delta == [103,-400,538,-8,-177,88,0]
bern = []
for i in range(-2,2):
    p = [sum(Q(delta[n]*comb(n,j)*i**(n-j), 2**n) for n in range(j,6))
         for j in range(6)]
    bern.extend(sum(p[j]*Q(comb(k,j),comb(5,j)) for j in range(k+1)) for k in range(6))
assert min(bern) == Q(1687,80)
assert min(bern)/(4*26) > Q(1,5)
assert (Q(4,15)-3)/100 + Q(6,75)>0

# One spatial row. Each spatial unit square occurs once.
def add(*vs):
    return tuple(map(sum,zip(*vs)))


def mul(c,v):
    return tuple(c*x for x in v)


def dot(v,w):
    return sum(x*y for x,y in zip(v,w))


def neg(v):
    return mul(-1,v)


o = (0,0,0)
basis = [tuple(int(i==j) for j in range(3)) for i in range(3)]
sites = {o} | set(basis) | set(map(neg,basis))
Y = {frozenset((v,add(v,mul(s,e)))) for v,e,s in product(sites,basis,(-1,1))}
assert len(Y) == 36 and sum(o in e for e in Y) == 6
cost = {e:3 for e in Y}
for p in product(range(-2,3),repeat=3):
    for a in range(3):
        for b in range(a):
            v = (p,add(p,basis[a]),add(p,basis[a],basis[b]),add(p,basis[b]))
            edges = Y & {frozenset((v[i-1],v[i])) for i in range(4)}
            assert not edges or len(edges)==(4 if o in v else 2)
            charge = {e:(3 if o in e else 6) if len(edges)==4 else 2 for e in edges}
            assert sum(Q(1,x) for x in charge.values())<=1
            for e in edges:
                cost[e] += charge[e]
assert sorted(cost.values()) == [11]*6+[15]*30


def cross(v,w):
    x,y,z=v
    a,b,c=w
    return (y*c-z*b,z*a-x*c,x*b-y*a)


def quat(v,w):
    return (v[0]*w[0]-dot(v[1:],w[1:]),)+add(
        mul(v[0],w[1:]),mul(w[0],v[1:]),cross(v[1:],w[1:]))


def bar(v):
    return (v[0],)+neg(v[1:])


def num(p,x):
    return sum(y*x**k for k,y in enumerate(p))


for n,t in product(range(-8,9),(Q(1,6),Q(1,3),Q(7,6),Q(4))):
    c=Q(1-n*n,1+n*n)
    v=mul(Q(2*n,1+n*n),(Q(1,3),Q(2,3),Q(2,3)))
    x=(c,)+v
    assert dot(x,x)==1
    trace=0
    for w in basis:
        w4=(0,)+w
        dx=mul(t,add(w4,mul(-dot(w4,x),x)))
        left=add(quat(w4,bar(x)),bar(dx))[1:]
        right=add(quat(bar(w4),x),dx)[1:]
        common=neg(cross(w,v))
        diff=add(mul(c-t,w),mul(t*dot(w,v),v))
        assert left==add(common,diff) and right==add(common,neg(diff))
        trace+=dot(left,left)+dot(right,right)
    assert trace==4*(1-c*c)+4*(c-t)**2+2*c*c*(1-c*t)**2
    total=trace+10*t*t*(1+c*c)-15*t*(1-c*c)-4*(c-t)
    assert total==num(A,c)*t*t-num(B,c)*t+num(D,c)
    assert total>Q(1,5)

# Dropping the outer pins loses the positive certificate near c=t=1/2.
c=t=Q(1,2)
assert 4*(1-c*c)+2*c*c*(1-c*t)**2 < 15*t*(1-c*c)
print("AS120 polynomial, 72 spatial edges, Hessian costs and mixed derivatives pass")
