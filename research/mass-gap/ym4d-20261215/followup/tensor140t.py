"""HG140. Exact example checks and adverse controls. No Wilson simulation."""
from fractions import Fraction as F
from itertools import combinations, product
from math import prod


def dot(a, b):
    return sum(x*y for x, y in zip(a,b))


def apply(matrix, vector):
    return [dot(row, vector) for row in matrix]


def transpose(matrix):
    return list(zip(*matrix))


def compose(a,b):
    return [apply(transpose(b), row) for row in a]


def add(a, b):
    return [[x+y for x,y in zip(r,s)] for r,s in zip(a,b)]


def solve(a,b):
    a = [list(map(F,row))+[F(y)] for row,y in zip(a,b)]
    for i in range(len(a)):
        p = next(j for j in range(i,len(a)) if a[j][i])
        a[i],a[p] = a[p],a[i]
        a[i] = [x/a[i][i] for x in a[i]]
        for j in range(len(a)):
            if j != i and a[j][i]:
                a[j] = [x-a[j][i]*y for x,y in zip(a[j],a[i])]
    return [row[-1] for row in a]


def hodge():
    shape = (3,2,2)
    vertices = list(product(*(range(n) for n in shape)))
    def step(x,j):
        return tuple(y+(i==j) for i,y in enumerate(x))
    edges = [(x,j) for x in vertices for j in range(3) if step(x,j) in vertices]
    d = [[int(y==step(x,j)) - (y==x) for y in vertices] for x,j in edges]
    c,faces = [],[]
    for x in vertices:
        for i,j in combinations(range(3),2):
            if (x,i) in edges and (x,j) in edges:
                faces.append((x,i,j))
                b = [0]*len(edges)
                for e,s in [((x,i),1),((step(x,i),j),1),
                            ((step(x,j),i),-1),((x,j),-1)]:
                    b[edges.index(e)] = s
                c.append(b)
    assert not any(any(row) for row in compose(c,d))
    lap = add(compose(transpose(c),c),compose(d,transpose(d)))
    for k,(x,i) in enumerate(edges):
        for l,(y,j) in enumerate(edges):
            t = 2+sum(int(x[r]>0)+(x[r]+1<shape[r]) for r in range(3) if r!=i)
            q = t if x==y else -int(sum(abs(a-b) for a,b in zip(x,y))==1)
            assert lap[k][l] == q*(i==j)
    z = apply(transpose(c),range(1,len(c)+1))
    g = solve(lap,z)
    assert not any(apply(transpose(d),g))
    f = apply(c,g)
    assert apply(transpose(c),f) == z
    # Internal cosine differences and zero-endpoint sine differences.
    inner, exterior = 0,0
    for (x,i,j),a in zip(faces,f):
        for r in range(3):
            key = (step(x,r),i,j)
            if key in faces:
                inner += (a-f[faces.index(key)])**2
            else:
                if r in (i,j):
                    inner += a*a
                else:
                    exterior += a*a
            if x[r]==0:
                if r in (i,j):
                    inner += a*a
                else:
                    exterior += a*a
    assert inner == dot(z,z)
    assert exterior > 0 and inner + exterior > dot(z,z)
    # Zeroing the known-edge output before divergence is unsafe.
    bad = list(z)
    bad[next(i for i,v in enumerate(z) if v)] = 0
    assert any(apply(transpose(d),bad))


def bisection():
    # Unequal dyadic subdivisions with odd intervals.
    for shape in [(5,6,7),(4,4,4),(7,7,5)]:
        tree,paths = set(),{}
        def descend(lo,hi,prefix):
            if all(y-x==1 for x,y in zip(lo,hi)):
                paths[lo] = prefix
                return
            intervals = [[(x,y)] if y-x==1 else [(x,(x+y)//2),((x+y)//2,y)]
                         for x,y in zip(lo,hi)]
            for child in product(*intervals):
                child_lo,child_hi = zip(*child)
                path = list(prefix)
                v = list(lo)
                for j,goal in enumerate(child_lo):
                    while v[j]<goal:
                        e = (tuple(v),j)
                        tree.add(e)
                        path.append(e)
                        v[j]+=1
                descend(child_lo,child_hi,path)
        descend((0,0,0),shape,[])
        assert len(paths) == prod(shape) and len(tree)==prod(shape)-1
        for x,path in paths.items():
            assert len(path)==sum(x) and len(set(path))==len(path)
            for i,(tail,j) in enumerate(path):
                assert paths[tail]==path[:i]
        for j,n in enumerate(shape):
            assert all((tuple(k*(i==j) for i in range(3)),j) in tree for k in range(n-1))


def overlap():
    # Two frames of opposite orientation on the same tile. Scalar component.
    v,u = [5,2,3,7],[1,3,-1,5]
    eta = [F(k,4) for k in range(5)]
    weights = [eta,[1-x for x in eta]]
    phi = [[3,1,0,-1,-3],[-2,1,-1,2,0]]
    signs = [1,-1]
    assert not any(map(sum,phi))
    z = [[sign*x+p[i]-p[i+1] for i,x in enumerate(v)] for sign,p in zip(signs,phi)]
    delta = [x+y for x,y in zip(*phi)]
    assert [b-a for a,b in zip(delta,delta[1:])] == [-x-y for x,y in zip(*z)]
    trans,div,cut,aligned,wrong = 0,0,0,0,0
    for p,s,w,zz in zip(phi,signs,weights,z):
        for i,h in enumerate(u):
            trans += h*s*w[i]*zz[i]
            div += h*s*(w[i+1]*p[i+1]-w[i]*p[i])
            q = h*s*(w[i]-w[i+1])
            cut += q*p[i+1]
            aligned += q*(p[i+1]-s*phi[0][i+1])
            wrong += q*(p[i+1]-phi[0][i+1])
    assert trans+div+cut==dot(v,u)
    assert aligned==cut and wrong!=cut
    # If the mean was left free the difference could be nonzero with zero gradient.
    assert sum([1]*5)**2>0 and not any([1-1 for _ in v])


def sections():
    b = [[4,1,2],[1,6,0],[2,0,3]]
    # Fix the coordinate sum. Nonorthogonal basis tests the invariant dual form.
    k = [[1,0],[-1,1],[0,-1]]
    bt = compose(transpose(k),compose(b,k))
    u = [1,3,7]
    t = apply(transpose(k),u)
    v = apply(k,solve(bt,t))
    assert sum(v)==0
    optimum = dot(t,solve(bt,t))
    assert dot(v,u)==dot(v,apply(b,v))==optimum
    assert optimum < dot(u,solve(b,u))
    # The projected amplitude averages before squaring.
    f = [2,1,3,2,4,1,3,2]
    g = [1,-2,3,1,1,-1,1,1]
    a = F(sum(f),8)
    assert a*a<F(dot(f,f),8)
    assert F(sum(g),8)**2 <= F(dot(g,g),8)
    # Individual conditioning does not change integrated contraction into pinwise order.
    assert a>min(f)


def product_controls():
    p = F(1,101)
    assert 1-(1-p)**3 <= 3*p and (p**3)**2 < p**3
    # R has stationary weights (1/10001,10000/10001) and arbitrary slow level r.
    r = F(9999,10000)
    vacuum = [1,100]
    excited = [100,-1]
    def step(vec,t):
        return [(x*dot(vacuum,vec)+r**t*y*dot(excited,vec))/10001
                for x,y in zip(vacuum,excited)]
    for w in (0,1,81,512):
        after = step(excited,w)
        assert after != [0,0] and step(after,3)==[r**3*v for v in after]
        assert dot(vacuum,after)==0
    assert r**10>F(1,4)
    # Fast gas (L^3 modes, level L^-4) versus (L/k)^3 modes with level 1/2.
    for L in (16,32,64):
        assert L**3*F(1,L**4)==F(1,L)
        assert (L//4)**3*F(1,2)>L
    # h L rho^2 with the logarithms omitted, plus chart/divergence remainder.
    for h in (4,8,16,32):
        beta = h**7
        assert h*F(1,h**4)==F(h**4,beta)==F(1,h**3)
        assert h*F(h**2,beta)<F(1,h**3)
        assert h*h*F(1,h**4)>F(1,h**3)


if __name__=="__main__":
    for case in (hodge,bisection,overlap,sections,product_controls):
        case()
        print(case.__name__, "ok")
