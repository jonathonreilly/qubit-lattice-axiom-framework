"""Price the one-axis full-trace quadrature with exact integer path norms."""
import argparse
import ctypes as ct
from collections import defaultdict
from fractions import Fraction as F
from math import isqrt
from pathlib import Path

from row1906_charged_rows import limits
from row1920_regular import AverageTransform
from row1920_vector import SLOTS


def ceil_root(x):
    v=isqrt(x.numerator//x.denominator)
    return v if v*v==x else v+1


def vertex_bounds(n,tr):
    n4=n**4
    prices=defaultdict(F)
    for sys,j,i,mu,ax,rot,den,err,pos,co in tr.groups:
        if not j: continue
        limits()
        for a in range(4):
            bucket=defaultdict(int)
            for r,c in zip(pos,co):
                h=abs(int(r[a]))
                if h>2*n: raise ArithmeticError('phase outside the chord interval')
                bucket[int(r[4])]+=abs(int(c))*(4*n+5*h)
            sq=sum(v*v for v in bucket.values())
            if den%(n*n): raise ArithmeticError('wrong unitary normalization')
            prices[sys,SLOTS[j],a]+=F(sq,((den//(n*n))*4*n)**2)
    out={}
    for sys,d in [('v',4),('g',1)]:
        fine={'x':d*F(11,5)**2,'y':d*F(11,5)**2,'t':F(0),
              'm':2*F(21,5)**2 if d==4 else F(0),
              'e':8+2*F(21,10)**2 if d==4 else F(0)}
        out[sys]={s:ceil_root(v+2*max(prices[sys,s,a] for a in range(4))/n4)
                  for s,v in fine.items()}
    return out


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--size',type=int,default=42)
    ap.add_argument('--library',type=Path,required=True)
    ap.add_argument('--v3',type=int,default=1000000)
    ap.add_argument('--v9',type=int,default=1000000)
    ap.add_argument('--g3',type=int,default=300000)
    ap.add_argument('--g9',type=int,default=300000)
    args=ap.parse_args()
    if args.size<4 or args.size%2: ap.error('use an even size of at least four')
    lib=ct.CDLL(str(args.library.resolve()))
    total=0
    limits_in_note={('v',3):(5,5,1,6,5),('v',9):(5,5,1,6,6),
                    ('g',3):(3,3,1,0,1),('g',9):(3,3,1,1,2)}
    for n in [3,9]:
        norms=vertex_bounds(n,AverageTransform(n,lib))
        for sys,h in norms.items():
            if any(h[s]>v for s,v in zip(('x','y','t','m','e'),limits_in_note[sys,n])):
                raise ArithmeticError('a vertex exceeds its published Hilbert–Schmidt bound')
            M=getattr(args,sys+str(n))
            q=args.size*n//2
            # N^-4 times each trace; Cauchy controls X_y, not four
            # separate factors of the unscaled inverse.
            m,e,x,t=(h[s] for s in ['m','e','x','t'])
            b=(3 if sys=='v' else 2)*M*e+M*M*(m*m+4*q*m*x+2*q*q*x*x+2*q*t*x)
            total+=(1 if sys=='v' else 2)*b
            print('N',n,sys,'normalized HS ceilings',h,'M',M,'density price',b,flush=True)
    tail=64*total/(F(7,2)**args.size-8)
    print('sum of contour prices',total,'size',args.size,'absolute error upper nanounits',
          -((-tail.numerator*10**9)//tail.denominator),flush=True)
    limits()


if __name__=='__main__': main()
