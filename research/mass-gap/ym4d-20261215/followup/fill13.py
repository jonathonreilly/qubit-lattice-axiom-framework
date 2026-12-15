"""Finite diagnostics for fill13.md. Standard library only."""
from fractions import Fraction as Q
from itertools import product


def costs(e):
    r, l = Q(5,4), Q(3,2)+e
    d = r-l
    return {
        "outer residual":2+12*(1-r),
        "original quadratic":3-2*l,
        "local":1-l,
        "interior":3+r-3*l,
        "terminal":3-l+13*d,
        "filling error and same-color":4-2*l-r,
        "new residual":4-l-2*r,
        "new cube and earlier derivative":4-3*l,
        "new terminal":4-l-r+14*d,
        "local packet":2-l-r,
        "local smooth":4-l-4*r,
        "frame packet":max(4-r,3)-2*l,
        "frame smooth":2-2*l,
    }


def pieces(rect, box, counts):
    i,j,t = box
    a,b,c,d = rect
    if a>=i+t or b>=j+t or c<=i or d<=j:
        return set()
    counts[t]=counts.get(t,0)+1
    if a<=i and b<=j and i+t<=c and j+t<=d:
        return set(product(range(i,i+t),range(j,j+t)))
    h=t//2
    assert h
    total=set()
    for x,y in product((0,h),repeat=2):
        part=pieces(rect,(i+x,j+y,h),counts)
        assert total.isdisjoint(part)
        total |= part
    return total


def descendants():
    side=8
    sums={}
    paths={}
    vals={z:sum((i+1)*a for i,a in enumerate(z))%9-4
          for z in product(range(side),repeat=4)}
    t=side
    while t>1:
        t//=2
        for v in product(range(0,side,t),repeat=4):
            cell=list(product(*(range(x,x+t) for x in v)))
            mass=sum(vals[z] for z in cell)
            p=[(x//(2*t))*(2*t) for x in v]
            for i in range(4):
                while p[i]<v[i]:
                    edge=(tuple(p),i)
                    sums[edge]=sums.get(edge,0)+mass
                    for z in cell:
                        assert edge not in paths.setdefault(z,[])
                        paths[z].append(edge)
                    p[i]+=1
    direct={}
    for z,edges in paths.items():
        p=[0]*4
        for edge in edges:
            assert edge[0]==tuple(p)
            p[edge[1]]+=1
            direct[edge]=direct.get(edge,0)+vals[z]
        assert tuple(p)==z
    assert direct==sums


if __name__=="__main__":
    for e in (Q(0), Q(1,14)):
        assert max(costs(e).values()) <= -e
    assert 3-Q(3,2)-Q(5,4)>0  # old one-residual bound
    assert 4-3>0  # packet frame without signed summation
    for rect in product(range(9),repeat=4):
        a,b,c,d=rect
        if a>=c or b>=d:
            continue
        counts={}
        q=pieces(rect,(0,0,8),counts)
        assert q==set(product(range(a,c),range(b,d)))
        assert all(n<=32*8//t for t,n in counts.items())
    descendants()
    print("powers, two failed bounds, 1296 rectangles and descendant sums passed")
