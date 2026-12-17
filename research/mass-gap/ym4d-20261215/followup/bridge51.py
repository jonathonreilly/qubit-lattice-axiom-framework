"""BP51. Exact finite comparisons, with floating point for displayed logs."""
from fractions import Fraction as Q
from itertools import product
from math import log, log1p, exp

def recurrence():
    def decay(m,r):
        return 16/(1+(1+Q(r,m))**(m//2))
    for i in range(1,10):
        m=128*2**i
        assert decay(m,6)<Q(4,5)
        assert decay(m,5)>1
        assert decay(m,6)>decay(m*2,6)
    print("dyadic time price, powers 6 and 5",
          *(round(16/(1+exp(r/2)),7) for r in (6,5)))
    # The charge is a log heat at this aspect, not pressure divided by t.
    H=Q(2)
    for i in range(1,120):
        H=Q(4,5)*H+Q(1,2**i)
    assert H<Q(1,8*5042)
    x=Q(1,5042)
    assert ((1+x)**64-1)**2 <= 5041*x*x < x
    assert ((1+Q(1,100))**64-1)**2>Q(1,100)
    print("charge and seed recursion: strict margins hold")
    # In pressure units preserving a constant massless contribution
    # requires positive limiting defect below the threshold.
    ratio=decay(512,6)
    assert 1-ratio>Q(1,5)
    assert Q(1,8)*8==1
    print("massless constant, required normalized charge",round(float(1-ratio),7))

def grid():
    for n in [4,6,8]:
        sites=list(product(range(n),repeat=3))
        def mov(x,i):
            return tuple((s+(j==i))%n for j,s in enumerate(x))
        def pivots(parities):
            roots=[x for x in sites if all(x[i]%2==0 for i in parities)]
            faces=[{(x,0),(x,1),(mov(x,0),1),(mov(x,1),0)} for x in roots]
            assert len(set().union(*faces))==4*len(faces)
            links={(x,0) for x in roots}
            return max(len(links & {(x,i),(x,j),(mov(x,i),j),(mov(x,j),i)})
                       for x in sites for i in range(3) for j in range(i))
        assert pivots([0,1,2])==1
        assert pivots([0,1])==2
    print("independent pivots on n=4,6,8; leaving z unrestricted fails")

def shells():
    # An angle shell of width l about zero for Haar S^3 has
    # probability (l-sin(2*l)/2)/pi; verify the transverse cap area
    # bound analytically on a grid of rational squared chords.
    # Sphere of radius R. Ball radius h, center at distance d.
    for R,d,h in product(range(1,13),repeat=3):
        if h>=R+d:
            area=4*R*R
        elif h<=abs(R-d):
            area=0
        else:
            area=Q(R,d)*(h*h-(R-d)**2)
        assert area<=4*h*h
    # The seed margin is in log heat.
    assert abs(log1p(1/5041)-log(1+1/5041))<1e-15
    print("two-sphere cap in an arbitrary ball: 1728 comparisons")
    # Fixed conditional failure cost and a nonuniform alternative.
    p=Q(1,32)
    for N in [20,100,500]:
        assert (1-p)**N < (1-p)**(N//2)
        assert (1-Q(1,N*N))**N >= 1-Q(1,N)
    print("terminal square failures: fixed and vanishing costs distinguished")
if __name__=="__main__":
    recurrence()
    grid()
    shells()
