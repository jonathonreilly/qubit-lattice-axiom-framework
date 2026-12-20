"""Finite algebra and geometry tests for CW105. No Wilson rate estimation."""
from fractions import Fraction as F
from itertools import product
from math import prod


def occupancy():
    # Two orbit sizes in the list law, with weights from distinct atoms.
    for k, l in product(range(9), repeat=2):
        p = F(2*k+3*l, 40)
        t = 8*p - (8*p).__floor__()
        var = F(2,5)*(F(k,8)-p)**2 + F(3,5)*(F(l,8)-p)**2
        assert 64*var >= t*(1-t)
        if p < F(1,8):
            assert var >= p*(F(1,8)-p)
    print("Orbit occupancy lower holds for every pair of occupancy counts.")


def deleted_faces():
    # Two free time rows, 2 by 2 spatial torus, positive oriented edges
    # are distinct even between the same two vertices.
    def e(x,y,t,d):
        return 1 << (8*t + 4*(y%2) + 2*(x%2) + d)
    faces = []
    for x,y,t in product(range(2),repeat=3):
        faces.append(e(x,y,t,0)^e(x,y+1,t,0)^e(x,y,t,1)^e(x+1,y,t,1))
    for x,y,d in product(range(2),repeat=3):
        faces.append(e(x,y,0,d)^e(x,y,1,d))
    # Each negative face costs 1/r_i. No independence assumed.
    size = 1 << len(faces)
    r = [2+i%3 for i in range(len(faces))]
    den = [1]*size
    for a in range(1,size):
        j = a.bit_length()-1
        den[a] = den[a^(1<<j)] * r[j]
    masses = [0]*size
    for row in range(1<<16):
        f = sum(((row&p).bit_count() % 2)<<i for i,p in enumerate(faces))
        masses[f] += prod(r)//den[f]
    spectrum = sum(x>0 for x in masses)
    # Independent inclusion sum over supersets.
    for i in range(len(faces)):
        bit = 1<<i
        for a in range(size):
            if a & bit == 0:
                masses[a] += masses[a|bit]
    assert all(masses[a]*den[a] <= masses[0] for a in range(size))
    print("Deleted-face upper for", size, "subsets,", spectrum, "possible syndromes.")


def walls():
    n,b = 6,3
    sites = list(product(range(n), repeat=3))
    def spatial_edges(v,d):
        x,y,z = (8*w for w in v)
        p = (x+2, y, z+2) if d==0 else (x, y+2, z+2)
        def shift(v,k):
            return tuple(a+(i==k) for i,a in enumerate(v))
        return [(p,d),(p,2),(shift(p,2),d),(shift(p,d),2)]
    owned,vertices = {},set()
    for u,d in product(sites,range(2)):
        vv = set()
        for v,k in spatial_edges(u,d):
            owned[v,k] = u,d
            vv.add(v)
            vv.add(tuple(a+(i==k) for i,a in enumerate(v)))
        assert len(vv)==4 and vertices.isdisjoint(vv)
        vertices.update(vv)
    assert len(owned)==8*n**3
    origins=list(product(range(b),repeat=2))
    masks=[]
    for o in origins:
        mask = {a for a,(u,d) in owned.items() if u[1-d]%b == o[1-d]}
        for v,k in mask:
            assert any(i!=k and (v[i]-8*o[i])%(8*b)==0 for i in range(2))
        masks.append(mask)
        for x,y,z in sites:
            groups=set()
            for xx,yy,d in ((x,y,0),(x,y+1,0),(x,y,1),(x+1,y,1)):
                v=(xx,yy)
                if v[1-d]%b!=o[1-d]:
                    groups.add(tuple((v[i]-o[i])%n//b for i in range(2)))
            assert len(groups)<=1
    assert all(sum(a in s for s in masks)==b for a in owned)
    disjoint=sum(s.isdisjoint(t) for s,t in product(masks,repeat=2))
    assert F(disjoint,len(masks)**2)==F((b-1)**2,b*b)
    print("Active fine links",len(owned),"disjoint ordered wall pairs",disjoint,"of",len(masks)**2)


def loops():
    # Two corrections differing by dual cube boundary = vertex gradient.
    n=9
    V=list(product(range(n),repeat=3))
    def move(v,d):
        return tuple((x+(k==d))%n for k,x in enumerate(v))
    def curl(E):
        return {(v,d,h) for v in V for d,h in ((0,1),(1,2),(2,0))
                if sum(e in E for e in ((v,d),(v,h),(move(v,d),h),(move(v,h),d)))%2}
    def loops_at(E):
        return [sum(((x,y,t),0) in E for x in range(n))%2 for y,t in product(range(n),repeat=2)]
    seam={((3,y,t),0) for y,t in product(range(n),repeat=2)}
    gradients={(v,d) for v,d in product(V,range(3)) if (2,2,2) in (v,move(v,d))}
    correction={((2,2,2),0),((2,2,3),0),((7,6,6),2)}
    field=seam^correction
    assert any(curl(field)) and len(set(loops_at(field)))==2
    for fill in (correction,correction^gradients):
        assert curl(fill)==curl(field)
        assert set(loops_at(field^fill))=={1}
        assert set(loops_at(field^fill^seam))=={0}
    print("Two local fillings restore the same winding on all",n*n,"circles.")


if __name__=="__main__":
    occupancy()
    deleted_faces()
    walls()
    loops()
