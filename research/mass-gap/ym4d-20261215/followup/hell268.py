"""Finite algebraic controls for HL268. No Wilson estimates by simulation."""
from fractions import Fraction as F
from itertools import product
from math import prod, sqrt, cosh, pi

lower = prod(1-F(1, 2**j) for j in range(1, 11)) * (1-F(1, 1024))
assert 1/lower < F(347,100)
bits = list(product((0,1), repeat=3))
N = len(bits)
for t in [F(0), F(1,8), F(3,4), F(1)]:
    K = {(x,y): (1+t*(-1)**(sum(x)+sum(y)))/N for x in bits for y in bits}
    Z = sum(k*k for k in K.values())
    assert Z == 1+t*t
    assert all(sum(K[x,y] for y in bits)==1 for x in bits)
    P = {k: v*v/Z for k,v in K.items()}
    def mass(h,y):
        return sum(P[x,y] for x in bits if x[:len(h)]==h)
    B = []
    for i in range(3):
        d = 0
        for y in bits:
            for h in product((0,1), repeat=i):
                w = mass(h,y)
                assert w == F(1, N*2**i)
                d += w*(1-sum(sqrt(mass(h+(b,),y)/(2*w)) for b in [0,1]))
        B.append(d)
    assert max(map(abs,B[:2])) < 1e-13
    assert abs(B[2]-(1-1/sqrt(Z))) < 1e-13
    # Negative control. Dropping histories from every bit predicts zero cost.
    assert all(sum(P[x,y] for x in bits if x[i]==0)==F(1,2*N)
               for y in bits for i in range(3))
    if t>=F(3,4):
        assert Z > F(10,9) and B[2] > 1-sqrt(.9)
    if t == F(1,8):
        assert 3.47*B[2] < 1-sqrt(.9)

# Nonidentical sequential kernels. Stop on one rare two-bit prefix.
states = list(product((0,1), repeat=4))
def prob(i,h,b,mask,stop):
    jump = stop and i>=2 and h[:2]==(1,1)
    a = F(1+(2*sum(h)+i)%4,10) if not (mask>>i & 1 or jump) else F(2+i,7)
    return a if b else 1-a
def law(mask,stop=True):
    return [prod(prob(i,x[:i],x[i],mask,stop) for i in range(4)) for x in states]
def dist(p,q):
    return sum((sqrt(x)-sqrt(y))**2 for x,y in zip(p,q))/2
hybrids = [law(i) for i in range(16)]
assert all(sum(u)==1 for u in hybrids)
p,r,q = law(0,False), hybrids[0], hybrids[-1]
delta = sum(w for x,w in zip(states,p) if x[:2]==(1,1))
assert 0 < dist(p,r) < delta
for i,j in product(range(16),repeat=2):
    if i&j==0:
        assert all(a*b==c*d for a,b,c,d in zip(hybrids[i],hybrids[j],r,hybrids[i|j]))
cost=0
for i in range(4):
    direct=0
    for h in product((0,1),repeat=i):
        if h[:2]==(1,1):
            continue
        w=sum(s for x,s in zip(states,p) if x[:i]==h)
        direct += w*dist(*[[prob(i,h,b,m,False) for b in (0,1)] for m in (0,15)])
    assert abs(direct-dist(r,hybrids[1<<i])) < 1e-13
    cost += direct
assert dist(r,q) <= 8*cost/3
assert dist(p,q) <= (sqrt(delta)+sqrt(3.47*cost))**2
z=1/cosh(pi/2)
assert 6*(1-(1-z*z)**.25/sqrt(1-z*z/4)) > 1/12 > 1-sqrt(.9)
print('HL268 prefix, static, stopped substitution and six-mode controls passed')

# Live pairs at one prefix. Charge the probability of being live once.
a = F(3,5)
v = [(F(3,5),F(4,5)),(F(0),F(1))]
mean = [sum(x)/2 for x in zip(*v)]
charge = a*(1-sqrt(sum(x*x for x in mean)))
D = sum(1-sum(x*y for x,y in zip(u,w)) for u,w in product(v,repeat=2))/4
assert D == F(1,10)
assert a*D/2 <= charge <= a*D
assert a*a*D != a*D and a*D>0
assert abs(charge-a*(1-sqrt(1-D)))<1e-14
