"""OS104. Exact checks for an uncovered remainder, repeated readings and translations."""
from fractions import Fraction as Q
from itertools import product

def geometry(n,b):
    k = n//b
    def box(v,a=None):
        if any(x>=k*b or (i != a and x%b==0) for i,x in enumerate(v)):
            return None
        return tuple(x//b for x in v)
    def plus(v,a):
        return tuple((x+int(a==i))%n for i,x in enumerate(v))
    def unique(*keys):
        assert len(set(keys)-{None})<=1
    temporal, spatial = 0, 0
    for v in product(range(n),repeat=3):
        temporal += box(v) is None
        for i in range(3):
            spatial += box(v,i) is None
            unique(box(v), box(plus(v,i)), box(v,i))
            for j in range(i):
                unique(box(v,i),box(v,j),box(plus(v,i),j),box(plus(v,j),i))
    assert temporal == n**3-k**3*(b-1)**3
    assert spatial == 3*n**3-3*k**3*b*(b-1)**2
    assert temporal*b<=6*n**3 and spatial*b<=15*n**3
    print("n b temporal spatial",n,b,temporal,spatial)

for sides in ((8,2),(9,2),(11,3),(19,4)):
    geometry(*sides)
bits=(0,1)
p=Q(1,10000)
r=Q(9,10)
law=[1-p,p]
# Each placement reveals the hidden bit on 19 of 20 offsets, else reports zero.
f=[0,Q(19,20)]
read=sum(law[i]*f[i] for i in bits)
joint = {(i,j):law[i]*(r*(i==j)+(1-r)*law[j]) for i,j in product(bits,repeat=2)}
cross=sum(w*f[i]*(1-f[j]) for (i,j),w in joint.items())
same=sum(law[i]*f[i]*(1-f[i]) for i in bits)
ase=sum(w*(f[i]-f[j])**2 for (i,j),w in joint.items())
assert 2*cross == ase+2*same and same<=cross and read>0
# The origin alone supplies unit correlation if copied, zero if fresh.
same_seed=sum(Q(1,20) for i in range(20) if i==0)
fresh_seed=sum(Q(1,400) for i,j in product(range(20),repeat=2) if i==j==0)
assert same_seed==Q(1,20) and fresh_seed==same_seed**2
print("rare mass, relative escape, relative replay error",read,cross/read,same/read)
print("OS104 exact algebra passed")
