"""Finite same-lineage accounting and failure controls, not a proof or certificate."""
from itertools import product, combinations
from collections import Counter, defaultdict
from math import exp, pi, comb, ceil, floor, log
from fractions import Fraction as F

def fold_check():
    lengths = (4,5,6,7)
    X = list(product(*(range(n) for n in lengths)))
    marked = {x for x in X if (x[0]+3*x[1]+x[2]*x[3])%13 == 1}
    # Repeat each slab at each axis: the terminal branch at a chosen
    # coordinate tuple is either all or none. Count multiplicity with
    # its actual Holder weight.
    branches = [(marked,F(1))]
    for j,n in enumerate(lengths):
        new = []
        # Explicitly representing all repeated subsets is tiny here.
        for s,w in branches:
            for a in range(n):
                base = {x[:j]+x[j+1:] for x in s if x[j]==a}
                t = {x for x in X if x[:j]+x[j+1:] in base}
                new.append((t,w/n))
        branches = new
    assert all(len(s) in (0,len(X)) for s,_ in branches)
    selected = sum(w for s,w in branches if s)
    assert selected == F(len(marked),len(X))
    assert sum(w for _,w in branches) == 1
    print("folding marked/volume weight:",selected)

def cochain_check():
    n=4
    X=list(product(range(n),repeat=4))
    def shift(x,i,s):
        y=list(x); y[i]=(y[i]+s)%n; return tuple(y)
    orientations=list(combinations(range(4),2))
    graph=defaultdict(set)
    cubes=[]
    for x in X:
        for axes in combinations(range(4),3):
            boundary=set()
            for i in axes:
                j,k=[j for j in axes if j!=i]
                boundary |= {(x,j,k),(shift(x,i,1),j,k)}
            cubes.append(boundary)
            for f in boundary:
                graph[f].update(boundary-{f})
    def closed(s):
        return all(len(b&s)%2==0 for b in cubes)
    def delta_edge(x,i):
        out=set()
        for j in range(4):
            if j!=i:
                a,b=sorted((i,j))
                out |= {(x,a,b),(shift(x,j,-1),a,b)}
        return out
    def components(s):
        remaining=set(s); out=[]
        while remaining:
            stack=[min(remaining)]; c=set(stack)
            remaining -= c
            while stack:
                for g in graph[stack.pop()] & remaining:
                    remaining.remove(g); c.add(g); stack.append(g)
            out.append(c)
        return out
    def periods(s):
        # Pair with six coordinate 2-cycles through origin.
        return tuple(sum((a,b)==(i,j) and all(x[k]==0 for k in range(4) if k not in (i,j))
                         for x,a,b in s)%2 for i,j in orientations)
    c=delta_edge((0,0,0,0),0)
    cp=delta_edge((2,2,2,2),0)
    assert not c&cp and closed(c) and closed(cp)
    D=c^cp
    comps=components(D)
    assert len(comps)==2 and all(closed(b) and not any(periods(b)) for b in comps)
    assert {frozenset(b) for b in comps}=={frozenset(c),frozenset(cp)}
    S,T={min(c)},{min(cp)}
    selected=set().union(*(b for b in comps if b&T))
    a,b=c^selected,cp^selected
    assert a==D and not b and (a^b)==D
    assert a&S==c&S and b&S==cp&S and a&T==cp&T and b&T==c&T
    assert (a^selected,b^selected)==(c,cp)
    # Arbitrary single-face weights. Inverse temperature isn't needed
    # to check exact pair-product invariance.
    def w(v):
        w=1
        for j,f in enumerate(sorted(D)):
            w*=(j+2 if f in v else 2*j+1)
        return w
    assert w(c)*w(cp) == w(a)*w(b)
    # A nonexact sheet with 16 plaquettes; all 16 translated
    # coordinate 01 planes pair nontrivially with it.
    sheet={(x,0,1) for x in X if x[0]==x[1]==0}
    sheet2={(x,0,1) for x in X if x[0]==1 and x[1]==0}
    assert len(sheet)==n*n and closed(sheet) and periods(sheet)==(1,0,0,0,0,0)
    assert len(components(sheet))==1 and not any(periods(sheet^sheet2))
    assert all(len(sheet & {(x,0,1) for x in X if x[2]==k and x[3]==l})==1
               for k,l in product(range(n),repeat=2))
    # Exact full disagreement may contain two individually nonexact comps.
    assert len(components(sheet^sheet2))==2
    assert all(closed(b) and any(periods(b)) for b in components(sheet^sheet2))
    print("connected exact swap sizes:",list(map(len,comps)),
          "nonexact sheet size:",len(sheet))

def compression_check():
    # Numerical checks of the rate after the unknown absolute C is fixed.
    C=2.0; beta=32.; a=exp(-beta/4)
    assert beta>=8*(C+1)
    for N in (64,1000,100000):
        k=floor(3*N*a)+1
        l=ceil(k/3)
        assert l>=N*a
        log_delta2=log(3)+log(comb(N,l))+(C-beta/2)*l
        log_simple=log(3)-beta*l/8
        assert log_delta2<=log_simple
        print("compression N, l, log union bound, coarse log bound:",
              N,l,log_delta2,log_simple)

def heat_control():
    n=100; u=5
    p=F(1,10**8)
    r=F(n-1,n)
    ru=r**u
    stationary=[1-p,p]
    joint=[[stationary[i]*(ru*(i==j)+(1-ru)*stationary[j]) for j in range(2)] for i in range(2)]
    l1=sum(abs(joint[i][j]-stationary[i]*stationary[j]) for i,j in product(range(2),repeat=2))
    assert l1==4*p*(1-p)*ru
    assert sum(joint[i][i]/stationary[i] for i in range(2))==1+ru
    # The eight-state regular flat-sign factor's normalized neutral
    # trace is one; any nontrivial character ratio equals s**u.
    print("rare-state joint L1:",float(l1),"normalized excess:",float(ru))
    for s in (F(1,10),F(99,100)):
        print("charged ratio s**u:",float(s**u),"neutral excess:",float(ru))
    print("massless even two-quanta lower excess:",exp(-4*pi*u/n))

if __name__=="__main__":
    fold_check()
    cochain_check()
    compression_check()
    heat_control()
