"""(1392): enumerate all nonbacktracking arc paths alpha_0..alpha_k on Z^4, classify maximal square runs strictly inside,
compare sum of A^{#2mod4} B^{#odd} with T(A)^k 1 ; test legality and mark change of hidden flips."""
import sys,os
from collections import defaultdict
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from geom import *
cache={}
def A_(l):
    if l not in cache: cache[l]=arcs(l)
    return cache[l]
# arc = (tail link, plaquette, head link, comps, kind)
def out(l): return [(l,)+a for a in A_(l)]
def ext(path):
    last=path[-1]
    return [path+[b] for b in out(last[2]) if b[1]!=last[1]]
def runs(path):
    """maximal runs of consecutive arcs in one square: list (start,end,site)"""
    R=[];i=0
    while i<len(path):
        k=path[i][4]
        if k[0]=='P': i+=1; continue
        j=i
        while j+1<len(path) and path[j+1][4]==k: j+=1
        R.append((i,j,k[1])); i=j+1
    return R
def mark(path):
    m=set()
    for a in path: m^=set(a[3])
    return frozenset(m)
def patch(v):
    m=set();seen=set()
    for i in range(4):
        for y in (v,shift(v,i,-1)):
            if colour(y,i) in SEL:
                for a in A_((y,i)):
                    if a[3]==('S',v) and a[0] not in seen:
                        seen.add(a[0]); m^=set(a[2])
    return frozenset(m)
def flip(path,i,j,newlen):
    """replace the run i..j (site v) by the run going the other way with newlen arcs, same entrance"""
    v=path[i][4][1]; ent=path[i][0]; first=path[i][1]
    cand=[b for b in out(ent) if b[4]==('S',v) and b[1]!=first]; assert len(cand)==1
    seq=[cand[0]]
    while len(seq)<newlen:
        c=[b for b in out(seq[-1][2]) if b[4]==('S',v) and b[1]!=seq[-1][1]]; assert len(c)==1
        seq.append(c[0])
    return path[:i]+seq+path[j+1:]
def legal(path):
    return all(path[k][2]==path[k+1][0] and path[k][1]!=path[k+1][1] for k in range(len(path)-1))
def Tmat(Apow,Bpow):
    pass
def tcount(k,start):
    """polynomial coefficients of (T^k 1)_start by dynamic programming: dict (a,b)->count, B on rows 1,3, A on row 2"""
    # state order P,1,2,3,4,I ; transitions (to, mult, da, db)
    row={0:[(0,1,0,0),(1,4,0,0)],1:[(0,2,0,1),(1,2,0,1),(2,1,0,0)],2:[(0,2,1,0),(1,2,1,0),(3,1,0,0)],3:[(0,2,0,1),(1,2,0,1),(4,1,0,0)],4:[(0,2,0,0),(1,3,0,0)],5:[(0,2,0,0),(1,2,0,0),(5,1,0,0)]}
    cur={(start,0,0):1}
    for _ in range(k):
        nx=defaultdict(int)
        for (s,a,b),c in cur.items():
            for (t,m,da,db) in row[s]: nx[t,a+da,b+db]+=c*m
        cur=nx
    res=defaultdict(int)
    for (s,a,b),c in cur.items(): res[a,b]+=c
    return dict(res)
l0=((4,4,4,4),[i for i in range(4) if colour((4,4,4,4),i) in SEL][0])
allok=True; flips=0
for kind,state in (('P',0),('S',5)):
    a0=[b for b in out(l0) if b[4][0]==kind][0]
    level=[[a0]]
    for k in range(0,8):
        res=defaultdict(int)
        for p in level:
            a=b=0
            for (i,j,v) in runs(p):
                if i>=1 and j<=len(p)-2:
                    n=j-i+1
                    if n%4==2: a+=1
                    elif n%2==1: b+=1
            res[a,b]+=1
        T=tcount(k,state)
        ok=dict(res)==T; allok&=ok
        print('start',kind,'k=%d paths=%d match=%s'%(k,len(level),ok), 'coeffs' if k<=5 else '', sorted(res.items()) if k<=5 else '')
        if 3<=k<=6:
            for p in level[::7]:
                for (i,j,v) in runs(p):
                    if i>=1 and j<=len(p)-2:
                        n=j-i+1; B=patch(v)
                        if n%4==2: alt=[n]
                        elif n%2==1: alt=[4*m+3-(n%4-1) for m in range(2)]  # other way round, same exit: n + newlen = 0 mod 4
                        else: continue
                        for nl in alt:
                            q=flip(p,i,j,nl)
                            assert legal(q) and q[0]==p[0] and q[-1]==p[-1] and q[i][0]==p[i][0]
                            assert q[i+nl-1][2]==p[j][2], 'exit'
                            # mark change: B_v iff parity class differs
                            cls=lambda m,s: None
                            diff=mark(q)^mark(p)
                            assert diff in (frozenset(),B)
                            if n%4==2: assert diff==B
                            else:
                                heavy=lambda L:L%8 in (1,7)
                                assert (diff==B)==(heavy(n)!=heavy(nl)),(n,nl)
                            flips+=1
        if k<7: level=[q for p in level for q in ext(p)]
print('all transfer-matrix counts agree with enumeration:',allok,'; flips tested:',flips)
