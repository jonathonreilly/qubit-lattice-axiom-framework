"""AT251b. Tetrahedral potential using the CC249 elimination convention."""
from itertools import combinations, product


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
    tet=((1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1))
    h={}
    for x in sorted(set(x if sum(x)%2==0 else plus(x,i) for x,i in edges)):
        state=(state*48271)%2147483647
        h[x]=state%prime
    A={}
    for x,i in edges:
        y = x if sum(x)%2==0 else plus(x,i)
        v=[]
        for c in range(3):
            u = tet[i][c]*(-1)**(sum(x)%2)*h[y]
            for j in range(4):
                u *= tet[j][(c+1)%3]**(y[j]%2)
            v.append(u)
        A[x,i]=v
    pivots={}
    det=1
    for face in faces:
        edges=boundary(*face)
        g=[sum(A[e][c]*s for e,s in edges) for c in range(3)]
        corners=set(x if sum(x)%2==0 else plus(x,i) for (x,i),sgn in edges)
        assert len(corners)==2 and sum(t*t for t in g)==8*sum(h[x]**2 for x in corners)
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

def vertex_test():
    # One cell contributes four faces of each orientation with equal shares.
    orients = list(combinations(range(4),2))
    q = dict(zip(orients,[3,-5,2,11,-18,7]))
    assert sum(q.values()) == 0
    def sums(v):
        inc = {x:0 for x in product(range(2),repeat=4)}
        for i,j in orients:
            for p in inc:
                if p[i] or p[j]:
                    continue
                for di,dj in product(range(2),repeat=2):
                    inc[plus(plus(p,i,di),j,dj)] += v[i,j]
        return inc
    assert all(v==0 for v in sums(q).values())
    q[(0,1)] += 1
    assert all(v!=0 for v in sums(q).values())

def rotations():
    t=((1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1))
    for i,j in combinations(range(4),2):
        v=[a-b for a,b in zip(t[i],t[j])]
        def pairing(k):
            return sum(a*a*t[i][(c+k)%3]*t[j][(c+k)%3] for c,a in enumerate(v))
        assert pairing(1)==0 and pairing(0)!=0

if __name__=='__main__':
    rotations()
    vertex_test()
    patch=certificate((2,2,2,3))
    assert patch==(288,276,276,769)
    small=certificate((2,)*4)
    assert small[2]==189
    assert certificate((2,2,2,3),2)[2]<276
    print('Tetrahedral null and vertex checks passed. Patch',patch,'smaller',small)
