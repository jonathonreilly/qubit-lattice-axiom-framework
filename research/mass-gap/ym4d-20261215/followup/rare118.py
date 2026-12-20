"""Finite controls only for RC118. Python 3 standard library."""
from fractions import Fraction as F
from itertools import product, combinations
from collections import defaultdict
from math import prod

def couplings():
    # Horizontal chart and pin optimizations, keeping the two powers of J.
    b, j = F(1, 4), F(-1, 2)
    err = (-b, 1-j)
    strip = ((1-err[0])/4, -err[1]/4)
    w = tuple(x+y for x, y in zip(err, strip))
    assert w == (1-3*strip[0], -3*strip[1]) == (F(1,16), F(9,8))
    cutoff = (3/(1-w[0]), w[1]/(1-w[0]))
    assert cutoff == (4/(1-err[0]), err[1]/(1-err[0])) == (F(16,5), F(6,5))
    assert (F(21,2)-cutoff[0])/11 == F(73,110)
    # Negative control. Wall shape must be flexible at optimum strip width.
    assert strip[0] < 2*b

def hodge(n, relative):
    def cells(dirs):
        return product(*(range(nj) if j in dirs else
                         range(1,nj) if relative else range(nj+1)
                         for j, nj in enumerate(n)))
    def shift(v, j, step=1):
        return tuple(x+step*(i==j) for i, x in enumerate(v))
    vertices = set(cells(()))
    edges = {(v,j) for j in range(4) for v in cells((j,))}
    rows = defaultdict(list)
    for e in edges:
        v,j = e
        if v in vertices:
            rows[v].append((e,1))
        w = shift(v,j)
        if w in vertices:
            rows[w].append((e,-1))
    h = defaultdict(int)
    def add_outer(items):
        for e,a in items:
            for f,b in items:
                h[e,f] += a*b
    for row in rows.values():
        add_outer(row)
    for i,j in combinations(range(4),2):
        for v in cells((i,j)):
            terms = [((v,i),1), ((shift(v,i),j),1),
                     ((shift(v,j),i),-1), ((v,j),-1)]
            items = [(e,a) for e,a in terms if e in edges]
            add_outer(items)
            for r in {x for (w,k),_ in items for x in (w,shift(w,k))} & vertices:
                assert sum(a*dict(rows[r]).get(e,0) for e,a in items)==0
    tensor = defaultdict(int)
    missed_boundary = 0
    for e in edges:
        v,j=e
        for k in range(4):
            for step in (-1,1):
                f = (shift(v,k,step),j)
                if f in edges:
                    tensor[e,f]-=1
                elif (j==k) == relative:
                    continue
                else:
                    missed_boundary+=1
                tensor[e,e]+=1
    assert {k:v for k,v in h.items() if v} == dict(tensor)
    assert missed_boundary > 0
    if relative:
        assert len(vertices)==prod(i-1 for i in n)
        assert len(edges)==sum(n[j]*prod(n[k]-1 for k in range(4) if k!=j) for j in range(4))
        if n==(2,3,2,2):
            # Two adjacent interior vertices, scalar normal volume squared.
            vecs = list(rows.values())
            gram = [[sum(dict(u).get(e,0)*a for e,a in v)
                     for v in vecs] for u in vecs]
            assert gram==[[8,-1],[-1,8]]
            assert gram[0][0]*gram[1][1]-gram[0][1]**2==63 != 64

def tiling():
    for b in range(2,18):
        for r in (b,2*b+1,11*b-1):
            for w in (b+2,2*b+1,4*b+5):
                def pieces(z):
                    q,k=divmod(z,b)
                    return [b+k]+[b]*(q-1)
                mid = pieces(2*(r+1))
                rim = pieces(w-2)
                dims = rim+mid+rim
                assert min(dims)>=b and max(dims)<=2*b
                assert sum(dims)**4-sum(mid)**4 == (2*(r+w-1))**4-(2*(r+1))**4
def rare():
    for m in (10,40,80):
        p=F(1,2**m)
        surv=(1+p)/2
        r=surv/p
        z=r/2
        assert z*p*surv >= F(1,8) and z>m*m

if __name__=='__main__':
    couplings()
    for relative in (False,True):
        for side in ((2,3,2,2),(3,2,4,3)):
            hodge(side, relative)
    tiling()
    rare()
    print('RC118 Hodge arrays, volume factor, strips, powers and rare bit pass')
