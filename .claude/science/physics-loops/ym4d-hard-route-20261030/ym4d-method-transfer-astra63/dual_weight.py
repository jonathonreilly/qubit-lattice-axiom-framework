from itertools import permutations,product
from math import comb
from collections import Counter
import sys
def canonical(s):
    def fn(x,f,q):return sum((((x>>f[t])&1)^q)<<t for t in range(3))
    return min(sum(x<<(3*i) for i,x in enumerate(sorted([fn(s>>(3*i),f,q) for i in range(3)]))) for f in permutations(range(3)) for q in [0,1])
def h(t,s):
    a=sum(2 for j in range(3) if s>>(3*j)&7 not in (0,7))
    b=sum(2 for j in range(3) if s>>j&73 not in (0,73))
    return a+b if t==0 else 9-a+b
B=2**30
bits=30*31
M=(1<<bits)-1
mask=[((1<<(bits*512))-1)//((1<<(bits*2**i))+1) for i in range(9)]
def step(v,s,i):
    x=bits*2**i
    l=v&mask[i];r=(v>>x)&mask[i]
    common=(l+r)<<30
    if (s>>i)&1:return common+((r+(l<<30))<<x)
    return (l+(r<<30))+(common<<x)
def ans(t,key):
    v=sum(B**(h(t,s)//2)<<(bits*s) for s in range(512))
    acc=0
    for s,r in key:
        z=v
        for i in range(9):z=step(z,s,i)
        out=((z*v)>>(bits*511))&M
        acc+=r*out*B**(h(t,s)//2)
    assert acc<B**31
    rep=[acc//B**i%B for i in range(31)]
    assert sum(rep)==2**27
    return rep
def Ks(n,d):
    a=[1,81-2*d]
    for k in range(1,n):
        a.append(((81-2*d)*a[k]-(82-k)*a[k-1])//(k+1))
    return a[n]
s=sorted(Counter(canonical(v) for v in range(512)).items())
print(s)
a,b=[ans(i,s) for i in [0,1]]
print(a,b)
for n in [4,6,8,10,12,14,16]:
    z=sum((Ks(n,2*i+3*t)*x*(1+2*t)) for t,l in [(0,a),(1,b)] for i,x in enumerate(l))
    print(n,z//(1<<29),z%(1<<29))
