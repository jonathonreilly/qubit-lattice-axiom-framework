"""Directed quadrature for the fine paired vertex in the rooted vector trace.

Use the numeric lock and the guard specified in the report. A table contains
only complete, weighted tensor-node intervals and can be resumed.
"""
import argparse
from collections import Counter
import ctypes as ct
from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations_with_replacement, product
from math import factorial, prod
from pathlib import Path

import numpy as np

from row1906_charged_rows import limits
from row1906_grid import stored
from row1906_moments import stage
from row1906_shell import P, roots
from stencil import DEN

SCALE = 10**12


def x_table(n, m):
    if n*m//3 > 256:
        from row1906_ghost_bulk import phases
        return np.ascontiguousarray(phases(n,m)[:,0], dtype=np.int64)
    # One component error at most 2^-138. Integer nearest has error <= 1/2.
    angles = roots(n*m//3)
    return np.array([round(F((2*P-2*r)*(1<<46), P)) for r,_ in angles], dtype=np.int64)


def order(x):
    a,b,c=x
    return 1-(a+b+c)/6+(a*b+a*c+b*c)/27-a*b*c/108


def rational_corner():
    """Compressed flat inverse at all k_i=pi, ternary cell; exact rationals."""
    n=3
    a_sum=F(0)
    Z=np.zeros((5,5), dtype=object)
    Z[4,4]=F(1)
    V=np.zeros((5,5), dtype=object)
    for v0 in product((1,2,1), repeat=4):
        v=list(map(F,v0))
        x=[u*u for u in v]
        a=sum(x)
        w=prod(1-z/3 for z in x)
        u=[v[i]*order(x[:i]+x[i+1:])/3 for i in range(4)]
        for i in range(4):
            col=np.array([2*u[i]+(2*w/v[i] if j==i else 0)
                          for j in range(4)]+[v[i]], dtype=object)/9
            entry=np.outer(col,col)/a
            Z-=entry
            e=(18-a+x[i])/12
            V+=e*entry/a
            a_sum+=e/a
    # Solve the 5 by 5 border by exact ordinary elimination.
    aug=np.hstack((Z,V))
    for j in range(5):
        pivot=next(i for i in range(j,5) if aug[i,j])
        aug[[j,pivot]]=aug[[pivot,j]]
        aug[j]/=aug[j,j]
        for i in range(5):
            if i!=j:
                aug[i]-=aug[i,j]*aug[j]
    return (a_sum+sum(aug[i,5+i] for i in range(5)))/n**4


def cell_corner(residue):
    """Check the rational answer on the original antiperiodic cell modulo p.

    No alias formula is used. Build the full 329-row fine-site, unit-row
    and rooted-gradient matrix, invert it, and trace spatial translations.
    """
    p=65521
    coords=list(product(range(-1,2),repeat=4))
    site={x:i for i,x in enumerate(coords)}
    n=4*len(coords)
    V=np.zeros((n+5,n+5),dtype=np.int64)
    E=np.zeros((n,n),dtype=np.int64)
    def fold(x):
        q=tuple((a+1)//3 for a in x)
        return site[tuple(a-3*b for a,b in zip(x,q))], (-1 if sum(q)%2 else 1)
    for t,x in enumerate(coords):
        for mu in range(4):
            i=4*t+mu
            V[i,i]=8
            E[i,i]=12
            for nu in range(4):
                for h in (-1,1):
                    y=list(x); y[nu]+=h
                    s,sign=fold(y)
                    V[i,4*s+mu]-=sign
                    if nu!=mu: E[i,4*s+mu]+=sign
            y=list(x); y[mu]+=1
            t1,sign=fold(y)
            V[i,n+4]=int(x==(0,)*4)-sign*int(t1==site[(0,)*4])
    V[n+4,:n]=V[:n,n+4]
    V[n+4,n+4]=1
    for mu in range(4):
        for (x,nu),vals in stage(mu,1).items():
            t,sign=fold(x)
            V[n+mu,4*t+nu]+=vals[0]*sign
    V[n:n+4,:n]=V[n:n+4,:n]*pow(DEN,-1,p)%p
    V[:n,n:n+4]=V[n:n+4,:n].T
    aug=np.hstack((V%p,np.eye(n+5,dtype=np.int64)))
    for j in range(n+5):
        if j%16==0: limits()
        candidates=np.flatnonzero(aug[j:,j])
        if not len(candidates): raise ArithmeticError('singular modular oracle')
        i=j+int(candidates[0])
        aug[[j,i]]=aug[[i,j]]
        aug[j]=(aug[j]*pow(int(aug[j,j]),-1,p))%p
        factors=aug[:,j].copy()
        factors[j]=0
        aug=(aug-factors[:,None]*aug[j])%p
    value=int(np.sum(E*aug[:n,n+5:n+5+n].T))*pow(12*81,-1,p)%p
    if value!=residue.numerator*pow(residue.denominator,-1,p)%p:
        raise ArithmeticError('original-cell trace and compressed trace disagree')
    return value


def rounded(bounds):
    lo,hi=bounds
    return lo.numerator*SCALE//lo.denominator,-((-hi.numerator*SCALE)//hi.denominator)


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('size',type=int)
    ap.add_argument('--library',type=Path,required=True)
    ap.add_argument('--table',type=Path,required=True)
    ap.add_argument('--corner',action='store_true')
    args=ap.parse_args()
    m=args.size
    if m<4 or m>168 or m%4: ap.error('choose a multiple of four, 4 to 168')
    limits()
    fn=ct.CDLL(str(args.library.resolve())).fine_pair
    arr=lambda dtype: np.ctypeslib.ndpointer(dtype=dtype,flags='C_CONTIGUOUS')
    fn.argtypes=[ct.c_int,ct.c_int,arr(np.int32),arr(np.int64),arr(np.float64)]
    fn.restype=ct.c_int
    def calc(n,k,tab):
        output=np.empty(2,dtype=np.float64)
        err=fn(n,len(tab),np.asarray(k,dtype=np.int32),tab,output)
        if err: raise ArithmeticError(f'interval kernel failed {err} at {n}, {k}')
        return tuple(F.from_float(float(z)) for z in output)
    if args.corner:
        exact=rational_corner()
        measured=calc(3,(1,)*4,x_table(3,1))
        if not measured[0]<=exact<=measured[1]:
            raise ArithmeticError('directed interval missed the rational corner')
        print('N=3 corner',exact,'full-cell residue modulo 65521',cell_corner(exact),flush=True)
    tabs={n:x_table(n,m) for n in (3,9)}
    src=Path(__file__).resolve()
    signature=sha256(src.read_bytes()+src.with_suffix('.c').read_bytes()+args.library.read_bytes()).hexdigest()
    points=list(combinations_with_replacement(range(1,m,2),4))
    head=f'# row1920 fine paired response H9 H3 size={m} scale={SCALE} producer={signature}'
    start,total,_=stored(args.table,head,points,())
    with args.table.open('a',encoding='ascii') as out:
        for j in range(start,len(points)):
            limits()
            k=points[j]
            weight=24//prod(factorial(v) for v in Counter(k).values())
            row=[weight*a for n in (9,3) for a in rounded(calc(n,k,tabs[n]))]
            out.write(' '.join(map(str,(*k,*row)))+'\n')
            if j%64==0: out.flush()
            total=[a+b for a,b in zip(total,row)]
            if (j+1)%10000==0: print('saved',j+1,'of',len(points),flush=True)
    divisor=(m//2)**4*SCALE
    a,b,c,d=(F(v,divisor) for v in total)
    print('size',m,'representatives',len(points),'weighted endpoint sums',*total,'divisor',divisor)
    print('fine paired finite sum in trillionths',*rounded((a-d,b-c)),flush=True)
    limits()


if __name__=='__main__':
    main()
