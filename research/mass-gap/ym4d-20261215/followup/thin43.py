"""Finite exact geometry and exponent checks for AT43. No Wilson sampling."""
from collections import Counter
from fractions import Fraction as F
from itertools import groupby
from spread43 import paths


def geometry():
    count = cases = 0
    for b in range(2,33):
        for s in range(1,min(15,b)+1):
            D=1 << (min(s,b//2).bit_length()-1)
            assert s<=4*D<=4*s
            tally=Counter()
            rectangles=set()
            cases+=1
            n=0
            for ends in paths(2*D):
                h=ends[:D]+[ends[D-1]]*(b-2*D)+ends[D:]
                assert h==h[::-1] and len(h)==b and max(h)<s
                edges=[(0,i,z) for i,z in enumerate(h)]
                for x,(z,w) in enumerate(zip(h,h[1:]),1):
                    edges.extend((1,x,j) for j in range(min(z,w),max(z,w)))
                assert len(edges)==len(set(edges))<=5*b
                tally.update(edges)
                left=0
                for z,run in groupby(h):
                    right=left+len(list(run))
                    if z:
                        assert min(z,right-left)<=s and max(z,right-left)<=b
                        rectangles.add((left,right,z))
                    left=right
                assert left==b
                n+=1
            count+=n
            assert len(rectangles)<=(b+1)**2*(s+1)
            shared=sum(F(x,n)**2 for x in tally.values())
            middle=sum(F(x,n)**2 for (axis,i,z),x in tally.items()
                       if axis==0 and D<=i<b-D)
            assert middle==F(b-2*D,D)
            assert shared<=10*s.bit_length()+F(4*b,s)
    print("thin geometry cases",cases,"paths",count)


def powers():
    for k in range(101):
        gamma=F(1,2*k+2)
        a=1/(1+2*gamma)
        assert a*gamma==(1-a)/2==F(1,2*k+4)
        assert a<=1 and a>=F(1,2)
    for den in range(2,501):
        eps=F(1,den)
        k=2*den
        assert (1-eps/2)*(F(1,2)+F(1,2*k+2))<F(1,2)
    print("short-side recurrences 0..100, width powers epsilon=1/j j=2..500")


if __name__=="__main__":
    geometry()
    powers()
