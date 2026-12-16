"""Finite checks of colored-union local entropy algebra (not analytic proof)."""
from itertools import product, combinations
from fractions import Fraction as F
from math import log

# Two elementary square loops sharing exactly an edge: Eulerian XOR and individually Eulerian.
# Edges 0=(a,b), 1=(b,c),2=(c,d),3=(d,a),4=(b,f),5=(f,g),6=(g,a).
edges=[(0,1),(1,2),(2,3),(3,0),(1,4),(4,5),(5,0)]
loop1=15; loop2=1|16|32|64
words=[0,loop1,loop2,loop1^loop2]
M=(1<<len(edges))-1

def subsets(w):
    x=w
    while True:
        yield x
        if x==0: break
        x=(x-1)&w

def components(w):
    out=[]; rem=w
    while rem:
        c=rem & -rem
        while True:
            vs=set(v for i,e in enumerate(edges) if c>>i&1 for v in e)
            new=c|sum(1<<i for i,e in enumerate(edges) if rem>>i&1 and vs.intersection(e))
            if new==c:break
            c=new
        rem^=c; out.append(c)
    return out

def all_hit(w,A):
    return w&A==A and all(c&A for c in components(w))

for eta in (F(1,100),F(1,3),F(4,5)):
    v=F(1,9); x=eta**-2-1
    weights={w:(eta*v)**w.bit_count() for w in words}; Z=sum(weights.values()); p={w:weights[w]/Z for w in words}
    # The exact actual-word toy law obeys the same all-set occurrence inequality used here.
    for A in range(1,M+1):
        assert sum(p[w] for w in words if w&A==A)<=(eta*v)**A.bit_count()
    for R in (1,15,loop1|loop2,21,42):
        lhs=sum(x**A.bit_count()*sum(p[w] for w in words if w&A==A)**2 for A in subsets(R))
        retained=sum(x**A.bit_count()*sum(weights[w] for w in words if all_hit(w,A))**2 for A in subsets(R))
        assert lhs<=retained
        exchanged=F(0); relaxed=F(0); activity_upper=F(0)
        for w,wp in product(words, repeat=2):
            I=w&wp&R; gamma=components(w|wp)
            exact=sum(x**A.bit_count() for A in subsets(I) if all_hit(w,A) and all_hit(wp,A))
            ex=weights[w]*weights[wp]*exact; exchanged+=ex
            pr=F(1); upper=F(1)
            for c in gamma:
                l=(I&c).bit_count(); s=(w&c).bit_count()+(wp&c).bit_count()
                if not l: pr=upper=F(0); break
                assert (w&c).bit_count()>=4 and (wp&c).bit_count()>=4 and s>=8
                term=v**s*eta**(s-2*l)*(1-eta**(2*l))
                assert term<=s*(1-eta*eta)*v**s
                pr*=term; upper*=s*(1-eta*eta)*v**s
            assert ex<=pr<=upper
            relaxed+=pr; activity_upper+=upper
        assert retained==exchanged and lhs<=retained<=relaxed<=activity_upper
        # This small graph has at most one union component, and explicit gamma-count constants.
        assert all(len(components(w|wp))<=1 for w,wp in product(words,repeat=2))
        # All allowed nonempty pairs have minimum multiplicity eight, regardless of shared edges.
        assert activity_upper<=1+16*14*(1-eta*eta)*v**8
        assert log(float(lhs))<=16*14*float(1-eta*eta)*float(v**8)+1e-14
        # If both colors use the same four square edges, the multiplicity is eight, distinct size four.
        assert (loop1|loop1).bit_count()==4 and loop1.bit_count()*2==8
print('RG21 exact overlap exchange, colored connected multiplicity-eight cost, nonempty-region factor and entropy control: pass')
