"""AR258. Exact flat Hessian and detour checks. Run beside star258.py."""
from star258 import D, fixed, shift, triangles, adj, residue
from collections import Counter
from itertools import combinations, product
from collections import defaultdict
from fractions import Fraction as F
def signed_faces(e):
    v,i=e
    for j in D:
        if i!=j:
            for w in (v,shift(v,j,-1)):
                seq=[(w,i),(shift(w,i),j),(shift(w,j),i),(w,j)]
                yield {x:sign for x,sign in zip(seq,(1,1,-1,-1)) if x[1]!=fixed(x[0])}

def inv(a):
    n=len(a)
    A=[[F(x) for x in row]+[F(i==j) for j in range(n)] for i,row in enumerate(a)]
    for i in range(n):
        assert A[i][i]>0
        A[i]=[x/A[i][i] for x in A[i]]
        for j in range(n):
            if i!=j:
                A[j]=[x-A[j][i]*y for x,y in zip(A[j],A[i])]
    return [r[n:] for r in A]
def adv():
    influence=defaultdict(F)
    sizes=Counter();rows=Counter()
    for v in product(range(2),repeat=4):
      for d in D:
        if d==fixed(v): continue
        e=(v,d)
        star,= [x for four in combinations(triangles(e),4) for x in (frozenset.union(*four),) if sum(len(adj(i)&x) for i in x)==24]
        B=[e]+sorted(star-{e})
        H=[[0]*9 for _ in B]
        A=defaultdict(lambda:[0]*9)
        for i,x in enumerate(B):
            for p in signed_faces(x):
                for y,sg in p.items():
                    if y in star:H[i][B.index(y)]+=sg*p[x]
                    else:A[y][i]+=sg*p[x]
        assert H==list(map(list,zip(*H)))
        G=inv(H)
        for row in G: rows[sum(abs(sum(x*y for x,y in zip(row,s))) for s in A.values())]+=1
        for j,s in A.items():
            g=sum(abs(sum(x*y for x,y in zip(row,s))) for row in G)
            sizes[g]+=1
            influence[residue(j)]+=g
    assert rows == Counter({F(1307,595):192, F(274,119):192, F(46,17):48})
    assert Counter(x/9 for x in influence.values()) == Counter({F(4106,1785):48})
    assert min(rows) > 2 and min(rows) < F(11,5)
    print("absolute row sums", rows)
    print("exterior column sums divided by coverage", F(4106,1785))

def detours():
    for v in product(range(2),repeat=4):
        for mu in D:
            a = fixed(v)
            if a == mu:
                continue
            w = shift(v,mu)
            d = fixed(w)
            assert len({mu,a,d}) == 3
            used = set()
            for k in range(1,24):
                cur = v
                for axis, count, endrun in [(a,k,1),(d,k,0),(mu,1,0),(a,-k,0),(d,-k,1)]:
                    for _ in range(abs(count)):
                        base = cur if count > 0 else shift(cur,axis,-1)
                        if endrun:
                            assert fixed(base) == axis
                        else:
                            assert (base,axis) not in used
                            used.add((base,axis))
                            assert max(abs(base[a]-v[a]),abs(base[d]-v[d])) >= k
                        cur = shift(cur,axis,1 if count > 0 else -1)
                assert cur == w
    print("detours through length 23 on every residue")

if __name__ == "__main__":
    detours()
    adv()
