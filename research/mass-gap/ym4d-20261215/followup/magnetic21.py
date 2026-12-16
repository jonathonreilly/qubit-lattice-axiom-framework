"""Exact small periodic cochain distance and conditional-character bounds."""
from itertools import product
from fractions import Fraction as F

def make(n):
    sites=list(product(range(n), repeat=3))
    faces=[(x,i,j) for x in sites for i in range(3) for j in range(i+1,3)]
    E=[(x,i) for x in sites for i in range(3)]
    def tr(x,i):
        return tuple((a+(k==i))%n for k,a in enumerate(x))
    cols={e:0 for e in E}
    for a,(x,i,j) in enumerate(faces):
        for e in [(x,i),(tr(x,i),j),(tr(x,j),i),(x,j)]:
            cols[e]^=1<<a
    def straight(k,b,c):
        orient=[i for i in range(3) if i!=k]
        target=[None]*3
        target[orient[0]]=b; target[orient[1]]=c
        # dual edges normal to face: x's transverse coordinates fixed
        return sum(1<<a for a,(x,i,j) in enumerate(faces)
                   if [i,j]==orient and x[i]==b and x[j]==c)
    return faces,list(cols.values()),straight

def basis(rows):
    B={}
    for z in rows:
        while z:
            i=z.bit_length()-1
            if i not in B: B[i]=z;break
            z^=B[i]
    return B

def reduce(x,B):
    for i in sorted(B,reverse=True):
        if x>>i&1:x^=B[i]
    return x

for n in (2,3,5):
    fs,cols,s=make(n); B=basis(cols)
    for k in range(3):
        reps=[s(k,i,j) for i,j in product(range(n),repeat=2)]
        assert len(set(reps))==n*n
        assert sum(x.bit_count() for x in reps)==(sum(reps)).bit_count()
        assert all(x.bit_count()==n and reduce(x^reps[0],B)==0 for x in reps)
        assert reduce(reps[0],B)!=0
        ij=[i for i in range(3) if i!=k]
        plane=sum(1<<a for a,(x,i,j) in enumerate(fs) if [i,j]==ij and x[k]==0)
        assert plane.bit_count()==n*n
        assert all((plane&c).bit_count()%2==0 for c in cols)
        assert all((plane&r).bit_count()%2==1 for r in reps)
    if n==2:
        # enumerate all characters annihilating exact changes via free coords
        free=[j for j in range(len(fs)) if j not in B]
        vals=[]
        for bits in product((0,1),repeat=len(free)):
            q=sum(b<<j for b,j in zip(bits,free))
            for j in sorted(B):
                if (q&B[j]).bit_count()%2:q^=1<<j
            assert all((q&c).bit_count()%2==0 for c in cols)
            if any((q&s(k,0,0)).bit_count()%2 for k in range(3)): vals.append(q.bit_count())
        assert min(vals)==4
print("Spatial dual line translates, exact differences, sharp plane char and n=2 exhaustive area bound: pass.")
# Conditional product noise on an area-size character, exact arithmetic.
p=[F(1,10),F(1,8),F(1,4),F(1,10)]
prod=lambda a: __import__('functools').reduce(lambda x,y:x*y,a,F(1))
prob=lambda b:prod(z if bit else 1-z for z,bit in zip(p,b))
chi=lambda b:(-1)**sum(b)
m=sum(prob(b)*chi(b) for b in product((0,1),repeat=4))
assert m==prod(1-2*z for z in p) and abs(m)<=F(4,5)**4
assert sum(prob(b)*chi((1-b[0],*b[1:])) for b in product((0,1),repeat=4))==-m
# Two independent whole copies: detecting in either cannot increase normalized contrast.
assert abs(m*m)<=F(4,5)**4
print("Exact conditional product-character attenuation and independent-copy cost: pass.")
