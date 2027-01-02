"""Rational tetrahedral character contraction for the signed rank 15."""
from fractions import Fraction
from functools import lru_cache
import sys
from itertools import combinations, product
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import arithmetic as q


def mat_product(a,b):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]


@lru_cache(None)
def projectors(n,m):
    # Columns are vectors x^(n-i)y^i times dual monomials of degree m.
    pairs=list(product(range(n+1),range(m+1)))
    ix={p:k for k,p in enumerate(pairs)}
    d=len(pairs)
    e=[[0]*d for _ in pairs]
    f=[[0]*d for _ in pairs]
    for col,(i,j) in enumerate(pairs):
        if i:
            e[ix[i-1,j]][col]=i
        if j<m:
            e[ix[i,j+1]][col]=-(j+1)
        if i<n:
            f[ix[i+1,j]][col]=n-i
        if j:
            f[ix[i,j-1]][col]=-(m-j+1)
    fe=mat_product(f,e)
    cas=[[4*x for x in row] for row in fe]
    for k,(i,j) in enumerate(pairs):
        h=n-2*i-(m-2*j)
        cas[k][k]+=h*(h+2)
    ls=range(abs(n-m),n+m+1,2)
    result={}
    for l in ls:
        p=[[int(i==j) for j in range(d)] for i in range(d)]
        denom=1
        for z in ls:
            if z!=l:
                b=[row.copy() for row in cas]
                for k in range(d):
                    b[k][k]-=z*(z+2)
                p=mat_product(p,b)
                denom*=l*(l+2)-z*(z+2)
        for i,a in enumerate(pairs):
            for j,b in enumerate(pairs):
                if p[i][j]:
                    result.setdefault((a,b),[]).append((l,Fraction(p[i][j],denom)))
    # The identity sum and dimensions fix the normalization of each projection.
    for (a,b),vals in result.items():
        assert sum(x for l,x in vals)==int(a==b)
    for l in ls:
        assert sum(x for (a,b),vals in result.items() if a==b
                   for z,x in vals if z==l)==l+1
    return result


verts=range(4)
faces=[tuple(v for v in verts if v!=i) for i in verts]
faces=[p if i%2==0 else p[::-1] for i,p in enumerate(faces)]
dirs={}
for i,p in enumerate(faces):
    for u,v in zip(p,p[1:]+p[:1]):
        dirs[u,v]=i


class Contraction:
    def __init__(self,r,changed=None):
        self.r=r
        self.changed=changed
        self.mode_cache={}
        self.edge_cache={}
    def edge(self,n,m,modified):
        key=n,m,modified
        r=self.changed if modified else self.r
        if key not in self.edge_cache:
            self.edge_cache[key]={ab:sum(r[l]*q.box(x) for l,x in terms)
                                  for ab,terms in projectors(n,m).items()}
        return self.edge_cache[key]
    def value(self,ns):
        # Tetrahedral symmetry permutes the opposite faces. A change
        # on edge 03 preserves both the pair 03 and its complement 12.
        if self.changed is None:
            ns=tuple(sorted(ns))
        else:
            a,d=sorted((ns[0],ns[3]))
            b,c=sorted((ns[1],ns[2]))
            ns=(a,b,c,d)
        if ns in self.mode_cache:
            return self.mode_cache[ns]
        # A trace has one matrix index at each of its three corners.
        states=[list(product(*(range(ns[i]+1) if i!=v else [0] for i in verts)))
                for v in verts]
        edges={}
        for u,v in combinations(verts,2):
            f,g=dirs[u,v],dirs[v,u]
            tensor=self.edge(ns[f],ns[g],self.changed is not None and (u,v)==(0,3))
            for ai,a in enumerate(states[u]):
                edges[u,v,ai]={}
                for bi,b in enumerate(states[v]):
                    x=tensor.get(((a[f],a[g]),(b[f],b[g])))
                    if x is not None and (x.lo or x.hi):
                        edges[u,v,ai][bi]=x
        total=q.box(0)
        for a in range(len(states[0])):
            for b,x in edges[0,1,a].items():
                for c in edges[0,2,a].keys() & edges[1,2,b].keys():
                    y=x*edges[0,2,a][c]*edges[1,2,b][c]
                    e0,e1,e2=edges[0,3,a],edges[1,3,b],edges[2,3,c]
                    for d in e0.keys() & e1.keys() & e2.keys():
                        total+=y*e0[d]*e1[d]*e2[d]
        self.mode_cache[ns]=total
        return total


def run(beta, report=True):
    r,_=q.coeffs(beta,30)
    sphere=1+q.sumdim(r,6)
    rp=[q.box(1)]
    for n in range(1,14):
        coef=sum((m+1)*r[m]**5*q.fusion(r,n,m) for m in range(12))
        rp.append((coef+q.up((n+1)*q.envelope(r,5,12)))/((n+1)*sphere))
    base=Contraction(r)
    changed=Contraction(r,rp)
    stop=6
    first_omitted=stop+1
    high_rp=sum((m+1)**2*r[m]**5*r[first_omitted-m] for m in range(first_omitted))
    high_rp+=q.envelope(r,5,first_omitted)
    def connected(mode):
        def weight(i,n):
            return (n+1)*r[n]**2*(rp[n] if mode=='disk' and i==0 else r[n])
        nu=changed if mode=='seam' else base
        moments={0:q.box(1)}
        for mask in range(1,16):
            active=[i for i in verts if mask&(1<<i)]
            total=q.box(0)
            # Uniform character sup tails. A changed disk still has two
            # original factors, and every normalized eigenvalue is <=1.
            sup_hi=q.sumdim(r,3)
            if mode=='disk' and 0 in active:
                sup_hi+=q.box(Fraction(6,10000))
            tail=q.box(0)
            for i in active:
                power=2 if mode=='disk' and i==0 else 3
                first=2*(stop+2)**2*r[stop+1]**power
                if power==2:
                    first*=high_rp
                tail+=first*sup_hi**(len(active)-1)
            for ls in product(range(1,stop+1),repeat=len(active)):
                ns=[0]*4
                coef=q.box(1)
                known=1
                for i,n in zip(active,ls):
                    ns[i]=n
                    coef*=weight(i,n)
                    known*=n+1
                sup=coef*known
                if sup.hi*10**19 < q.S:
                    tail+=sup
                else:
                    total+=coef*nu.value(tuple(ns))
            moments[mask]=total+q.pm(tail)
        logs=[q.log1(sum(moments[sub] for sub in range(mask+1) if sub&mask==sub))
              for mask in range(16)]
        def mixed(mask):
            return sum((-1)**((mask^sub).bit_count())*logs[sub]
                       for sub in range(mask+1) if sub&mask==sub)
        if mode=='disk':
            # Tail on the modified 12-face sphere and on its difference.
            # Keep the shared part algebraic when subtracting from the original.
            increment=sum((n+1)**2*r[n]**11*(rp[n]-r[n]) for n in range(1,12))
            increment+=q.pm(q.envelope(r,11,12))
            ds=q.log1(1+q.sumdim(r,12)+increment)
        else:
            ds=q.log1(1+q.sumdim(r,12))
        return mixed(7),mixed(15)-ds,ds
    dl,d15,ds=connected('original')
    dl_s,d15_s,_=connected('seam')
    dl_d,d15_d,ds_d=connected('disk')
    a18_leaves=192*(dl_s-dl)+768*(dl_d-dl)+192*(ds_d-ds)
    a19_leaves=192*(d15_s-d15)+384*(d15_d-d15)
    for name,val in [('D_loop',dl),('D15',d15),('a14/site',32*dl+8*ds),
                     ('a15/site',16*d15),('rank18 square ends/site',a18_leaves),
                     ('rank19 square ends/site',a19_leaves),
                     ('rank18 loop seam subtotal/site',192*(dl_s-dl)),
                     ('rank18 loop disk subtotal/site',768*(dl_d-dl)),
                     ('rank18 sphere subtotal/site',192*(ds_d-ds)),
                     ('rank19 seam subtotal/site',192*(d15_s-d15)),
                     ('rank19 disk subtotal/site',384*(d15_d-d15))]:
        if report:
            print('beta',beta,name,val.display(9))
    return dl,d15,a18_leaves,a19_leaves


if __name__=='__main__':
    # On a sphere with Haar links, a common label gives d^(2-4);
    # a single defect in its label assignment gives zero.
    haar=Contraction([q.box(1)]+[q.box(0)]*12)
    for n in (0,1,2):
        test=haar.value((n,)*4)
        target=q.box(Fraction(1,(n+1)**2))
        assert test.lo<=target.hi and test.hi>=target.lo
    zero=haar.value((1,1,1,2))
    assert zero.lo<=0<=zero.hi
    for b in (Fraction(1),Fraction(7,10)):
        run(b)
