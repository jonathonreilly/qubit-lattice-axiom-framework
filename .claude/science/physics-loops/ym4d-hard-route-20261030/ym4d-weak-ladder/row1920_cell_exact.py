"""Exact antiperiodic ternary cell oracle, in the original spatial link basis.

Build the Wilson Hessian by plaquettes, add gradients by incident stars, and
differentiate the straight transport of each spatial entry. No Fourier vertex
or cyclic-cut evaluation is used to obtain the rational trace words.
"""
import argparse
import ctypes as ct
from collections import defaultdict
from fractions import Fraction as F
from functools import reduce
from itertools import product
from math import gcd, lcm
from pathlib import Path

import numpy as np

from row1906_charged_rows import angle, limits, phase, shift
from row1920_average import rows
from row1920_regular import AverageTransform, MatrixWords
from row1920_vector import MULT, SLOTS, WORDS

COORDS=list(product(range(-1,2),repeat=4))
INDEX={x:i for i,x in enumerate(COORDS)}


def integer_product(a,b):
    shape=(a.shape[0],b.shape[1])
    if not a.size or not b.size: return np.zeros(shape,dtype=object)
    sa=np.count_nonzero(a);sb=np.count_nonzero(b)
    if not sa or not sb: return np.zeros(shape,dtype=object)
    if sb*b.shape[0]<b.size*12:
        z=np.zeros(shape,dtype=object)
        for j,k in zip(*np.nonzero(b)):
            z[:,k]+=a[:,j]*b[j,k]
        return z
    if sa*a.shape[1]<a.size*12:
        return integer_product(b.T,a.T).T
    bits=25
    mask=(1<<bits)-1
    if a.shape[1]*mask*mask >= (1<<63): raise ArithmeticError('limb dot overflows signed 64 bits')
    def limbs(v):
        sign=np.asarray(np.sign(v),dtype=np.int64)
        absolute=np.abs(v)
        top=int(absolute.max()).bit_length()
        return [np.asarray((absolute>>i)&mask,dtype=np.int64)*sign
                for i in range(0,top,bits)]
    al,bl=limbs(a),limbs(b)
    z=np.zeros(shape,dtype=object)
    for i,x in enumerate(al):
        for j,y in enumerate(bl):
            limits()
            p=x@y
            z+=np.asarray(p,dtype=object)*(1<<(bits*(i+j)))
    return z


class Matrix:
    def __init__(self,a,den=1):
        if den<=0: raise ArithmeticError('positive denominator required')
        a=np.asarray(a,dtype=object)
        common=int(den)
        for x in a.flat:
            common=gcd(common,int(x))
            if common==1: break
        self.a=a if common==1 else a//common
        self.d=den//common

    @classmethod
    def fractions(cls,arr):
        d=reduce(lcm,(v.denominator for v in arr.flat),1)
        return cls(np.vectorize(lambda v:v.numerator*(d//v.denominator),otypes=[object])(arr),d)

    def __getitem__(self,pos): return Matrix(self.a[pos],self.d)
    def __neg__(self): return Matrix(-self.a,self.d)
    def __add__(self,b): return Matrix(self.a*b.d+b.a*self.d,self.d*b.d)
    def __sub__(self,b): return self+-b
    def __matmul__(self,b): return Matrix(integer_product(self.a,b.a),self.d*b.d)
    @property
    def T(self): return Matrix(self.a.T,self.d)
    def trace(self): return F(int(np.trace(self.a)),self.d)
    def trprod(self,b): return F(int(np.sum(self.a*b.a.T)),self.d*b.d)


def vstack(a,b):
    return Matrix(np.vstack((a.a*b.d,b.a*a.d)),a.d*b.d)


def identity(n): return Matrix(np.eye(n,dtype=int))


def inverse_small(m):
    n=len(m.a)
    aug=np.empty((n,2*n),dtype=object)
    for i in range(n):
        for j in range(n):
            aug[i,j]=F(m.a[i,j],m.d);aug[i,n+j]=F(int(i==j))
    for j in range(n):
        k=next(h for h in range(j,n) if aug[h,j])
        aug[[k,j]]=aug[[j,k]]
        aug[j]/=aug[j,j]
        for h in range(n):
            if h!=j: aug[h]-=aug[h,j]*aug[j]
    return Matrix.fractions(aug[:,n:])


def fold(z):
    wraps=tuple((t+1)//3 for t in z)
    rep=tuple(t-3*w for t,w in zip(z,wraps))
    return INDEX[rep], -1 if sum(wraps)%2 else 1


def site(z):
    k,sign=fold(z)
    return k,sign,tuple(2*x for x in z)


def bond(z,i):
    k,sign=fold(z)
    return 4*k+i,sign,tuple(2*x+int(i==j) for j,x in enumerate(z))


class Spatial:
    def __init__(self,n):
        self.n=n
        self.data={s:defaultdict(F) for s in SLOTS}

    def add(self,u,v,jet,w=1,reversed_entry=False):
        r,rs,up=u;c,cs,vp=v
        h=tuple(b-a for a,b in zip(up,vp))
        phi=F((up[0]+vp[0])*h[1],4)
        a,b,e=jet
        values=(a,F(h[0],2)*a,F(h[1],2)*a,-F(h[0]*h[1],4)*a,
                b-phi*a,e+2*phi*b-phi*phi*a)
        coeff=w*rs*cs
        for name,value in zip(SLOTS,values):
            if value:
                self.data[name][r,c]+=coeff*value
                if reversed_entry:
                    self.data[name][c,r]+=coeff*value*(-1 if name in ('x','y','m') else 1)

    def matrices(self):
        out={}
        for name,a in self.data.items():
            d=reduce(lcm,(v.denominator for v in a.values()),1)
            z=np.zeros((self.n,self.n),dtype=object)
            for key,v in a.items(): z[key]=v.numerator*(d//v.denominator)
            out[name]=Matrix(z,d)
        return out


def spatial_cells():
    V=Spatial(329);G=Spatial(82)
    zero=(0,)*4
    for z in COORDS:
        limits()
        for a in range(4):
            for b in range(a+1,4):
                pos,total=z,0
                edges=[]
                for mu,sg in ((a,1),(b,1),(a,-1),(b,-1)):
                    base=pos if sg>0 else shift(pos,mu,-1)
                    ang=angle(base,mu,1)
                    edges.append((bond(base,mu),sg,2*total+sg*ang))
                    total+=sg*ang
                    pos=shift(pos,mu,sg)
                for j,(u,sg,pref) in enumerate(edges):
                    V.add(u,u,(1,0,-total*total))
                    for v,sh,other in edges[j+1:]:
                        V.add(u,v,phase(other-pref-total),sg*sh,True)
        star=[]
        for i in range(4):
            left=shift(z,i,-1);right=shift(z,i,1);ang=angle(z,i,1)
            star.extend(((bond(z,i),1,-ang),(bond(left,i),-1,angle(left,i,1))))
            a,b=site(z),site(right)
            G.add(a,a,phase(0));G.add(b,b,phase(0))
            G.add(a,b,phase(2*ang),-1,True)
        for u,sg,power in star:
            for v,sh,other in star:
                V.add(u,v,phase(power-other),sg*sh)
    coarse,den,grad,ps,pden,_=rows(3)
    for mu,st in enumerate(coarse):
        out=(324+mu,1,tuple(3*int(j==mu) for j in range(4)))
        for (z,i),jet in st.items():
            V.add(out,bond(z,i),jet,F(1,den),True)
    out=(328,1,zero)
    V.add(out,out,phase(0))
    for (z,i),jet in grad.items(): V.add(out,bond(z,i),jet,F(1,pden),True)
    for z,jet in ps.items(): G.add((81,1,zero),site(z),jet,F(1,pden),True)
    return V.matrices(),G.matrices()


def free_inverse(a):
    vals=(4,7,10,13,16)
    poly=[1]
    for eig in vals:
        nxt=[0]*(len(poly)+1)
        for j,v in enumerate(poly): nxt[j]+=eig*v;nxt[j+1]-=v
        poly=nxt
    ans=Matrix(np.zeros_like(a.a))
    I=identity(len(a.a))
    for j in range(len(poly)-1,0,-1):
        ans=ans@a-Matrix(poly[j]*I.a)
    inv=Matrix(ans.a,ans.d*poly[0])
    check=a@inv
    if not np.array_equal(check.a,check.d*I.a): raise ArithmeticError('free inverse failed')
    return inv


def bordered_inverse(s,g):
    n=len(g.a);outer=len(s.a)-n
    u=s[:n,n:];bottom=s[n:,n:]
    q=g@u
    small=inverse_small(bottom-u.T@q)
    j=vstack(-q,identity(outer))
    base=np.zeros_like(s.a);base[:n,:n]=g.a
    x=Matrix(base,g.d)+j@small@j.T
    chk=s@x
    if not np.array_equal(chk.a,chk.d*identity(len(s.a)).a): raise ArithmeticError('full inverse failed')
    return x


def words(raw,free):
    x=bordered_inverse(raw['s'],free)
    u={s:x@raw[s] for s in SLOTS if s!='s'}
    pair=u['y']@u['x']
    n=81
    # x and y in this real spatial basis omit i. A single pair gives -1.
    return [u['e'].trace()/n,u['m'].trprod(u['m'])/n,-u['m'].trprod(pair)/n,
            pair.trprod(pair)/n,-u['t'].trprod(pair)/n]


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--library',type=Path,required=True)
    args=ap.parse_args()
    limits()
    v,g=spatial_cells()
    a=g['s'][:81,:81]
    kin=v['s'][:324,:324]
    if not np.array_equal(kin.a*a.d,np.kron(a.a,np.eye(4,dtype=int))*kin.d):
        raise ArithmeticError('Wilson plus gradient failed to give the free Laplacian')
    phi=free_inverse(a)
    direct={'g':words(g,phi),'v':words(v,Matrix(np.kron(phi.a,np.eye(4,dtype=int)),phi.d))}
    tr=AverageTransform(3,ct.CDLL(str(args.library.resolve())))
    mixed=tr.at((1,)*4,1)
    for sys in ('v','g'):
        compare=MatrixWords(3,(1,)*4,1,mixed[sys])
        for w,r in zip(WORDS,direct[sys]):
            a,b=compare.word(w).endpoints()
            if not a<=r<=b:
                raise ArithmeticError(f'dense spatial rational missed by {sys},{w}: {r}, [{a},{b}]')
            print(sys,w,r,flush=True)
    total=sum(t*(a-2*b) for t,a,b in zip(MULT,direct['v'],direct['g']))-2*tr.log_second/81
    print('exact complete three-cell charged corner',total,flush=True)
    limits()


if __name__=='__main__': main()
