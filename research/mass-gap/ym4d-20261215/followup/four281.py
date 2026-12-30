"""Check OB281 optional angular bounds by explicit face incidence."""
from collections import defaultdict
from fractions import Fraction as F

def add(a,b):
    return tuple(x+y for x,y in zip(a,b))

def square(o,x,y):
    return o,add(o,x),add(add(o,x),y),add(o,y)

def record(load,faces,weight):
    boundary = set()
    for p in faces:
        load['cap',frozenset(p)] += weight
        for a,b in zip(p,p[1:]+p[:1]):
            boundary.symmetric_difference_update([frozenset([a,b])])
    assert len(boundary) == 2+2*len(faces)
    for edge in boundary:
        load['side',edge] += weight

o,x,mx = (0,0,0),(1,0,0),(-1,0,0)
dirs = [(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)]
load = defaultdict(F)
for y in dirs:
    p=square(o,x,y)
    extras=[(square(o,mx,y),F(1,8)), (square(x,x,y),F(1,8)),
            (square(y,x,y),F(5,33))]
    for z in dirs:
        if sum(a*b for a,b in zip(y,z))==0:
            extras.append((square(y,x,z),F(4,33)))
    base=1-sum(weight for _,weight in extras)
    assert base>0
    record(load,[p],base)
    for q,weight in extras:
        record(load,[p,q],weight)
assert load.pop(('side',frozenset([o,x])))==4
assert max(load.values())==1
sq=2*sum(w*w for w in load.values())
assert sq==22+F(160,33)
for a,t,v,g in [(F('.72'),F('.804'),F('.694'),F('.27288')),
                (F('.18'),F('.181'),F('.98367'),F('.01625'))]:
    assert t-t**3/6+t**5/120-t**7/5040>a
    assert v*v>=1-a*a and a*t+v-1<=g and 2>=a*F(22,7)-g
assert F('.18')**2/(2-F('.181')**2/6) <= F('.01625')
def energy(weight2):
    return F('.72')*F('3.14')-2*F('.27288')-F('.01625')*weight2
assert energy(32)>F('1.195')
assert energy(32)<F('1.278')<energy(sq)
print('squared sum',sq,'core-only bound',energy(32),'extended bound',energy(sq))

# Physical exponents and the mismatch at depth one versus linear depth.
cmin=F(11,3)/F(355,113)**2  # 22/7 would not certify the last margin
assert 7-F('20.76')*cmin<F('-.45')
assert 4-12*cmin<F('-.45')
assert 7+F('.70')-F('20.76')*cmin<0
assert 4-2*F('5.278')*cmin<F('.079')

# Exact transform on a finite sign group, noncommuting with the transfer.
# Compare the full product, the word expansion, a parity block, and end supports.
import numpy as np
from itertools import product
m=4
U=[np.eye(m)[np.arange(m)^j] for j in range(m)]
T=sum(0.25**j.bit_count()*u for j,u in enumerate(U))
A=np.diag([.3, .7, .5, .9])
T=A@T@A
T/=np.linalg.norm(T,2)
def sqrt_psd(C):
    d,V=np.linalg.eigh(C)
    d[d<1.e-13]=0
    return (V*np.sqrt(d))@V.T
T3=T@T@T
E=sqrt_psd(T3)
def chain(ops):
    out=E
    for i,X in enumerate(ops):
        if i: out=out@T
        out=out@X
    return out@E
def sign(k,i):
    return (-1)**((k&i).bit_count())
def full(k):
    return sum(sign(k,j)*U[j] for j in range(m))
def even(k):
    return (full(k)+full(k^3))/2
r=3
expected=chain([U[0]]*r)
np.testing.assert_allclose(expected,np.linalg.matrix_power(T,r+2))
np.testing.assert_allclose(E@E,T3,atol=1e-13)
mean_var=[]
for ks in product(range(2),repeat=r):
    W=[even(k) for k in ks]
    P=[w/2 for w in W]
    Y=chain(W)
    L=sqrt_psd(P[0]@T3@P[0])
    for X,Z in zip(P,P[1:]):
        L=L@X@T@Z
    L=L@sqrt_psd(P[-1]@T3@P[-1])
    np.testing.assert_allclose(np.linalg.svd(Y,compute_uv=False),
                               2**r*np.linalg.svd(L,compute_uv=False),atol=1e-11)
    mean_var.append(np.linalg.norm(Y-expected)**2)
words=list(product(range(m), repeat=r))
parity=lambda j:j.bit_count()%2
np.testing.assert_allclose(np.mean(mean_var),
    sum(np.linalg.norm(chain([U[j] for j in js]))**2 for js in words
        if any(js) and all(not parity(j) for j in js)))
ks=[0,1,2]
direct=sum(np.prod([sign(k,j) for k,j in zip(ks,js)])*chain([U[j] for j in js])
           for js in words if sum(map(parity,js))%2==0)
avg=(chain([full(k) for k in ks])+chain([full(k^3) for k in ks]))/2
np.testing.assert_allclose(avg,direct,atol=1e-12)
assert np.linalg.norm(avg-chain([even(k) for k in ks]))>1e-4
print("FP281 singular values, independent lists and parity blocks verified")
