"""Finite controls for center8. No continuum claim."""
from itertools import combinations, product
from math import exp, sqrt, gcd
from fractions import Fraction as Q

assert 24**2*((2*exp(-10000/64))**(1/6)+16/200**2)<1/3
bits=list(product((0,1),repeat=3))
for q in (3,5,7,9):
    for k in range(1,q**3):
        if gcd(k,q)>1:
            continue
        h=pow(k,-1,q**3)
        if h%2==0:
            h+=q**3
        assert h%2==1 and (h*k-1)%q**3==0
        basis=[[h]+[-(h*k-1)//(q**i) for i in (1,2,3)]]
        for i in (1,2):
            v=[q*a for a in basis[-1]]
            v[i]-=1
            basis.append(v)
        basis.append([q**3,-k*q**2,-k*q,-k])
        assert [q*v-int(i==3) for i,v in enumerate(basis[2])]==[h*v for v in basis[3]]
        for a in bits:
            def B(x,y):
                return sum(s*(x[0]*z+y[0]*w) for s,w,z in zip(a,x[1:],y[1:]))%2
            for i,j in combinations(range(4),2):
                assert B(basis[i],basis[j])==sum(a[i:j])%2
print("Odd triangular basis and electric fluxes passed")
# Translation versus an unmeasured label shift.
for k in (0,1):
    for a in range(8):
        matched=sum(((x^k)^(u^a))==(x^u) for x,u in product(range(2),range(8)))
        assert matched==16*int(k==a)
print("Perfect coarse overlap, zero fine overlap at the flip passed")
# Nonuniform label conditionals for q^3 translations.
N=27
p=[[1+((i*i+3*i*h+2*h)%11) for h in range(8)] for i in range(N)]
norm=sum(x*x for row in p for x in row)
r=[sum(x*x for x in row) for row in p]
s=[sum(row) for row in p]
coarse=[]
fine=[]
projected=[]
for k in range(N):
    overlap=[Q(sum(p[i][h]*p[(i+k)%N][h^a] for i,h in product(range(N),range(8))),norm)
             for a in range(8)]
    gross=sum(sqrt(r[i]*r[(i+k)%N]) for i in range(N))/norm
    price=Q(sum(s[i]*s[(i+k)%N] for i in range(N)),8*norm)
    assert price==sum(overlap)/8 and float(price)>=gross/8-1e-14
    fine.append(overlap[0])
    projected.append(price)
    coarse.append(gross)
assert min(fine[i]-projected[i]+1-projected[0] for i in range(N))>=0
assert sum(fine)>=sum(projected)
assert max(fine[i] for i in range(N) if i%3)>=(3*sum(projected)/N-1)/2
print("Conditional sign projections and averaging passed")

# Exact high-temperature expansion of the 3D binary gauge analogue.
# Periods skew (1,1,0), (0,3,0), (0,0,2). Straightened (3,0,0),
# (0,1,0), (0,0,2). Same 6-site volume. Short sides permitted here.
def counts(skew):
    t,n,g=(1,3,1) if skew else (3,1,0)
    sites=list(product(range(t),range(n),range(2)))
    def step(v,d):
        w=list(v)
        w[d]+=1
        b,w[0]=divmod(w[0],t)
        x,w[1]=divmod(w[1]-b*g,n)
        y,w[2]=divmod(w[2],2)
        return tuple(w),(b,x,y)
    def link(v,i):
        return 1<<(3*sites.index(v)+i)
    faces=[]
    for v in sites:
        for i,j in combinations(range(3),2):
            u,h=step(v,i)
            w,k=step(v,j)
            assert step(u,j)[0]==step(w,i)[0]
            # Cup product of temporal and spatial seam cochains
            # by the two triangular paths across the square.
            c=tuple((h[0]*step(u,j)[1][d]+k[0]*step(w,i)[1][d])%2 for d in (1,2))
            edges=link(v,i)^link(v,j)^link(u,j)^link(w,i)
            faces.append((edges,c))
    sums=[Q(0)]*4
    for mask in range(1<<len(faces)):
        chain=a=b=0
        while_mask=mask
        while while_mask:
            bit=while_mask & -while_mask
            while_mask-=bit
            edges,(h,k)=faces[bit.bit_length()-1]
            chain^=edges
            a^=h
            b^=k
        if not chain:
            sums[a+2*b]+=Q(1,2)**mask.bit_count()
    # Neutral projection selects zero temporal flux of the surface.
    return sums
L,R=counts(True),counts(False)
assert 0<L[0]<=R[0]<=sum(R)
print("3D binary gauge toy, projected skew and rectangle, tanh beta 1/2:",L[0],R[0])
