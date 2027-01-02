"""Certified finite-deletion diagonals of a translation-invariant cylinder."""
from fractions import Fraction as F
from functools import lru_cache
from math import ceil
from local_certificate import leaf_defect, susceptibility,through_cap
from mass_certificate import SCALE as S, PRICE_SCALE as P
from child_delete import HUB,nb,canon,independent

GQ=10**9
def cycle_nb(k,wheel):
    if wheel: return nb(k)
    t,i=k
    return ((t-1,i),(t+1,i),(t,(i-1)%4),(t,(i+1)%4))

def make_greens(b,wheel,span=14):
    x=b/4
    D=x.denominator; N=x.numerator
    out=[]
    for src in ((0,HUB) if wheel else (0,)):
        tables=[]
        for upper in (False,True):
            def at(y,t,i):
                if upper:
                    t=t%(2*span);t=min(t,2*span-t)
                else:
                    t=abs(t)
                    if t>span: return 0
                return y[t][3 if i==HUB else min(i,4-i)]
            y=[[10*S if upper else 0 for i in range(4 if wheel else 3)] for t in range(span+1)]
            for _ in range(210):
                nxt=[]
                for t,line in enumerate(y):
                    row=[]
                    for label in ((0,1,2,HUB) if wheel else (0,1,2)):
                        summed=sum(at(y,u,j) for u,j in cycle_nb((t,label),wheel))
                        row.append(S*int(t==0 and label==src)+(N*summed+int(upper)*(D-1))//D)
                    nxt.append(row)
                if nxt==y: break
                y=nxt
            tables.append(y)
        out.append(tables)
    return out

def validate_greens(b,wheel,greens):
    x=b/4
    assert 6*x<1
    for ix,src in enumerate((0,HUB) if wheel else (0,)):
        low,high=greens[ix]; span=len(high)-1
        assert span>=6 and len(low)==len(high)
        for t in range(span+1):
            for i in range(5 if wheel else 4):
                col=3 if i==HUB else min(i,4-i)
                assert 0<=low[t][col]<=high[t][col]
                rhs=[S*int((t,i)==(0,src))]*2
                for u,j in cycle_nb((t,i),wheel):
                    k=3 if j==HUB else min(j,4-j)
                    if abs(u)<=span: rhs[0]+=x*low[abs(u)][k]
                    j0=u%(2*span)
                    rhs[1]+=x*high[min(j0,2*span-j0)][k]
                assert low[t][col]<=rhs[0] and high[t][col]>=rhs[1]

class Pricing:
    def __init__(self,b,wheel,greens,rounds=6,cut=4):
        validate_greens(b,wheel,greens)
        self.greens=greens;self.wheel=wheel;self.cut=cut;self.rounds=rounds;self.x=b/4
        D=leaf_defect(b); Ds=b*b*(b+F(3,4))**2/96
        self.d=[susceptibility(m,D) for m in range(5)]
        self.c=[F(1)]
        for m in range(1,5):
            n=m-1;err=b*b*n*D/(4*(1-n*D))
            assert 4*D<=F(1,16) and D+err<=F(1,16) and susceptibility(1,D,err)<=F(100,99)
            c=through_cap(b,m,self.d[n]*susceptibility(1,Ds,err))
            self.c.append(max(self.c[-1],c))
        self.memo={}
        self.cert={}
        self.directory={}

    def entry(self,k,j):
        ix=int(k[1]==HUB)
        col=3 if j[1]==HUB else min((j[1]-k[1])%4,(k[1]-j[1])%4) if not ix else 0
        d=abs(j[0]-k[0]); key=ix,col,d
        if key not in self.directory:
            lower,upper=self.greens[ix]
            span=len(upper)-1
            t=d%(2*span)
            self.directory[key]=(lower[d][col] if d<=span else 0,upper[min(t,2*span-t)][col])
        return self.directory[key]

    def mask(self,k,B):
        return sum(1<<idx for idx,j in enumerate(cycle_nb(k,self.wheel)) if j not in B)

    def cost(self,typ,B):
        # The order of B has no effect. Alternating lower/upper Jacobi
        # bounds enclose the first-hit weights, including the zero lower case.
        cache_key=typ,B
        if cache_key in self.memo: return self.memo[cache_key]
        j=(0,typ)
        mask=self.mask(j,B)
        al=[]
        if mask==0:
            val=ceil(P*self.x)
        else:
            m=independent(typ,mask) if self.wheel else mask.bit_count()
            g=[self.entry(i,j) for i in B]
            gram=[[self.entry(i,k) for k in B] for i in B]
            n=len(B)
            lo=[0]*n
            hi=[(GQ*y[1]+gram[i][i][0]-1)//gram[i][i][0] for i,y in enumerate(g)]
            for _ in range(self.rounds):
                lower=[max(lo[i],(GQ*g[i][0]-sum(hi[k]*gram[i][k][1] for k in range(n) if i!=k))
                                     //gram[i][i][1]) for i in range(n)]
                upper=[min(hi[i],(GQ*g[i][1]-sum(lower[k]*gram[i][k][0] for k in range(n) if i!=k)
                                       +gram[i][i][0]-1)//gram[i][i][0]) for i in range(n)]
                if (lo,hi)==(lower,upper):break
                lo,hi=lower,upper
            assert all(0<=a<=b for a,b in zip(lo,hi))
            # Any nonnegative choice of alpha gives an upper variational
            # diagonal. Only this final outward quadratic form is trusted.
            al=[(a+b)//2 for a,b in zip(lo,hi)]
            top=GQ**2*self.entry(j,j)[1]+sum(al[i]*al[k]*gram[i][k][1] for i in range(n) for k in range(n))
            top-=2*GQ*sum(a*y[0] for a,y in zip(al,g))
            u=F(top,GQ**2*S)
            rem=1-1/u-m*self.x**2
            J=max(self.d[m],self.c[m]) if self.wheel else self.c[m]
            assert 0<=rem and J*rem<1
            val=ceil(P*self.x*self.d[m]/(1-J*rem))
        width=5*(2*self.cut+1)
        raw=int(typ==HUB)*(1<<width)+sum(1<<(5*(t+self.cut)+i) for t,i in B)
        self.cert[raw]=val,al
        self.memo[cache_key]=val
        return val

    @lru_cache(maxsize=65536)
    def state(self,k,hist):
        t,i=k
        B=tuple((a-t,j) for a,j in hist if abs(a-t)<=self.cut)
        # Only the set matters. Rotate a normal source to zero. At the hub
        # choose either axial or circular reflection and retain the least tuple.
        def rot(v,q,s): return HUB if v==HUB else (s*(v-q))%4
        shifts=range(4) if i==HUB else (i,)
        options=(tuple(sorted((r*a,rot(j,q,s)) for a,j in B))
                 for q in shifts for r in (1,-1) for s in (1,-1))
        norm=min(options,key=lambda ar:sum(1<<(5*(a+self.cut)+j) for a,j in ar))
        return self.cost(HUB if i==HUB else 0,norm)

    def quote(self,k,hist,pin=None):
        upper=self.state(k,hist)
        if pin is None or pin==k or abs(k[0]-pin[0])>self.cut or pin in hist:
            return upper
        return min(upper,self.state(k,hist+(pin,)))

def as_tuple(a):
    return tuple(map(as_tuple,a)) if isinstance(a,list) else a

def cached_pricing(b,wheel,greens,rounds,cut):
    return _pricing(b,wheel,as_tuple(greens),rounds,cut)

@lru_cache(maxsize=2)
def _pricing(b,wheel,greens,rounds,cut):
    return Pricing(b,wheel,greens,rounds,cut)
