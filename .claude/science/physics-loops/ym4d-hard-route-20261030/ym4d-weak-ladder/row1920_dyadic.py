"""Fully integer interval replay of the affine tensor sum.

The floating inverse is an arbitrary guess. Quantized integers are accepted
only after an exact Neumann-residual inequality. All evidence thereafter
uses integers, including the endpoint sums and the inverse enclosure.
"""
import argparse
import ctypes as ct
from fractions import Fraction
from hashlib import sha256
from itertools import combinations_with_replacement
from pathlib import Path

import numpy as np

from row1906_charged_rows import limits
from row1920_regular import AverageTransform, aliases, cut_list
from row1920_vector import MULT, SCALE, SLOTS, UNIT, WORDS, outward, phase_table

B = 1<<44
RATIO = UNIT//B


class Fixed:
    def __init__(self,c,r=0):
        self.c=np.asarray(c,dtype=object)
        self.r=np.broadcast_to(np.asarray(r,dtype=object),self.c.shape)

    @classmethod
    def bounds(cls,lo,hi):
        lo=np.asarray(lo,dtype=object);hi=np.asarray(hi,dtype=object)
        c=(lo+hi)//2
        return cls(c,hi-c)

    def __add__(self,b): return Fixed(self.c+b.c,self.r+b.r)
    def neg(self): return Fixed(-self.c,self.r)
    @property
    def T(self): return Fixed(self.c.T,self.r.T)

    def __matmul__(self,b):
        p=self.c@b.c
        e=np.abs(self.c)@b.r+self.r@(np.abs(b.c)+b.r)
        return Fixed.bounds((p-e)//B,-((-(p+e))//B))

    def trace(self): return Fixed(np.trace(self.c),np.trace(self.r))
    def scaled(self,t): return Fixed(t*self.c,abs(t)*self.r)
    def ends(self,n=1): return Fraction(int(self.c-self.r),n*B),Fraction(int(self.c+self.r),n*B)


def inv(a):
    candidate=np.linalg.inv(np.asarray(a.c,dtype=float)/B)
    y=np.array([[round(float(z)*B) for z in row] for row in candidate],dtype=object)
    yb=Fixed(y)
    n=len(y)
    residue=Fixed(np.eye(n,dtype=int)*B)+(a@yb).neg()
    d=np.abs(residue.c)+residue.r
    q=max(np.sum(d,axis=1))
    if not 0<=q<B: raise ArithmeticError(f'integer inverse verification failed: {q}/{B}')
    def high_product(a,b): return -((-(a@b))//B)
    g=high_product(np.abs(y),d)
    h=high_product(g,d)
    t=high_product(h,d)
    # Remaining powers have row sum bounded by ||t||_infty/(1-q/B).
    tail=-((-(np.sum(t,axis=1)*B))//(B-q))
    return Fixed(y,g+h+tail[:,None])


def dyad_table(i,tab,component):
    v=tab[i % len(tab),component]
    return np.stack(((v-1)//RATIO,-((-(v+1))//RATIO)),axis=-1)


def mixed_tables(t,k,m):
    n=t.n
    k=np.asarray(k,dtype=np.int32)
    phase=phase_table(4*n*m)
    u={s:np.zeros((n**4,6,d,w,2),dtype=np.int64) for s,d,w in [('v',4,5),('g',1,1)]}
    centre=np.empty(n**4,dtype=np.int64)
    for sys,j,i,mu,ax,rot,den,err,pos,co in t.groups:
        im=ct.c_int64()
        ret=t.num(n,len(phase),k,phase,len(pos),pos,co,den,ax,rot,centre,ct.byref(im))
        if ret or im.value>err: raise ArithmeticError('integer stencil transform failed')
        if int(centre.min()) < -(1<<62) or int(centre.max()) > (1<<62) or err>1<<60:
            raise ArithmeticError('unsafe rescaling of dyadic centres')
        v=-centre if j==4 else centre
        u[sys][:,j,i,mu,0]=(v-err)//RATIO
        u[sys][:,j,i,mu,1]=-((-(v+err))//RATIO)
    index=k+2*m*aliases(n)
    q=np.ascontiguousarray(np.concatenate([dyad_table(index,phase,1),dyad_table(index,phase,0),
                                           dyad_table(2*index,phase,1)],axis=1))
    return u,q


SEGMENTS=sorted({min(w,w[::-1]) for full in WORDS for i in range(len(full))
                 for d in range(1,len(full)+1) for w in [(full+full)[i:i+d]]})
DESCRIPTORS=np.array([[len(w),*(SLOTS.index(s) for s in w),*([0]*(4-len(w)))]
                      for w in SEGMENTS],dtype=np.int32)


def system(fn,n,u,trig):
    dirs,width=u.shape[2:4]
    k=dirs+width
    out=np.empty((1+len(SEGMENTS),k,k,2),dtype=np.int64)
    pure=np.empty((5,2),dtype=np.int64)
    ret=fn(n,dirs,width,len(SEGMENTS),DESCRIPTORS,trig,u,out,pure)
    if ret: raise ArithmeticError(f'dyadic high-alias kernel rejected a bound ({ret})')
    x=inv(Fixed.bounds(out[0,:,:,0],out[0,:,:,1]))
    z={w:Fixed.bounds(out[j,:,:,0],out[j,:,:,1]) for j,w in enumerate(SEGMENTS,1)}
    cache={}
    def pull(w):
        if w not in cache:
            v=z[w] if w in z else z[w[::-1]].T.scaled((-1)**w.count('m'))
            cache[w]=x@v
        return cache[w]
    words=[]
    for j,w in enumerate(WORDS):
        ans=Fixed.bounds(pure[j,0],pure[j,1])
        loop=w+w
        for seq in cut_list(len(w)):
            parts=[pull(loop[a:b]) for a,b in zip(seq,seq[1:])]
            t=parts[0]
            for p in parts[1:]: t=t@p
            ans=ans+t.trace()
        words.append(ans)
    return words


def setup(lib):
    arx=lambda d:np.ctypeslib.ndpointer(dtype=d,flags='C_CONTIGUOUS')
    f=lib.dyadic_words
    f.argtypes=[ct.c_int]*4+[arx(np.int32)]+[arx(np.int64)]*4
    f.restype=ct.c_int
    return f


def at(trans,f,k,m):
    vals=[]
    for n,t in trans.items():
        raw,trig=mixed_tables(t,k,m)
        v=system(f,n,raw['v'],trig);g=system(f,n,raw['g'],trig)
        vals.append([(a+b.scaled(-2)).ends(n**4) for a,b in zip(v,g)])
    out=[]
    for (a,b),(c,d),s in zip(vals[0],vals[1],MULT):
        u,h=s*(a-d),s*(b-c)
        out.append((min(u,h),max(u,h)))
    return out


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('size',type=int)
    ap.add_argument('--transform',type=Path,required=True)
    ap.add_argument('--arithmetic',type=Path,required=True)
    ap.add_argument('--table',type=Path,required=True)
    ap.add_argument('--point',type=int,nargs=4)
    args=ap.parse_args()
    m=args.size
    if not 1<=m<=42 or (m>1 and m%2): ap.error('choose one or an even size through 42')
    limits()
    tl=ct.CDLL(str(args.transform.resolve()))
    f=setup(ct.CDLL(str(args.arithmetic.resolve())))
    trans={n:AverageTransform(n,tl) for n in (3,9)}
    fix=-2*(trans[3].log_second/81-trans[9].log_second/6561)
    pair=list(combinations_with_replacement(range(1,m+1,2),2))
    points=[x+y for x in pair for y in pair]
    if args.point: points=[tuple(args.point)]
    root=Path(__file__).resolve().parent
    src=b''.join((root/x).read_bytes() for x in ['row1920_dyadic.c','row1920_dyadic.py',
                 'row1920_transform.c','row1920_regular.py','row1920_average.py','row1920_vector.py'])
    sig=sha256(src+args.transform.read_bytes()+args.arithmetic.read_bytes()).hexdigest()
    head=f'# exact dyadic m={m} B={B} scale={SCALE} producer={sig}'
    total=[0]*10
    start=0
    if args.table.exists():
        with args.table.open(encoding='ascii') as h:
            if h.readline().rstrip()!=head: raise ValueError('stale dyadic table')
            for line in h:
                v=list(map(int,line.split()))
                if len(v)!=14 or tuple(v[:4])!=points[start]: raise ValueError('bad dyadic row')
                total=[a+b for a,b in zip(total,v[4:])]
                start+=1
    else: args.table.write_text(head+'\n',encoding='ascii')
    with args.table.open('a',encoding='ascii') as out:
        for j,k in enumerate(points[start:],start):
            limits()
            w=1 if args.point else (1+(k[0]!=k[1]))*(1+(k[2]!=k[3]))
            v=[w*h for ab in at(trans,f,k,m) for h in outward(ab)]
            out.write(' '.join(map(str,(*k,*v)))+'\n')
            out.flush()
            total=[a+b for a,b in zip(total,v)]
            if j<2 or (j+1)%50==0: print('saved',j+1,'of',len(points),flush=True)
    den=SCALE*(1 if args.point else ((m+1)//2)**4)
    p=(fix+Fraction(sum(total[::2]),den),fix+Fraction(sum(total[1::2]),den))
    print('divisor',den,'five exact directed endpoint pairs',*total,flush=True)
    print('integer charged finite nanounits',*outward(p),flush=True)
    limits()


if __name__=='__main__': main()
