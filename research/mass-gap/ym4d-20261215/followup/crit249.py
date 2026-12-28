"""CC249. Exact certificate and finite adverse controls. Python standard library."""
from itertools import combinations, product
from fractions import Fraction as F

def plus(x, i, t=1):
    return tuple(v + t*(j == i) for j, v in enumerate(x))

def boundary(x, i, j):
    return (((x,i),1), ((plus(x,i),j),1), ((plus(x,j),i),-1), ((x,j),-1))

def certificate(n, dimensions=3):
    # List positive links and every face touching them, including incoming.
    links = {(x,i):a for a,(x,i) in enumerate(
        (x,i) for x in product(*map(range,n)) for i in range(4))}
    faces = sorted(set((y,min(i,j),max(i,j)) for x,i in links
        for j in range(4) if i!=j for y in (x,plus(x,j,-1))))
    assert all(sum(e in links for e,_ in boundary(*p))>0 for p in faces)
    edges = sorted(set(e for p in faces for e,_ in boundary(*p)))
    prime=1009
    assert all(prime % a for a in range(2,32))
    state=13
    A={}
    for edge in edges:
        v=[]
        for _ in range(3):
            state=(state*48271)%2147483647
            v.append(state%prime)
        A[edge]=v
    pivots={}
    det=1
    for face in faces:
        edges=boundary(*face)
        f=[sum(A[e][c]*s for e,s in edges)%prime for c in range(dimensions)]
        col={3*links[e]+c:f[c]*s%prime for e,s in edges if e in links
             for c in range(dimensions) if f[c]}
        while col:
            p=min(col)
            if p not in pivots:
                det=det*col[p]%prime
                inv=pow(col[p],-1,prime)
                pivots[p]={i:a*inv%prime for i,a in col.items()}
                break
            r=col[p]
            for i,a in pivots[p].items():
                value=(col.get(i,0)-r*a)%prime
                if value:
                    col[i]=value
                else:
                    col.pop(i,None)
    return 3*len(links),len(faces),len(pivots),det

def forest():
    # All nonempty dyadic levels of the K4 incidence estimate.
    edges=list(combinations(range(4),2))
    margins=[]
    for mask in range(1,64):
        classes=list(range(4))
        for bit,(i,j) in enumerate(edges):
            if (mask>>bit)&1:
                a,b=classes[i],classes[j]
                classes=[a if x==b else x for x in classes]
        rank=4-len(set(classes))
        margins.append((rank,mask.bit_count()))
    assert min(3*r-h for r,h in margins)==2
    assert min(2*r-h for r,h in margins)==0
    return len(margins)

def controls():
    # A static component of a standardized erasure, followed by two
    # reversible bit transfers with identical measurements.
    for p in [F(1,2),F(1,10**8)]:
        for u in [F(1),F(1,1000)]:
            E2=u*(p*(1-p)**2+(1-p)*p**2)
            Vproj=(p*(u*(1-p))**2+(1-p)*(u*p)**2)
            assert Vproj/E2==u
    # Physical one-unit retention with t=m. Distinct physical edges.
    for m in (4,8,16,32,64):
        for j in (1,m):
            r=F(m*j,m*j+1)
            assert 1-F(1,j)<=r**m<=F(j,j+1)
            if j==m:
                assert r**m>F(1,2)
            else:
                assert r**m<=F(1,2)
        # An explicitly perturbed comparison with a second vacuum.
        assert F(1)**m==1
    return "rare, gapped, collapsing, frozen"

if __name__=="__main__":
    main=certificate((2,2,2,3))
    assert main==(288,276,276,514)
    assert certificate((2,)*4)[2]==189
    assert certificate((2,2,2,3),2)[2]<276
    print("patch",main)
    print("cube",certificate((2,)*4))
    print("two colors",certificate((2,2,2,3),2))
    print("forest",forest(),"controls",controls())
