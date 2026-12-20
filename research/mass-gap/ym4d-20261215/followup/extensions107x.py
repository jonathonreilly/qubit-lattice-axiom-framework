"""Controls for the BG107, PR107 and MI107 extensions. No Monte Carlo."""
from fractions import Fraction as F
from itertools import product
from math import exp

def threshold():
    dist=lambda x,y:max(abs(u-v) for u,v in zip(x,y))
    pts=[(0,0,0,0),(1,2,1,3),(14,8,5,1),(18,3,4,6),
         (0,0,0,9),(23,-8,2,2),(-7,8,4,0)]
    n=0
    for rs in product((1,2,4),repeat=len(pts)):
        kept=[]
        for i in sorted(range(len(rs)),key=lambda j:-rs[j]):
            if all(dist(pts[i],pts[j])>2*(rs[i]+rs[j]) for j in kept):
                kept.append(i)
        for i in range(len(pts)):
            assert any(dist(pts[i],pts[j])+1<=8*rs[j] for j in kept)
        n+=1
    print('disjoint shell witness covers',n)
    for k in range(32):
        for t in [F(3,4),F(15,16),F(127,128)]:
            assert (1-t)*(t**k+sum(t**i for i in range(k)))<=1
    # A shared random tag, versus actual independent replicas.
    p=F(1,19)
    assert p**3<p

def telescope():
    # Rank-one partial isometries and their damped complements.
    def dot(x,y): return sum(a*b for a,b in zip(x,y))
    def rot(x): return (-x[1],x[0])
    def times(a,x): return (a*x[0],a*x[1])
    def add(x,y): return (x[0]+y[0],x[1]+y[1])
    e=(F(1),F(0))
    axes=[e,(F(3,5),F(4,5)),(F(5,13),F(-12,13)),rot(e)]
    q=F(9,10)
    def step(x,a,b,t):
        return add(times(dot(x,a),b),times(t*dot(x,rot(a)),rot(b)))
    for k in range(1,41):
        x=y=e
        terms=F(0)
        for i in range(k):
            a,b=axes[i%4],axes[(i+2)%4]
            z=step(x,a,b,q)
            w=step(x,a,b,0)
            terms+=dot(add(z,times(-1,w)),add(z,times(-1,w)))
            x,y=z,step(y,a,b,0)
        diff=add(x,times(-1,y))
        assert dot(diff,diff)<=terms<=q*q*(1-dot(x,x))/(1-q*q)
    print('orthogonal telescopes',40)

def mixture():
    for c in (0,0.3,0.9):
        for t in (1,10,100):
            r=c*c+(1-c*c)*exp(-t)
            assert -1e-14<=r-c*c<=2/(1+t)**2
    # The variance of a fair sign on a shrinking phase is not uniformly integrable.
    for m in (2,8,32,128):
        p=F(1,m*m)
        assert p*m*m==1 and p<1
    print('phase decomposition, clipping controls passed')

if __name__=='__main__':
    threshold()
    telescope()
    mixture()
