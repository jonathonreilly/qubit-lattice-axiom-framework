"""Finite self-check only for MB122, no simulation or Wilson limit."""
from itertools import product, permutations, combinations
from fractions import Fraction as F
from collections import Counter
from math import comb

one = (1,0,0,0)
units = [tuple(s*int(i==j) for j in range(4)) for i in range(4) for s in (1,-1)]

def mul(q,r):
    w,x,y,z = q
    a,b,c,d = r
    return (w*a-x*b-y*c-z*d, w*b+x*a+y*d-z*c,
            w*c-x*d+y*a+z*b, w*d+x*c-y*b+z*a)

def bar(q):
    a,b,c,d = q
    return (a,-b,-c,-d)

def dot(x,y):
    return sum(a*b for a,b in zip(x,y))

def sq(x):
    return dot(x,x)

def add(*qs):
    return tuple(map(sum,zip(*qs)))

def scale(a,q):
    return tuple(a*t for t in q)

def mean(qs):
    return scale(F(1,len(qs)),add(*qs))

def check_density():
    Q=(2,-3,1,4)
    R=((1,5,-2,1),(4,-3,2,-1))
    bad=0
    for u,v,w,z in product(units,repeat=4):
        A,B=mul(u,v),mul(w,z)
        lhs=8*dot(A,B)-sq(add(Q,scale(-2,A),scale(-2,B)))
        rhs=-16-3*sq(Q)
        defect=rhs
        for a,b,r in [(u,v,R[0]),(w,z,R[1])]:
            lhs-=sq(add(r,scale(-2,a),scale(-1,mul(Q,bar(b)))))
            rhs+=-sq(r)+4*dot(r,a)+2*dot(mul(bar(r),Q),b)
            defect+=-sq(r)+4*dot(r,a)+2*dot(mul(Q,bar(r)),b)
        assert lhs==rhs
        bad+=defect!=lhs
    assert bad>0
    print("Face identities",8**4,"order defects caught",bad)

def paths(start,end):
    steps=[i for i in range(4) if ((end^start)>>i)&1]
    for order in permutations(steps):
        a=start
        edges=[]
        for i in order:
            b=a|(1<<i)
            edges.append((a,b))
            a=b
        yield tuple(edges)

def average_path(products,field):
    words=[]
    for edges in products:
        cur=one
        for e in edges:
            cur=mul(cur,field[e])
        words.append(cur)
    return mean(words)

def check_orthogonal():
    legs=list(paths(0,15))
    edges=sorted(set().union(*map(set,legs)))
    choices={e:units[(3*j+2)%8] for j,e in enumerate(edges)}
    active=tuple(edges[j] for j in [0,2,4,6,10,16,25,29])
    opposite={e:mul(choices[e],units[2+2*(k%3)]) for k,e in enumerate(active)}
    L=choices|{e:mean([choices[e],q]) for e,q in opposite.items()}
    raw=[]
    for signs in product([0,1],repeat=len(active)):
        U=choices|{e:opposite[e] for e,s in zip(active,signs) if s}
        raw.append(average_path(legs,U))
    assert mean(raw)==average_path(legs,L)
    variance=F(sum(map(sq,raw)),len(raw))-sq(mean(raw))
    rhs=loose=0
    for k in range(1,5):
        for J in combinations(active,k):
            matches=[path for path in legs if set(J)<=set(path)]
            if not matches:
                continue
            ordered=[e for e in matches[0] if e in J]
            coeff=F(len(matches),len(legs))**2
            for e in J:
                coeff*=1-sq(L[e])
            loose+=coeff
            a=0
            for tail,head in ordered+[(15,15)]:
                coeff*=sq(average_path(paths(a,tail),L))
                a=head
            rhs+=coeff
    assert 0<variance==rhs<loose
    print("Exact variance",variance,"gap factors removed",loose)
    for k in range(5):
        lhs=sum(comb(len(set(a)&set(b)),k) for a,b in product(legs,repeat=2))
        rhs=sum(t*t for t in Counter(frozenset(s) for a in legs for s in combinations(a,k)).values())
        assert lhs==rhs

def check_cancellation():
    for n in range(1,9):
        hist=Counter()
        for idx in combinations(range(2*n),n):
            count=sum(pos-j for j,pos in enumerate(idx))
            hist[count%(2*n)]+=1
        assert all(hist[k]==hist[k+n] for k in range(n))
    print("Cyclic cancellation for n=1 through 8")

def check_redraw():
    # Four signs and three auxiliary signs on successive half-edges.
    # Alternating chain with conditional mean r times the previous sign.
    r=F(2,3)
    weights=Counter()
    joint=Counter()
    for t in product([-1,1],repeat=7):
        p=F(1,2)
        for a,b in zip(t,t[1:]):
            p*=(1+r*a*b)/2
        x=t[::2]
        weights[x]+=p
        joint[x,t[1::2]]+=p
    assert sum(weights.values())==1
    left,right=Counter(),Counter()
    for (x,a),p in joint.items():
        left[x]+=p*r*a[0]/weights[x]
        right[x]+=p*r*a[-1]/weights[x]
    raw=mixed=updated=overlap=0
    for x,p in weights.items():
        raw+=p*x[0]*x[-1]
        mixed+=p*x[0]*right[x]
        updated+=p*left[x]*right[x]
        overlap+=p*left[x]**2
    assert raw==mixed==updated==r**6 and overlap<1
    print("Separated redraw",raw,"overlapping redraw",overlap)

if __name__=="__main__":
    check_density()
    check_orthogonal()
    check_cancellation()
    check_redraw()
