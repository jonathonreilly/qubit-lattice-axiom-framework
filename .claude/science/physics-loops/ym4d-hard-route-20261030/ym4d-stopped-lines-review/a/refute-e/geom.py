"""Independent geometry of the selected-colour graph.
Sites x in Z^4, links (x,i).  colour(x,i)= i ^ XOR_j (x_j mod 2) J(i^j), J=(0,2,3,1).
Selected colours {0,1}.  Vertices of the graph: selected links.  Edges: plaquettes.
"""
from itertools import product
J=(0,2,3,1)
SEL=(0,1)
def colour(x,i):
    c=i
    for j in range(4):
        if x[j]&1: c^=J[i^j]
    return c
def shift(x,i,s=1):
    y=list(x); y[i]+=s; return tuple(y)
def plaq_links(x,i,k):
    """links of the plaquette at corner x in plane i<k"""
    return ((x,i),(shift(x,i),k),(shift(x,k),i),(x,k))
def plaqs_at_link(l):
    x,i=l
    out=[]
    for k in range(4):
        if k==i: continue
        a,b=min(i,k),max(i,k)
        out.append((x,a,b)); out.append((shift(x,k,-1),a,b))
    return out
def arcs(l):
    """arcs out of the selected link l: (plaquette, target link, (comp1,comp2), kind)
    kind=('S',site) for the distinguished square centred at site, or ('P',None)"""
    res=[]
    for p in plaqs_at_link(l):
        ls=plaq_links(*p)
        s=[q for q in ls if colour(*q) in SEL]
        c=[q for q in ls if colour(*q) not in SEL]
        assert len(s)==2 and len(c)==2 and l in s
        t=s[0] if s[1]==l else s[1]
        if t[1]==l[1]:
            kind=('P',None)
        else:
            a={l[0],shift(l[0],l[1])}; b={t[0],shift(t[0],t[1])}
            v=(a&b); assert len(v)==1
            kind=('S',v.pop())
        res.append((p,t,tuple(sorted(c)),kind))
    return res
if __name__=='__main__':
    # every plaquette has one side of each colour
    for x in product(range(4),repeat=4):
        for i in range(4):
            for k in range(i+1,4):
                assert sorted(colour(*q) for q in plaq_links(x,i,k))==[0,1,2,3]
    # the two links of one colour at a site are collinear, and link type counts
    for x in product(range(2),repeat=4):
        at={}
        for i in range(4):
            for y in (x,shift(x,i,-1)):
                at.setdefault(colour(y,i),[]).append(i)
        assert all(len(v)==2 and v[0]==v[1] for v in at.values()), at
    # arcs: 4 square arcs on two squares, 2 parallel
    cnt={}
    for x in product(range(2),repeat=4):
        for i in range(4):
            if colour(x,i) in SEL:
                A=arcs((x,i))
                sq=[a[3][1] for a in A if a[3][0]=='S']
                assert len(sq)==4 and len(set(sq))==2 and set(sq)=={x,shift(x,i)}
                assert sum(a[3][0]=='P' for a in A)==2
                cnt[(x,i)]=1
    assert len(cnt)==32
    # square patch: 4 edges form a 4-cycle, mark = 8-link perimeter, residue zero
    for v in product(range(2),repeat=4):
        v=tuple(a+4 for a in v)
        ls=[]
        for i in range(4):
            for y in (v,shift(v,i,-1)):
                if colour(y,i) in SEL: ls.append((y,i))
        assert len(ls)==4
        ps=set(); marks={}
        for l in ls:
            for (p,t,c,k) in arcs(l):
                if k==('S',v):
                    assert t in ls
                    ps.add(p)
        assert len(ps)==4
        for p in ps:
            for q in plaq_links(*p):
                if colour(*q) not in SEL: marks[q]=marks.get(q,0)^1
        B=[q for q in marks if marks[q]]
        assert len(B)==8
        res={}
        for (x,i) in B:
            key=(tuple(a%2 for a in x),i); res[key]=res.get(key,0)^1
        assert not any(res.values())
    print("geometry checks passed: 32 selected types, two squares per vertex centred at its endpoints, B_v = 8-link perimeter, pi(B_v)=0")
