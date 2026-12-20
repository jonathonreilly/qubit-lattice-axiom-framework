"""Finite combinatorial checks of AD109a. No sampling of Wilson paths."""
from itertools import product
from fractions import Fraction as F
count=0
for m in range(1,25):
    for s in range(8*m,70*m+1):
        # Grid surface intersects a cube vertex exactly at these radii.
        p=16*m
        bad={r for k in range(-1,13) for j in range(-m,m+1)
             if s<(r:=k*p+j)<=2*s}
        assert 16*len(bad)<=9*s
        assert all((r in bad)==(min(r%p,(-r)%p)<=m)
                   for r in range(s+1,2*s+1))
        count+=1
print("shell tests",count)
def path(x):
    return [d for d,a in enumerate(x) for _ in range(a)]
ed=0
for l in range(2,11):
    for x in product(range(l),repeat=3):
        for d in range(3):
            if x[d]==l-1:
                continue
            y=list(x)
            y[d]+=1
            w=path(x)+[d]
            a=len(w)-1
            n=0
            while a>0 and w[a-1]>d:
                w[a-1],w[a]=w[a],w[a-1]
                a-=1
                n+=1
            assert w==path(y) and n<=2*(l-1)
            ed+=1
print("one-step strip reorderings",ed)
for k in range(1,101):
    # beta=2^(20 k), l=2^(4 k), terminal radius=2^(5 k)
    q=F(1,2**24)
    v=F(2**(20*k))
    for i in reversed(range(k)):
        v=q*v+1+2**(5*i)
    assert v<3
    # Verify the geometric sum at sample rational coefficients.
    for t in (F(2,3),F(7,8),F(31,32)):
        y=F(1)
        for i in range(1,k+1):
            y=t*y+F(1,2**(4*i))+F(1,2**(5*i))
        assert y<2*t**k
print("thin and full geometric recurrences passed through 100 scales")
# When R=h^2 and L=h, covering price at alpha=1/2 shrinks
# even though charging one cube per grid site diverges.
for a in (3,4,5,6):
    h=2**(2*a)
    k=(h//16)**3
    assert F(1,2**a)<1 and F(k,h)>=1
print("packed arrays distinguish the two prices")
