"""Exploratory exact arithmetic. Kernel replay separately. e = dim reg eps."""
from fractions import Fraction as F
from itertools import product
import os, resource
assert os.getpriority(os.PRIO_PROCESS,0)>0 and os.environ["OPENBLAS_NUM_THREADS"]==os.environ["OMP_NUM_THREADS"]=="1"
def add(a,b):return tuple(i+j for i,j in zip(a,b))
def neg(a):return tuple(-i for i in a)
def sub(a,b):return add(a,neg(b))
P,K,L=(1,0,0),(0,1,0),(0,0,1)
M,N,E=sub(P,K), sub(P,L), sub(K,L)
def LL(a,b,p,q,h,j):
    return [(1,[(a,b),(h,p),(j,q)]),(-1,[(a,q),(h,p),(j,b)]),
            (-1,[(p,b),(h,a),(j,q)]),(1,[(p,q),(h,a),(j,b)])]
def b(a,b,c,p,q,r):
    return [(1,[(a,b),(c,sub(q,p))]),(1,[(b,c),(a,sub(r,q))]),(1,[(c,a),(b,sub(p,r))])]
def t(a,b,c,p,q,r,h,j):
    return LL(a,c,p,b,h,j)+LL(b,a,q,c,h,j)+LL(c,b,r,a,h,j)
def reduce(edges):
    loops=0
    pairs=[]
    while edges:
        i,j = edges.pop()
        if type(i)!=int and type(j)!=int:
            pairs.append((i,j))
            continue
        if type(i)!=int:i,j=j,i
        if i==j:
            loops+=1
            continue
        assert sum(z.count(i) for z in edges)==1
        edges=[tuple(j if k==i else k for k in z) for z in edges]
    return loops,pairs
# H = 8 times 2T.T
h1,h2,h3,h4=5,6,7,8
H=[(8,[(5,7),(6,8)]),(8,[(5,8),(6,7)]),(-8,[(5,6),(7,8)]),('D',[(5,6),(7,8)])]
left=LL(0,2,K,M,5,6)
right=LL(1,3,L,N,7,8)
graphs={'free':[left,LL(0,2,K,M,7,8)],
 'x':[left,right,b(0,1,4,neg(K),L,E),b(2,3,4,M,neg(N),E)],
 'q':[left,right,[(2,[(0,2),(1,3)]),(-1,[(0,3),(1,2)]),(-1,[(0,1),(2,3)])]],
 'm':[t(0,1,2,L,E,M,5,6),b(0,1,3,L,E,neg(K)),LL(2,3,M,neg(K),7,8)],
 's':[t(0,1,2,L,E,M,5,6),t(0,1,2,L,E,M,7,8)]}
def contract(vs):
    out=[]
    for combo in product(*vs,H):
        coeff=1
        edges=[]
        extra=0
        for c,es in combo:
            if c=='D': extra=1
            else: coeff*=c
            edges+=es
        n, ps=reduce(edges)
        out.append((coeff,n+extra,ps))
    return out
def dot(u,v):
    a,b,c=u
    x,y,z=v
    return (2*a*x+(b*x+a*y)+(c*x+a*z), 2*b*y+b*x+a*y+b*z+c*y,-(b*x+a*y),2*c*z+c*x+a*z+b*z+c*y,-(c*x+a*z),-(b*z+c*y))
raw={key:contract(gs) for key,gs in graphs.items()}
def polynomial(terms):
    poly={}
    for c,n,ps in terms:
        for I in product(*[[(i,w) for i,w in enumerate(dot(u,v)) if w!=0] for u,v in ps]):
            factor=c
            for i,w in I:factor*=w
            m=''.join(sorted(' ABCDE'[i] for i,w in I)).strip()
            poly[m]=poly.get(m,[0]*5)
            poly[m][n]+=factor
    return {m:ns for m,ns in sorted(poly.items()) if any(ns)}
polys = {k:polynomial(ts) for k,ts in raw.items()}
def combine():
    result={}
    for name,shift,fac in [('x','',6),('q','E',-6),('m','D',-24),('s','AD',8)]:
        for m,cs in polys[name].items():
            mon=''.join(sorted(m+shift))
            result[mon]=[a+fac*b for a,b in zip(result.get(mon,[0]*5),cs)]
    return {m:ns for m,ns in sorted(result.items()) if any(ns)}
def even_orbit(m):
    return min(''.join(sorted(m.translate(str.maketrans('ABCDE',p+'E')))) for p in ['ABCD','CDAB','BADC','DCBA'])
def relevant(m):
    return set(m)<=set('E') or set(m)<=set('AD') or set(m)<=set('BC')
def total(poly):
    out={}
    for m,c in poly.items():
        if not relevant(m):continue
        mm=even_orbit(m)
        out[mm]=[a+b for a,b in zip(out.get(mm,[0]*5),c)]
    return out
def jets(c):
    return sum(x*4**i for i,x in enumerate(c)),sum(-2*i*x*4**(i-1) for i,x in enumerate(c) if i)
if __name__=='__main__':
    for k,p in polys.items():
        print(k,len(raw[k]),len(p),max(a for _,a,_ in raw[k]))
        for m,c in p.items():
            if relevant(m):print('-',m,c,jets(c))
    print('combined 192 N')
    for m,c in total(combine()).items():print(m,c,jets(c))
    print('niceness',os.getpriority(os.PRIO_PROCESS,0),'peak RSS bytes', resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)

