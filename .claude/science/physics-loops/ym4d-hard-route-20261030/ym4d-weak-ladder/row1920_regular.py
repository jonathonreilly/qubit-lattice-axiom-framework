"""Full charged determinant in the block-average site gauge of the note."""
import argparse
import ctypes as ct
from fractions import Fraction
from functools import lru_cache
from hashlib import sha256
from itertools import combinations_with_replacement, product
from pathlib import Path

import numpy as np

from row1906_charged_rows import limits
from row1920_average import rows
from row1920_vector import (Ball, MULT, SCALE, SLOTS, TINY, U, UNIT, WORDS,
                            asball, cball, inverse, outward, phase_table)


def transform_binding(lib):
    arr=lambda d: np.ctypeslib.ndpointer(dtype=d,flags='C_CONTIGUOUS')
    f=lib.row_symbol
    f.argtypes=[ct.c_int,ct.c_int,arr(np.int32),arr(np.int64),ct.c_int,
                arr(np.int32),arr(np.int64),ct.c_int64,ct.c_int,ct.c_int,
                arr(np.int64),ct.POINTER(ct.c_int64)]
    f.restype=ct.c_int
    return f


class AverageTransform:
    def __init__(self,n,lib):
        self.n=n
        self.num=transform_binding(lib)
        coarse,den,grad,site,pden,self.log_second=rows(n)
        self.groups=[]
        for mu,st in enumerate(coarse):
            for i in range(4):
                self.prepare('v',mu,i,mu,i,st,den,False)
        for i in range(4):
            self.prepare('v',4,i,-1,i,grad,pden,True)
        self.prepare('g',0,0,-1,-1,{(z,-1):v for z,v in site.items()},pden,False)

    def prepare(self,system,output,column,output_axis,input_axis,st,den,odd):
        n=self.n
        d=16*den*n*n
        a=[]
        parity={}
        for (z,i),(f0,f1,f2) in st.items():
            if i!=input_axis: continue
            r=tuple(2*z[j]+int(input_axis==j)-n*int(output_axis==j) for j in range(4))
            phi4=(r[0]+2*n*int(output_axis==0))*r[1]
            coeff=(16*f0,8*r[0]*f0,8*r[1]*f0,-4*r[0]*r[1]*f0,
                   16*f1-4*phi4*f0,16*f2+8*phi4*f1-phi4*phi4*f0)
            res=sum((z[j]%n)*n**(3-j) for j in range(4))
            a.append((r,res,coeff))
            parity[r]=coeff
        for r,v in parity.items():
            other=parity.get(tuple(-z for z in r),(0,)*6)
            if other!=tuple((-x if (odd!=(j in (1,2))) else x) for j,x in enumerate(v)):
                raise ArithmeticError(f'inversion of {system},{n},{output},{column},{r}')
        for j in range(6):
            sel=[((*r,res),v[j]) for r,res,v in a if v[j]]
            if not sel: continue
            bases,co=zip(*sel)
            norm=(sum(abs(v) for v in co)+d-1)//d
            err=16*norm+3*(min(len(co),n**4)+n**3+n*n+n+3)
            rot=int(j in (1,2))-int(odd)
            self.groups.append((system,j,column,output,input_axis,rot,d,err,
                                np.asarray(bases,dtype=np.int32),np.asarray(co,dtype=np.int64)))

    def at(self,k,m):
        n=self.n
        k=np.asarray(k,dtype=np.int32)
        phase=phase_table(4*n*m)
        arrays={s:np.zeros((2,6,n**4,nd,nb)) for s,nd,nb in [('v',4,5),('g',1,1)]}
        out=np.empty(n**4,dtype=np.int64)
        for s,j,i,mu,ax,rot,den,err,pos,co in self.groups:
            im=ct.c_int64()
            ret=self.num(n,len(phase),k,phase,len(pos),pos,co,den,ax,rot,out,ct.byref(im))
            if ret or im.value>err:
                raise ArithmeticError(f'average transform failed {s},{n},{j},{i},{mu},{ret},{im.value},{err}')
            v=out*(1.0/UNIT)
            arrays[s][0,j,:,i,mu]=-v if j==4 else v
            arrays[s][1,j,:,i,mu]=((err/UNIT)+2*U*np.abs(v)+TINY)*(1+4*U)
        return {s:{key:Ball(a[0,j],a[1,j]) for j,key in enumerate(SLOTS)} for s,a in arrays.items()}


def gram(a,b):
    w=a.v.shape[-1]
    # Short blocks keep the upper bound for roundoff in each dot product
    # independent of the total number of fine links.
    a=a.reshape(-1,w)
    b=b.reshape(-1,w)
    cut=96*(len(a.v)//96)
    if not cut:
        return a.T@b
    inner=a[:cut].reshape(-1,96,w).T@b[:cut].reshape(-1,96,w)
    guard=(16*len(inner.v)+32)*U
    ans=Ball(inner.v.sum(axis=0),
             (inner.e.sum(axis=0)+guard*np.abs(inner.v).sum(axis=0)+TINY)*(1+guard))
    return ans+a[cut:].T@b[cut:] if cut<len(a.v) else ans


@lru_cache(maxsize=2)
def aliases(n):
    return np.array(list(product(range(n),repeat=4)),dtype=np.int32)


class MatrixWords:
    def __init__(self,n,k,m,u):
        self.n=n
        vol=n**4
        self.u=u
        self.dirs,self.width=u['s'].v.shape[-2:]
        self.order=self.dirs+self.width
        self.part=slice(self.dirs,None)
        bdr=(self.part,self.part)
        ind=np.asarray(k,dtype=np.int32)+2*m*aliases(n)
        tab=phase_table(4*n*m)
        si,co=cball(ind,tab,1),cball(ind,tab,0)
        self.spin=-4*co[:,0]*co[:,1]
        self.off=2*si[:,0]*si[:,1]
        self.dia={'s':4*sum(si[:,j]*si[:,j] for j in range(4)),
                  'x':2*cball(2*ind[:,0],tab,1),'y':2*cball(2*ind[:,1],tab,1)}
        self.d=self.dia['s'][1:].reciprocal()
        self.c={}
        for s in SLOTS:
            low=Ball(np.zeros((self.dirs,self.dirs)))
            if s in self.dia: low=self.dia[s][0]*np.eye(self.dirs)
            if self.dirs==4 and s=='m':
                low=low.put((0,1),self.spin[0]).put((1,0),-self.spin[0])
            if self.dirs==4 and s=='e':
                low=low.put((0,0),-2).put((1,1),-2).put((0,1),self.off[0]).put((1,0),self.off[0])
            a=Ball(np.zeros((self.order,self.order)))
            a=a.put((slice(0,self.dirs),slice(0,self.dirs)),low)
            val=u[s][0]
            a=a.put((slice(0,self.dirs),self.part),val)
            a=a.put((self.part,slice(0,self.dirs)),-val.T if s=='m' else val.T)
            if self.dirs==4 and s=='s': a=a.put((-1,-1),1)
            self.c[s]=a
        self.j=-self.d[:,None,None]*u['s'][1:]
        knot=self.c['s'].put(bdr,self.c['s'][bdr]+gram(u['s'][1:],self.j))
        self.x=inverse(knot)
        self.pulls={s:self.apply(s,self.j)+u[s][1:] for s in SLOTS if s!='s'}
        self.segs={}

    def apply(self,s,b):
        if s in self.dia: return self.dia[s][1:,None,None]*b
        o=Ball(np.zeros_like(b.v))
        if self.dirs==1 or s=='t': return o
        if s=='m':
            h=self.spin[1:,None]
            return o.put((slice(None),0),h*b[:,1]).put((slice(None),1),-h*b[:,0])
        if s=='e':
            h=self.off[1:,None]
            return o.put((slice(None),0),-2*b[:,0]+h*b[:,1]).put((slice(None),1),h*b[:,0]-2*b[:,1])
        raise ValueError(s)

    def segment(self,word):
        if word in self.segs: return self.segs[word]
        p=(self.part,self.part)
        s=word[0]
        sign=-1 if s=='m' else 1
        if len(word)==1:
            corr=gram(self.j,self.pulls[s])+sign*gram(self.u[s][1:],self.j)
            a=self.c[s].put(p,self.c[s][p]+corr)
        else:
            b=self.pulls[word[-1]]
            for t in reversed(word[1:-1]): b=self.apply(t,self.d[:,None,None]*b)
            corr=sign*gram(self.pulls[s],self.d[:,None,None]*b)
            a=Ball(np.zeros((self.order,self.order))).put(p,corr)
        val=self.x@a
        self.segs[word]=val
        return val

    def uncut(self,word):
        if self.dirs==4 and word=='e': return -4*self.d.sum()
        if self.dirs==4 and word=='mm':
            a=self.d*self.spin[1:]
            return -2*(a*a).sum()
        if word=='xyxy':
            a=self.d*self.dia['x'][1:]*self.d*self.dia['y'][1:]
            return self.dirs*(a*a).sum()
        return asball(0)

    def word(self,w):
        result=self.uncut(w)
        loop=w+w
        for cuts in cut_list(len(w)):
            parts=[self.segment(loop[j:k]) for j,k in zip(cuts,cuts[1:])]
            a=parts[0]
            for b in parts[1:]: a=a@b
            result=result+a.trace()
        return result*asball(self.n**4).reciprocal()


@lru_cache(maxsize=4)
def cut_list(p):
    out=[]
    for m in range(1,1<<p):
        cuts=[j for j in range(p) if m & (1<<j)]
        out.append(cuts+[p+cuts[0]])
    return out


def run_point(trans,k,m):
    vals=[]
    for n,t in trans.items():
        u=t.at(k,m)
        v=MatrixWords(n,k,m,u['v'])
        g=MatrixWords(n,k,m,u['g'])
        vals.append([v.word(w)-2*g.word(w) for w in WORDS])
    return [f*(a-b) for a,b,f in zip(vals[0],vals[1],MULT)]


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('size',type=int)
    ap.add_argument('--library',required=True,type=Path)
    ap.add_argument('--table',required=True,type=Path)
    ap.add_argument('--point',nargs=4,type=int)
    args=ap.parse_args()
    m=args.size
    if (m!=1 and m%2) or not 1<=m<=42: ap.error('size must be 1 or an even integer up to 42')
    limits()
    lib=ct.CDLL(str(args.library.resolve()))
    trans={n:AverageTransform(n,lib) for n in (3,9)}
    fix=-2*(trans[3].log_second/3**4-trans[9].log_second/9**4)
    print('log w second derivatives',trans[3].log_second,trans[9].log_second,'charged difference correction',fix,flush=True)
    pair=list(combinations_with_replacement(range(1,m+1,2),2))
    points=[x+y for x in pair for y in pair]
    if args.point: points=[tuple(args.point)]
    directory=Path(__file__).resolve().parent
    bits=b''.join((directory/f).read_bytes() for f in ('row1920_regular.py','row1920_vector.py',
                   'row1920_average.py','row1920_transform.c'))
    tag=sha256(bits+args.library.read_bytes()).hexdigest()
    header=f'# average-site charged determinant m={m} scale={SCALE} producer={tag}'
    total=[0]*10
    start=0
    if args.table.exists():
        with args.table.open(encoding='ascii') as src:
            if src.readline().rstrip()!=header: raise ValueError('stale table')
            for j,line in enumerate(src):
                v=list(map(int,line.split()))
                if len(v)!=14 or tuple(v[:4])!=points[j]: raise ValueError('bad saved row')
                total=[a+b for a,b in zip(total,v[4:])]
                start+=1
    else: args.table.write_text(header+'\n',encoding='ascii')
    with args.table.open('a',encoding='ascii') as out:
        for j,k in enumerate(points[start:],start):
            limits()
            w=1 if args.point else (1+(k[0]!=k[1]))*(1+(k[2]!=k[3]))
            v=[w*a for b in run_point(trans,k,m) for a in outward(b.endpoints())]
            out.write(' '.join(map(str,(*k,*v)))+'\n')
            out.flush()
            total=[a+b for a,b in zip(total,v)]
            if j<2 or (j+1)%25==0: print('saved',j+1,'of',len(points),*k,flush=True)
    div=(1 if args.point else ((m+1)//2)**4)*SCALE
    lower,upper=Fraction(sum(total[::2]),div)+fix,Fraction(sum(total[1::2]),div)+fix
    print('denominator',div,'five signed endpoint pairs',*total)
    print('complete charged finite nanounits',*outward((lower,upper)),flush=True)
    limits()


if __name__=='__main__': main()
