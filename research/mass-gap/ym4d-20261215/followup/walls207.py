"""WL207 checks on exact signs and small independent conditional lists."""
from fractions import Fraction as F
from itertools import product
from math import prod,log,exp


def mul(a,b):
    r,x,y,z=a
    t,u,v,w=b
    return (r*t-x*u-y*v-z*w, r*u+x*t+y*w-z*v,
            r*v+y*t+z*u-x*w, r*w+z*t+x*v-y*u)


def face(a,b,c,d):
    return mul(mul(a,b),mul(c,d))[0]


base=[tuple(int(i==j) for i in range(4)) for j in range(4)]
q=[(F(3,5),F(4,5),0,0), (0,F(5,13),F(-12,13),0),
   (F(1,2),F(1,2),F(1,2),F(-1,2)), (0,0,F(3,5),F(-4,5))]
total=wrong=terms=0
for idx in product(range(4),repeat=4):
    c=face(*(base[j] for j in idx))
    if not c:
        continue
    terms+=1
    for sig in product([-1,1],repeat=4):
        val=2*prod(1+F(s,2)*u[j] for s,u,j in zip(sig,q,idx))
        if prod(sig)==c:
            total+=val
        wrong+=val/2
assert terms==64 and total==1024+face(*q)
assert wrong!=total
assert all(sum(F(1,8) for s in product([-1,1],repeat=4) if prod(s)==c)==1
           for c in [-1,1])

# Two blocks, two bits on each cut in each block. Retain the same hidden
# wall bit w in every local channel. A order interleaves the two blocks.
law={}
for row in product([0,1],repeat=9):
    w,*v=row
    law[row]=F(1,2)
    for j in [0,1,2,3]:
        law[row]*=F(1+j+(1 if w==v[j] else 0),3+2*j)
        law[row]*=F(4 if v[j+4]==(v[j]^w) else 1,5)
assert sum(law.values())==1
def H(ids):
    d={}
    for row,p in law.items():
        key=tuple(row[i] for i in ids)
        d[key]=d.get(key,F(0))+p
    return -sum(float(p)*log(float(p)) for p in d.values())
def mi(a,b,c=()):
    return H(c+a)+H(c+b)-H(c+a+b)-H(c)
A,C=(1,3,2,4),(5,6,7,8)
I=mi(A,C)
d=[[mi((a,),(c,),A[:i]+C[:j]) for j,c in enumerate(C)]
   for i,a in enumerate(A)]
assert abs(sum(map(sum,d))-I)<1e-12
D=((1,2,5,6),(3,4,7,8))
for idx in (0,1):
    far=sum(d[i][j] for i in range(4) for j in range(4)
            if A[i] in D[idx] and C[j] not in D[idx])
    assert far<=2*mi(*D)+1e-12
cond=sum(mi(b[:2],b[2:],(0,)) for b in D)
joint=sum(mi(b[:2],b[2:]) for b in D)
assert abs(mi(A,C,(0,))-cond)<1e-12
assert abs(I-cond)<=H((0,)) and abs(I-joint)<=mi(*D)
assert abs(cond-joint)>.01
# Stopping at k=1 already records more than the event of a positive count.
# Ignoring the no-event weight at the stopping time would give 3/4.
u=.5
post=3*exp(-3*u)/(exp(-u)+3*exp(-3*u))
assert abs(post-.75)>.1
print("WL207 wall signs, chains and stopping checks passed",round(I,9))
