"""Interval evaluation of the five affine trace words in eq. (7).

Run with the numeric lease and guard described in the note. The only matrix
inverse call proposes nine-row centres. An outward residual certifies them.
"""
import argparse
import ctypes as ct
from fractions import Fraction
from functools import lru_cache
from hashlib import sha256
from itertools import combinations_with_replacement, product
from pathlib import Path

import numpy as np

from row1906_charged_rows import DEN, limits, origin_row, composite_row
from row1906_shell import roots, P

UNIT = 1 << 50
SCALE = 10**9
U = 2.0**-52
TINY = 2.0**-1000
WORDS = ('e', 'mm', 'myx', 'xyxy', 'tyx')
MULT = (1, 1, -4, 2, -2)
SLOTS = ('s', 'x', 'y', 't', 'm', 'e')


class Ball:
    """Binary64 rectangular real intervals in centre/radius form."""
    def __init__(self, v, e=0.0):
        self.v = np.asarray(v, dtype=np.float64)
        self.e = np.broadcast_to(np.asarray(e, dtype=np.float64), self.v.shape)

    def __getitem__(self, pos):
        return Ball(self.v[pos], self.e[pos])

    @property
    def T(self):
        return Ball(self.v.swapaxes(-1,-2), self.e.swapaxes(-1,-2))

    def __neg__(self):
        return Ball(-self.v, self.e)

    def __add__(self, other):
        b = asball(other)
        v = self.v+b.v
        e = self.e+b.e + 4*U*(np.abs(self.v)+np.abs(b.v)) + TINY
        return Ball(v, e*(1+16*U))

    __radd__ = __add__

    def __sub__(self, other):
        return self + -asball(other)

    def __mul__(self, other):
        b = asball(other)
        v = self.v*b.v
        e = ((np.abs(self.v)+self.e)*b.e
             + self.e*np.abs(b.v) + 4*U*np.abs(v) + TINY)
        return Ball(v, e*(1+16*U))

    __rmul__ = __mul__

    def __matmul__(self, other):
        b = asball(other)
        n = self.v.shape[-1]
        guard = (16*n+32)*U
        v = self.v @ b.v
        av, bv = np.abs(self.v), np.abs(b.v)
        e = av @ b.e + self.e @ (bv+b.e) + guard*(av @ bv) + TINY
        return Ball(v, e*(1+guard))

    def reciprocal(self):
        lower = np.nextafter(np.abs(self.v)-self.e, -np.inf)
        if np.any(lower <= 0):
            raise ArithmeticError('divisor contains zero')
        v = 1.0/self.v
        e = np.abs(v)*(self.e/lower + 4*U) + TINY
        return Ball(v, e*(1+16*U))

    def reshape(self, *shape):
        return Ball(self.v.reshape(*shape), self.e.reshape(*shape))

    def sum(self):
        guard = (16*self.v.size+32)*U
        return Ball(self.v.sum(), (self.e.sum()+guard*np.abs(self.v).sum()+TINY)*(1+guard))

    def trace(self):
        return Ball(np.diag(self.v), np.diag(self.e)).sum()

    def put(self, pos, other):
        v, e = self.v.copy(), self.e.copy()
        b = asball(other)
        v[pos], e[pos] = b.v, b.e
        return Ball(v, e)

    def endpoints(self):
        lo = float(np.nextafter(self.v-self.e,-np.inf))
        hi = float(np.nextafter(self.v+self.e,np.inf))
        if not np.isfinite(lo) or not np.isfinite(hi) or lo > hi:
            raise ArithmeticError('nonfinite or reversed enclosure')
        return Fraction.from_float(lo), Fraction.from_float(hi)


def asball(value):
    return value if isinstance(value, Ball) else Ball(value)


def cball(indices, table, axis):
    c = table[indices % len(table),axis]
    return Ball(c*(1.0/UNIT), (1.0/UNIT)+2*U)


def inverse(mat):
    n = mat.v.shape[0]
    approximate = np.linalg.inv(mat.v)
    r = Ball(np.eye(n))-mat@Ball(approximate)
    abs_r = (np.abs(r.v)+r.e+TINY)*(1+4*U)
    guard = 1+64*n*U
    q = abs_r.sum(axis=1).max()*guard
    if not q < 0.5:
        raise ArithmeticError(f'inverse residual too large: {q}')
    g = (np.abs(approximate) @ abs_r + TINY)*guard
    h = (g @ abs_r + TINY)*guard
    tail = ((h @ abs_r).sum(axis=1)*guard*guard)[:,None]/(1-q)
    return Ball(approximate,(g+h+tail+TINY)*guard)


def scale_int(v, scale):
    v = int(v)
    return v*scale


@lru_cache(maxsize=4)
def phase_table(period):
    if period % 6:
        raise ValueError('a root period divisible by six is required')
    if period//6 > 256:
        raise ValueError('period exceeds the root-table implementation')
    lim = roots(period//6)
    return np.array([(round(Fraction(r*UNIT,P)), round(Fraction(i*UNIT,P)))
                     for r,i in lim],dtype=np.int64)


class Transform:
    def __init__(self, n, lib):
        self.n = n
        self.fn = lib.row_symbol
        arr = lambda dtype: np.ctypeslib.ndpointer(dtype=dtype,flags='C_CONTIGUOUS')
        self.fn.argtypes = [ct.c_int,ct.c_int,arr(np.int32),arr(np.int64),ct.c_int,
                            arr(np.int32),arr(np.int64),ct.c_int64,ct.c_int,ct.c_int,
                            arr(np.int64),ct.POINTER(ct.c_int64)]
        self.fn.restype = ct.c_int
        self.row = []
        self.den = 16*(DEN if n==3 else DEN*DEN)*n*n
        for mu in range(4):
            st = origin_row(mu,1) if n==3 else composite_row(mu)
            for i in range(4):
                bases, co, parity = [], [], {}
                for (z,nu),(f0,f1,f2) in st.items():
                    if nu!=i:
                        continue
                    r = tuple(2*z[j]+int(i==j)-n*int(mu==j) for j in range(4))
                    phi4 = (2*n*int(mu==0)+r[0])*r[1]
                    coeff = (16*f0,8*r[0]*f0,8*r[1]*f0,-4*r[0]*r[1]*f0,
                             16*f1-4*phi4*f0,16*f2+8*phi4*f1-phi4*phi4*f0)
                    residue = sum((z[j]%n)*n**(3-j) for j in range(4))
                    bases.append((*r,residue))
                    co.append(coeff)
                    parity[r]=coeff
                for r,vals in parity.items():
                    twin=parity.get(tuple(-u for u in r),(0,)*6)
                    if twin!=tuple(-v if j in (1,2) else v for j,v in enumerate(vals)):
                        raise ArithmeticError(f'broken intrinsic row inversion at {n},{mu},{i},{r}')
                pos=np.ascontiguousarray(bases,dtype=np.int32).reshape(-1,5)
                coeff=np.ascontiguousarray(np.asarray(co,dtype=np.int64).reshape(-1,6).T)
                self.row.append((mu,i,pos,coeff))

    def at(self,k,m):
        n,vol=self.n,self.n**4
        period=4*n*m
        phase=phase_table(period)
        k=np.asarray(k,dtype=np.int32)
        v=np.zeros((6,vol,4,4))
        e=np.zeros_like(v)
        out=np.zeros(vol,dtype=np.int64)
        for mu,i,pos,slots in self.row:
            for t,coeff in enumerate(slots):
                if not np.any(coeff):
                    continue
                norm=(sum(abs(int(a)) for a in coeff)+self.den-1)//self.den
                occupied=int(np.count_nonzero(coeff))
                err=16*norm+3*(min(occupied,vol)+n**3+n*n+n+3)
                imag=ct.c_int64()
                ret=self.fn(n,period,k,phase,len(pos),pos,coeff,self.den,i,
                            int(t in (1,2)),out,ct.byref(imag))
                if ret or imag.value>err:
                    raise ArithmeticError(f'row transform failed: {n},{mu},{i},{t},{ret},{imag.value},{err}')
                val=out*(1.0/UNIT)
                v[t,:,i,mu]=val
                e[t,:,i,mu]=((err/UNIT)+2*U*np.abs(val)+TINY)*(1+4*U)
        # Rows store the upper (fine-to-coarse) block. P1/i is skew.
        v[4]*=-1
        return {s:Ball(v[t],e[t]) for t,s in enumerate(SLOTS)}


def pack(items):
    return Ball(np.stack([b.v for b in items],axis=-1),
                np.stack([b.e for b in items],axis=-1))


def join_border(a, rootcol):
    return Ball(np.concatenate((a.v,rootcol.v[:,:,None]),axis=2),
                np.concatenate((a.e,rootcol.e[:,:,None]),axis=2))


def gram(a,b):
    return a.reshape(-1,5).T @ b.reshape(-1,5)


class Words:
    def __init__(self, transform, k, m):
        self.n = n = transform.n
        vol = n**4
        phase = phase_table(4*n*m)
        aliases = np.array(list(product(range(n),repeat=4)),dtype=np.int32)
        ind = np.array(k,dtype=np.int32)+2*m*aliases
        sine = cball(ind,phase,1)
        cosine = cball(ind,phase,0)
        finev = sine*2
        finea = sum(finev[:,j]*finev[:,j] for j in range(4))
        self.spin = -4*cosine[:,0]*cosine[:,1]
        self.dia = {'s':finea,'x':2*cball(2*ind[:,0],phase,1),
                    'y':2*cball(2*ind[:,1],phase,1)}
        self.off = 2*sine[:,0]*sine[:,1]
        self.d = self.dia['s'][1:].reciprocal()
        zeros = Ball(np.zeros((vol,4)))
        r={s:zeros for s in SLOTS}
        invnorm=asball(n*n).reciprocal()
        r['s']=finev*invnorm
        for t,j in [('x',0),('y',1)]:
            r[t]=zeros.put((slice(None),j),cosine[:,j]*invnorm)
        lower=transform.at(k,m)
        self.u={s:join_border(b,r[s]) for s,b in lower.items()}
        self.c={}
        for s in SLOTS:
            low=self.lowmatrix(s)
            border=Ball(np.zeros((9,9))).put((slice(0,4),slice(0,4)),low)
            b=self.u[s][0]
            border=border.put((slice(0,4),slice(4,9)),b)
            border=border.put((slice(4,9),slice(0,4)), -b.T if s=='m' else b.T)
            if s=='s':
                border=border.put((8,8),1)
            self.c[s]=border
        self.j=-self.d[:,None,None]*self.u['s'][1:]
        k9=self.c['s'].put((slice(4,9),slice(4,9)),
                   self.c['s'][4:,4:]+gram(self.u['s'][1:],self.j))
        self.zinv=inverse(k9)
        self.pulls={s:self.apply(s,self.j)+self.u[s][1:] for s in SLOTS if s!='s'}
        self.cache={}

    def lowmatrix(self,s):
        if s in self.dia:
            return self.dia[s][0]*np.eye(4)
        a=Ball(np.zeros((4,4)))
        if s=='m':
            return a.put((0,1),self.spin[0]).put((1,0),-self.spin[0])
        if s=='e':
            return a.put((0,0),-2).put((1,1),-2).put((0,1),self.off[0]).put((1,0),self.off[0])
        return a

    def apply(self,s,b):
        if s in self.dia:
            return self.dia[s][1:,None,None]*b
        result=Ball(np.zeros_like(b.v))
        if s=='m':
            spin=self.spin[1:,None]
            return result.put((slice(None),0),spin*b[:,1]).put((slice(None),1),-spin*b[:,0])
        if s=='e':
            off=self.off[1:,None]
            return result.put((slice(None),0),-2*b[:,0]+off*b[:,1]).put((slice(None),1),off*b[:,0]-2*b[:,1])
        return result

    def segment(self,word):
        if word in self.cache:
            return self.cache[word]
        s=word[0]
        sign=-1 if s=='m' else 1
        if len(word)==1:
            block=gram(self.j,self.pulls[s])+sign*gram(self.u[s][1:],self.j)
            z=self.c[s].put((slice(4,9),slice(4,9)),self.c[s][4:,4:]+block)
        else:
            b=self.pulls[word[-1]]
            for t in reversed(word[1:-1]):
                b=self.apply(t,self.d[:,None,None]*b)
            block=sign*gram(self.pulls[s],self.d[:,None,None]*b)
            z=Ball(np.zeros((9,9))).put((slice(4,9),slice(4,9)),block)
        result=self.zinv@z
        self.cache[word]=result
        return result

    def uncut(self,word):
        if word=='e':
            return -4*self.d.sum()
        if word=='mm':
            a=self.d*self.spin[1:]
            return -2*(a*a).sum()
        if word=='xyxy':
            a=self.d*self.dia['x'][1:]*self.d*self.dia['y'][1:]
            return 4*(a*a).sum()
        return asball(0)

    def traceword(self,word):
        p=len(word)
        result=self.uncut(word)
        for mask in range(1,1<<p):
            cuts=[j for j in range(p) if mask & (1<<j)]
            loop=word+word
            starts=cuts+[cuts[0]+p]
            parts=[self.segment(loop[j:k]) for j,k in zip(starts,starts[1:])]
            a=parts[0]
            for b in parts[1:]:
                a=a@b
            result=result+a.trace()
        return result*asball(self.n**4).reciprocal()

    def dense_check(self):
        if self.n!=3:
            raise ValueError('dense check limited to the ternary cell')
        full={}
        vol=self.n**4
        order=4*vol+5
        for s in SLOTS:
            mat=Ball(np.zeros((order,order)))
            # Populate the full fine and root/row matrices without the cut expansion.
            for j in range(vol):
                block=self.lowmatrix(s) if j==0 else Ball(np.zeros((4,4)))
                if j and s in self.dia:
                    block=self.dia[s][j]*np.eye(4)
                if j and s=='m':
                    block=block.put((0,1),self.spin[j]).put((1,0),-self.spin[j])
                if j and s=='e':
                    block=block.put((0,0),-2).put((1,1),-2).put((0,1),self.off[j]).put((1,0),self.off[j])
                pos=slice(4*j,4*j+4)
                mat=mat.put((pos,pos),block)
            b=self.u[s].reshape(-1,5)
            mat=mat.put((slice(0,-5),slice(-5,None)),b)
            mat=mat.put((slice(-5,None),slice(0,-5)),-b.T if s=='m' else b.T)
            if s=='s': mat=mat.put((-1,-1),1)
            full[s]=mat
        inv=inverse(full['s'])
        v={s:inv@full[s] for s in SLOTS if s!='s'}
        for word in WORDS:
            a=v[word[0]]
            for s in word[1:]: a=a@v[s]
            low,high=(a.trace()*asball(vol).reciprocal()).endpoints()
            l,h=self.traceword(word).endpoints()
            if l>high or h<low:
                raise ArithmeticError(f'dense trace check failed for {word}')
            print('dense check',word,*(str(x) for x in outward((max(l,low),min(h,high)))),flush=True)


def outward(pair):
    lo,hi=pair
    return lo.numerator*SCALE//lo.denominator,-((-hi.numerator*SCALE)//hi.denominator)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('size',type=int)
    parser.add_argument('--library',required=True,type=Path)
    parser.add_argument('--table',required=True,type=Path)
    parser.add_argument('--dense',action='store_true')
    parser.add_argument('--point',nargs=4,type=int)
    args=parser.parse_args()
    m=args.size
    if m<1 or m>42 or (m>1 and m%2): parser.error('use size 1 or an even size up to 42')
    limits()
    lib=ct.CDLL(str(args.library.resolve()))
    transforms={n:Transform(n,lib) for n in (3,9)}
    pair=list(combinations_with_replacement(range(1,m+1,2),2))
    points=[tuple(x+y) for x in pair for y in pair]
    if args.point:
        points=[tuple(args.point)]
    src=Path(__file__).resolve()
    std=sha256(src.read_bytes()+src.with_name('row1920_transform.c').read_bytes()
               +args.library.read_bytes()).hexdigest()
    head=f'# affine vector m={m} scale={SCALE} code={std}'
    start=0
    total=[0]*10
    if args.table.exists():
        with args.table.open(encoding='ascii') as saved:
            if saved.readline().rstrip()!=head: raise ValueError('stale table')
            for j,line in enumerate(saved):
                vals=list(map(int,line.split()))
                if len(vals)!=14 or j>=len(points) or tuple(vals[:4])!=points[j]:
                    raise ValueError('incomplete or mismatched table')
                total=[a+b for a,b in zip(total,vals[4:])]
                start=j+1
    else:
        args.table.write_text(head+'\n',encoding='ascii')
    with args.table.open('a',encoding='ascii') as out:
        for j,k in enumerate(points[start:],start):
            limits()
            cells={n:Words(tr,k,m) for n,tr in transforms.items()}
            if args.dense and j==start: cells[3].dense_check()
            weight=(1+(k[0]!=k[1]))*(1+(k[2]!=k[3]))
            if args.point: weight=1
            vals=[]
            for word,f in zip(WORDS,MULT):
                num=f*(cells[3].traceword(word)-cells[9].traceword(word))
                vals.extend(weight*h for h in outward(num.endpoints()))
            out.write(' '.join(map(str,(*k,*vals)))+'\n')
            out.flush()
            total=[a+b for a,b in zip(total,vals)]
            if j<2 or (j+1)%25==0:
                print('saved',j+1,'of',len(points),*k,flush=True)
    div=1 if args.point else ((m+1)//2)**4
    overall=outward((Fraction(sum(total[::2]),div*SCALE), Fraction(sum(total[1::2]),div*SCALE)))
    print('sizes',m,'divisor',div*SCALE,'five weighted word endpoint pairs',*total)
    print('complete vector finite nanounits',*overall,flush=True)
    limits()


if __name__=='__main__':
    main()
