"""CHM58. Finite geometric probes, no Wilson sampling."""
from itertools import product
from math import prod

def radius(x):
    return max(map(abs,x))

def annulus(r,L):
    R = r+4*L
    labels = {}
    for x in product(range(1-R,R), repeat=4):
        if radius(x)>r:
            j = next(k for k,v in enumerate(x) if abs(v)>r)
            labels[x] = (j,x[j]>0)
    E = boxes = 0
    for x,label in labels.items():
        for j in range(4):
            for h in (-1,1):
                y = x[:j]+(x[j]+h,)+x[j+1:]
                if y in labels:
                    if h<0:
                        continue
                    boxes += (labels[y]==label)
                else:
                    assert radius(y) in (r,R)
                E += 1
    V = len(labels)
    return E-V, boxes-V+len(set(labels.values()))

def formula(r,L):
    p,q = 2*r+1, 2*(r+4*L)-1
    kprime = 0
    for j in range(4):
        sides = [p]*j+[4*L-1]+[q]*(3-j)
        volume = prod(sides)
        edges = sum((s-1)*(volume//s) for s in sides)
        kprime += 2*(edges-volume+1)
    defect = 8*q**3 + 2*sum(p**j*q**(3-j) for j in range(4))-8
    return kprime+defect,kprime

for r,L in [(1,1),(2,1),(1,2)]:
    explicit = annulus(r,L)
    assert explicit == formula(r,L)
    print('thin model count',r,L,explicit)
for r,L in [(100,1),(1000,1),(1000,10),(10**9,10**7)]:
    k,kprime = formula(r,L)
    assert 0 <= k-kprime <= 16*(2*(r+4*L)-1)**3 <= 145*r**3
    print('count in range',r,L,'defect/r^3',round((k-kprime)/r**3,6))

# Quaternion left-orbit comparison. A single left rotation must
# compare all coefficients, including the noncommuting i,j ones.
def mul(a,b):
    w,x,y,z=a
    p,q,r,s=b
    return (w*p-x*q-y*r-z*s, w*q+x*p+y*s-z*r,
            w*r+y*p+z*q-x*s, w*s+z*p+x*r-y*q)

def adjoint(a):
    return (a[0],-a[1],-a[2],-a[3])

def pair(f,g):
    return tuple(map(sum, zip(*(mul(a,adjoint(b)) for a,b in zip(f,g)))))

units = [tuple(int(i==j) for j in range(4)) for i in range(4)]
f = tuple(units)
count = 0
for q in units:
    h = tuple(mul(q,z) for z in f)
    assert pair(h,f)==tuple(4*v for v in q)
    for g in product(units,repeat=4):
        assert pair(h,g)==mul(q,pair(f,g))
        count+=1
print('left multiplication identities',count)
