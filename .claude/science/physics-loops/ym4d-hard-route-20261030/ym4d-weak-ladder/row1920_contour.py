"""Uniform complex one-axis bound for the average-gauge flat inverses.

The real angular domain is covered by dyadic boxes. Only completed boxes
are accepted. Each inverse proposal is certified by a positive entrywise
supersolution of the residual inequality.
"""
import argparse
import ctypes as ct
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations_with_replacement
from hashlib import sha256
from math import factorial, isqrt
from pathlib import Path

import numpy as np

from row1906_charged_rows import limits
from row1920_vector import TINY, U


def up(x): return np.nextafter(x,np.inf)
def down(x): return np.nextafter(x,-np.inf)
def mod1(z): return up(np.abs(z.real)+np.abs(z.imag))
def inflate(x): return up((x+TINY)*(1+128*U))


class Disc:
    def __init__(self,z,e=0):
        self.z=np.asarray(z,dtype=np.complex128)
        self.e=np.broadcast_to(np.asarray(e,dtype=np.float64),self.z.shape)

    @classmethod
    def rectangle(cls,p):
        a,b,c,d=(np.asarray(p[...,j]) for j in range(4))
        re=(a+b)/2
        im=(c+d)/2
        er=up(np.maximum(up(re-a),up(b-re))+np.maximum(up(im-c),up(d-im)))
        return cls(re+1j*im,er)

    def __getitem__(self,key): return Disc(self.z[key],self.e[key])
    def __neg__(self): return Disc(-self.z,self.e)
    def __add__(self,v):
        if not isinstance(v,Disc): v=Disc(v)
        return Disc(self.z+v.z,inflate(self.e+v.e+8*U*(mod1(self.z)+mod1(v.z))))
    __radd__=__add__
    def __sub__(self,v): return self+(-v)
    def __mul__(self,v):
        if not isinstance(v,Disc): v=Disc(v)
        a,b=mod1(self.z),mod1(v.z)
        return Disc(self.z*v.z,inflate((a+self.e)*v.e+self.e*b+16*U*a*b))
    __rmul__=__mul__
    def put(self,pos,v):
        if not isinstance(v,Disc): v=Disc(v)
        z,e=self.z.copy(),self.e.copy()
        z[pos],e[pos]=v.z,v.e
        return Disc(z,e)
    def diag(self): return Disc(np.diag(self.z),np.diag(self.e))
    @property
    def T(self): return Disc(self.z.T,self.e.T)
    def __matmul__(self,v):
        a,b=mod1(self.z),mod1(v.z)
        return Disc(self.z@v.z,inflate(a@v.e+self.e@(b+v.e)+128*U*(a@b)))


def certificate(mat):
    """Positive matrix upper bounding the modulus of the exact inverse."""
    n=len(mat.z)
    y=np.linalg.inv(mat.z)
    z=Disc(np.eye(n))-mat@Disc(y)
    d=inflate(mod1(z.z)+z.e)
    eye=np.eye(n)
    ay=mod1(y)
    try:
        sup=np.linalg.solve((eye-d).T,(ay+1e-9).T).T
    except np.linalg.LinAlgError:
        return None
    sup=up(sup*(1+1e-8)+1e-12)
    if np.any(sup<=0): return None
    # Every entry must dominate the exact right side. Positive slack in
    # all columns also gives the strict spectral-radius test.
    check=inflate(ay+sup@d)
    if not np.all(sup>=check): return None
    return np.minimum(sup,sup.T)


def host_mod_bound(mat,weights,n):
    inv=certificate(mat)
    if inv is None: return None
    scaled=inflate(weights[:,None]*inv*weights[None,:])
    # Symmetry gives the Euclidean operator bound by the largest row sum.
    return float(up(n*n/7 + 2*inflate(scaled.sum(axis=1)).max()))


@lru_cache(maxsize=4)
def pi_bounds():
    def atan(n):
        p=sum(F((-1)**j,(2*j+1)*n**(2*j+1)) for j in range(32))
        return p,p+F(1,65*n**65)
    a,b=atan(5);c,d=atan(239)
    return 16*a-4*d,16*b-4*c


@lru_cache(maxsize=32768)
def trig(j,period):
    """Sine and cosine at a rational turn, enclosed by rational Taylor."""
    h=j%period
    q=(8*h+period)//(2*period)
    f=F(2*h,period)-F(q,2)
    pl,ph=pi_bounds()
    # Keep the Taylor operand small by centering at a 70-bit dyadic.
    scale=1<<70
    x=F(round(scale*f*(ph+pl)/2),scale)
    err=abs(f)*(ph-pl)/2+F(1,2*scale)+F(1,factorial(27))
    co=sum((-1)**r*x**(2*r)/factorial(2*r) for r in range(14))
    si=sum((-1)**r*x**(2*r+1)/factorial(2*r+1) for r in range(14))
    for _ in range(q%4): co,si=-si,co
    return (float(down(float(si-err))),float(up(float(si+err))),
            float(down(float(co-err))),float(up(float(co+err))))


def hyper(n):
    # t=(7/2)^(1/(2N)). Integer powers determine its two dyadic bounds.
    scale=1<<65
    low,high=scale,2*scale
    while high-low>1:
        m=(low+high)//2
        if 2*m**(2*n)<=7*scale**(2*n): low=m
        else: high=m
    a,b=F(low,scale),F(high,scale)
    return np.array((down(float((a+1/b)/2)),up(float((b+1/a)/2)),
                     down(float((a-1/a)/2)),up(float((b-1/b)/2))))


class Cover:
    def __init__(self,n,level,lib,vcap,gcap):
        self.n=n
        self.grid=1<<level
        self.hyp=hyper(n)
        self.vcap=vcap
        self.gcap=gcap
        self.mom=lib.contour_moments
        self.ax=lib.contour_axis
        arr=np.ctypeslib.ndpointer(dtype=np.float64,flags='C_CONTIGUOUS')
        self.mom.argtypes=[ct.c_int,arr,arr]
        self.ax.argtypes=[ct.c_int,ct.c_int,arr,arr,arr]
        self.mom.restype=self.ax.restype=ct.c_int
        self.schur=lib.contour_schur
        self.schur.argtypes=[ct.c_int,arr,arr,arr]
        self.schur.restype=ct.c_int
        self.axial=lib.contour_axial
        self.axial.argtypes=[ct.c_int,arr,arr,arr,arr,arr]
        self.axial.restype=ct.c_int
        self.sample=lib.contour_sample
        self.sample.argtypes=[ct.c_int,arr,ct.c_double,arr]
        self.sample.restype=ct.c_int
        self.weights=np.array([n]*4+([15]*4+[37] if n==9 else [11]*4+[14]),dtype=float)
        self.gweights=np.array([n,12 if n==9 else 5],dtype=float)
        self.largest=np.zeros(2)

    @lru_cache(maxsize=8192)
    def axis(self,shift,l,r):
        n,grid=self.n,self.grid
        period=4*n*grid
        inp=[]
        # The angles of q/2 are in [0,pi]. Sine is maximal at pi/2,
        # and cosine decreases throughout this range.
        for h in range(n):
            a,b=l+2*grid*h,r+2*grid*h
            s,c=trig(a,period),trig(b,period)
            sm=1. if 4*a<=period<=4*b else max(s[1],c[1])
            inp.extend((max(0.,min(s[0],c[0])),sm,c[2],s[3]))
        out=np.empty((n,12),dtype=np.float64)
        v=self.hyp if shift else np.array([1.,1.,0.,0.])
        if self.ax(n,int(shift),np.array(inp),v,out): raise ArithmeticError('axis bound failed')
        return out

    @lru_cache(maxsize=8192)
    def window(self,l,r):
        n=self.n
        p=4*n*self.grid
        low=F(1);high=F(1)
        for s in range(1,(n+1)//2):
            low+=2*F.from_float(trig(2*s*r,p)[2])
            high+=2*F.from_float(trig(2*s*l,p)[3])
        return down(float(low/n)),up(float(high/n))

    @lru_cache(maxsize=4096)
    def coarse(self,l,r):
        n=self.n
        sg=trig(r,4*self.grid)[1]
        sf=max(0.,trig(l,4*n*self.grid)[0])
        # sinh(log(7/2)/2)^2 = 25/56. The fine hyperbolic sine is positive.
        high=F.from_float(sg)**2+F(25,56)
        low=n*n*(F.from_float(sf)**2+F.from_float(float(self.hyp[2]))**2)
        w=min(F(25,16),high/low)
        co=max(abs(trig(l,2*self.grid)[3]),abs(trig(r,2*self.grid)[2]))
        return np.array([up(float(w)),up(float(F(53,14)*F.from_float(co)))])

    @lru_cache(maxsize=8192)
    def samples(self,transverse):
        result=[]
        for l,r in [(self.grid//2,self.grid//2),(2*self.grid//3,(2*self.grid+2)//3)]:
            axes=np.stack([self.axis(False,*pair) for pair in ((l,r),*transverse)])
            b=np.empty(1)
            status=self.sample(self.n,axes,self.window(l,r)[0],b)
            if status: raise ArithmeticError('positive transverse sample failed')
            result.append(b[0])
        return result

    def check(self,box):
        n=self.n
        axis=np.stack([self.axis(j==0,*ab) for j,ab in enumerate(box)])
        m=np.empty((5,4),dtype=np.float64)
        if self.mom(n,axis,m): raise ArithmeticError('high moment bound failed')
        sharp=np.empty(2)
        err=self.schur(n,axis,m,sharp)
        if err==0 and sharp[0]<self.vcap and sharp[1]<self.gcap:
            self.largest=np.maximum(self.largest,sharp)
            return True
        if err not in (0,3): raise ArithmeticError('complex pivot calculation failed')
        win=np.array([self.window(*ab) for ab in box])
        extra=np.concatenate((self.coarse(*box[0]),self.samples(tuple(box[1:]))))
        ae=self.axial(n,axis,m,win,extra,sharp)
        if ae==0 and sharp[0]<self.vcap and sharp[1]<self.gcap:
            self.largest=np.maximum(self.largest,sharp)
            return True
        if ae not in (0,3): raise ArithmeticError('axial bound failed')
        b,e=Disc.rectangle(m[:1])[0],Disc.rectangle(m[1:])
        v=Disc.rectangle(axis[:,0,8:12])
        a=sum(Disc.rectangle(axis[j,0,:4]) for j in range(4))
        knot=Disc(np.zeros((9,9)))
        lo,co=slice(0,4),slice(4,8)
        knot=knot.put((lo,lo),a*np.eye(4)).put((lo,co),np.eye(4)).put((co,lo),np.eye(4))
        knot=knot.put((lo,8),v).put((8,lo),v).put((co,co),-e.diag())
        knot=knot.put((co,8),-b*v).put((8,co),-b*v).put((8,8),1)
        val=host_mod_bound(knot,self.weights,n)
        if val is None or val>=self.vcap: return False
        ghost=Disc(np.zeros((2,2))).put((0,0),a).put((0,1),1).put((1,0),1).put((1,1),-b)
        gv=host_mod_bound(ghost,self.gweights,n)
        if gv is None or gv>=self.gcap: return False
        self.largest=np.maximum(self.largest,[val,gv])
        return True


def canonical(box):
    return (box[0],*sorted(box[1:]))


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--library',required=True,type=Path)
    ap.add_argument('--n',type=int,choices=(3,9),required=True)
    ap.add_argument('--grid-bits',type=int,default=8)
    ap.add_argument('--base-bits',type=int,default=3)
    ap.add_argument('--receipt',type=Path)
    ap.add_argument('--first',type=int)
    ap.add_argument('--count',type=int)
    ap.add_argument('--vcap',type=int,default=1000000)
    ap.add_argument('--gcap',type=int,default=300000)
    args=ap.parse_args()
    limits()
    c=Cover(args.n,args.grid_bits,ct.CDLL(str(args.library.resolve())),args.vcap,args.gcap)
    m=1<<args.base_bits
    if m>c.grid or args.grid_bits>12 or args.base_bits<0: ap.error('invalid cover resolution')
    width=c.grid//m
    intervals=[(i*width,(i+1)*width) for i in range(m)]
    base=[(x,*t) for x in intervals for t in combinations_with_replacement(intervals,3)]
    first=0 if args.first is None else args.first
    count=len(base)-first if args.count is None else args.count
    if first<0 or count<1 or first+count>len(base): ap.error('invalid base slice')
    leaves=tests=0
    next_base=first
    if args.receipt:
        root=Path(__file__).resolve().parent
        sig=sha256(b''.join((root/f).read_bytes() for f in ('row1920_contour.py',
                      'row1920_contour.c','row1920_fine.c'))+args.library.read_bytes()).hexdigest()
        header=f'# cover {args.n} {args.grid_bits} {args.base_bits} {first} {count} {args.vcap} {args.gcap} {sig}'
        if args.receipt.exists():
            with args.receipt.open(encoding='ascii') as f:
                if f.readline().rstrip()!=header: raise ValueError('stale cover')
                for line in f:
                    i,leaves,tests,mv,mg=map(int,line.split())
                    if i!=next_base or not 0<mv<=args.vcap or not 0<mg<=args.gcap:
                        raise ValueError('invalid cover receipt')
                    c.largest=np.maximum(c.largest,[mv-1,mg-1])
                    next_base+=1
        else:
            args.receipt.write_text(header+'\n',encoding='ascii')
    for index in range(next_base,first+count):
        todo=[base[index]]
        known=set()
        while todo:
            limits()
            box=canonical(todo.pop())
            if box in known: continue
            known.add(box)
            tests+=1
            if c.check(box):
                leaves+=1
                continue
            sizes=[r-l for l,r in box]
            j=max(range(4),key=lambda i:sizes[i])
            if sizes[j]<=1: raise ArithmeticError(f'certificate resolution exceeded {box}')
            l,r=box[j]; h=(l+r)//2
            for sub in [(l,h),(h,r)]:
                todo.append(box[:j]+(sub,)+box[j+1:])
        if args.receipt:
            with args.receipt.open('a',encoding='ascii') as f:
                f.write(' '.join(map(str,[index,leaves,tests,*(int(x)+1 for x in c.largest)]))+'\n')
        if index==first or (index+1)%10==0:
            print('finished base',index+1,'of',len(base),'leaves',leaves,'tests',tests,
                  'inverse ceilings',*(int(v)+1 for v in c.largest),flush=True)
    print('complete base slice',first,count,'of',len(base),'leaves',leaves,'tests',tests,
          'inverse ceilings',*(int(v)+1 for v in c.largest),flush=True)
    limits()


if __name__=='__main__': main()
