#!/usr/bin/env python3
"""
Replay of the proof of C.2, C.3, C.4 of text.md with ALL indices explicit.

A bound  X <= c * q^e  valid for every 0<q<=1/2 is the pair (c,e), c a Fraction, e an integer.
Sum rule: c1 q^e1 + c2 q^e2 <= (c1 + c2 2^-(e2-e1)) q^e1   (e2>=e1, q<=1/2).
Facts are stored in dictionaries keyed by the quantity (direction, box exponents); a lemma can be applied
only to facts which are already in the dictionary (KeyError otherwise) and each hypothesis is asserted.

The only input facts:  d_i[p at i ; p+1 at all j != i] <= (1/50) q^(2^p), p>=0      (Theorem 1).
"""
from fractions import Fraction as F
import sys
CLIP=3000
def half(n): return F(1, 1<<min(n,CLIP))
def rup(c):
    """exact as long as the fraction is small; otherwise round UP to ~100 bits"""
    num,den=c.numerator,c.denominator
    if num==0 or den.bit_length()<400: return c
    sh=max(0,den.bit_length()-num.bit_length()+100)
    return F(-((-(num<<sh))//den), 1<<sh)
class B:
    __slots__=('c','e')
    def __init__(s,c,e): s.c=rup(F(c)); s.e=e
    def __add__(s,o):
        if s.e>o.e: s,o=o,s
        return B(s.c+o.c*half(o.e-s.e), s.e)
    def mul(s,a): return B(s.c*F(a),s.e)
    def sq(s): return B(s.c*s.c,2*s.e)
    def sup(s): return s.c*half(s.e)          # sup over q<=1/2
    def le(s,C,E):                             # s <= C q^E for all q<=1/2 ?
        return s.e>=E and s.c*half(s.e-E)<=F(C)
    def __repr__(s): return "%.4g q^%d"%(float(s.c),s.e)
def E(a,i,t=1):
    a=list(a); a[i]+=t; return tuple(a)
TENTH=F(1,10); CENT=F(1,100)
E01=F('1.10517091807564772')      # >= e^0.1 (checked in constants.py)
stats={}
def used(name,arg):
    n,m=stats.get(name,(0,F(0))); stats[name]=(n+1,max(m,arg))

class Proof:
    def __init__(s,d,text_constants=True):
        s.dim=d; s.d={}; s.o={}; s.g={}; s.text=text_constants
    # ---------- input ----------
    def eps_fact(s,i,box):
        p=box[i]; assert p>=0 and all(box[j]==p+1 for j in range(s.dim) if j!=i), (i,box)
        s.put(s.d,(i,box),B(F(1,50),2**p))
    def put(s,dic,key,b):
        old=dic.get(key)
        # keep the first (text) fact unless the new one is better
        if old is None or b.le(old.c,old.e): dic[key]=b
    # ---------- lemmas ----------
    def L12b(s,i,box):
        b=s.d[(i,box)]; assert b.sup()<=TENTH; used('1.2(b)',b.sup()); return b.mul('0.54')
    def L12c(s,i,box):
        b=s.d[(i,box)]; assert b.sup()<=TENTH; used('1.2(c)',b.sup())
        r=b.sq().mul('0.6'); s.put(s.d,(i,E(box,i)),r); return r
    def L13(s,i,j,box):
        assert i!=j
        r=s.d[(i,box)].mul(2)+s.d[(j,E(box,i))]
        s.put(s.d,(i,E(box,j)),r); return r
    def C1a_g_from_o(s,box):
        b=s.o[box]; assert b.sup()<=F('0.08'); used('C.1(a) o<=.08',b.sup()); r=b.mul('2.2'); s.put(s.g,box,r); return r
    def C1a_o_from_g(s,box):
        s.put(s.o,box,s.g[box]); return s.g[box]
    def C1b(s,i,box):
        assert i in (0,1); r=s.L12b(i,box); s.put(s.o,box,r); return r
    def C1c(s,i,box):
        assert i in (0,1); dd=s.d[(i,box)]; assert dd.sup()<=TENTH; used('C.1(c) d<=.1',dd.sup())
        r=s.o[box].sq().mul(E01); s.put(s.o,E(box,i),r); return r
    def C1d(s,i,box):
        assert i>=2
        r=s.g[E(box,i)].mul(3)+s.d[(i,box)]; s.put(s.g,E(box,i,2),r); return r
    # ---------- Lemma C.2, derived from 1.2 and 1.3 only ----------
    def boxNS(s,N,D,i,S):
        a=list(N)
        for j in D:
            if j==i: continue
            a[j]+= 2 if j in S else 1
        return tuple(a)
    def C2(s,D,N,S_i=None):
        """derive all d_i(N(i,S)) from the numbers d_i(N(i,{})) which must be known, and d_i(N'(i,{})).
           returns (u, list) ; asserts u<=1/100 and the constants h_s, c_f."""
        from itertools import combinations
        f=len(D); hs=[F(1),F('2.006'),F('4.04'),F('8.2')]; cf=[None,F('0.6'),F('2.42'),F(10),F(50)]
        us=[s.d[(i,s.boxNS(N,D,i,()))] for i in D]
        e=min(b.e for b in us); c=max(b.c*half(b.e-e) for b in us); u=B(c,e)
        assert u.sup()<=CENT; used('C.2 u<=1/100',u.sup())
        loc={}
        for i in D: loc[(i,frozenset())]=u
        for z in range(1,f):
            for i in D:
                rest=[j for j in D if j!=i]
                for S in combinations(rest,z):
                    S=frozenset(S)
                    for j in S:                      # every choice of j must work
                        Sp=S-{j}
                        # box identities used in the text
                        assert s.boxNS(N,D,i,S)==E(s.boxNS(N,D,i,Sp),j)
                        assert E(s.boxNS(N,D,i,Sp),i)==E(s.boxNS(N,D,j,Sp),j)
                        a=loc[(j,Sp)]; assert a.sup()<=TENTH; used('1.2(c)',a.sup())
                        r=loc[(i,Sp)].mul(2)+a.sq().mul('0.6')
                        assert r.le(u.c*hs[z],u.e),(i,S,r)
                    loc[(i,S)]=u.mul(hs[z])
                    s.put(s.d,(i,s.boxNS(N,D,i,S)),loc[(i,S)])
        out=[]
        for i in D:
            full=frozenset(j for j in D if j!=i)
            a=loc[(i,full)]; assert a.sup()<=TENTH; used('1.2(c)',a.sup())
            r=a.sq().mul('0.6'); Np=list(N)
            for j in D: Np[j]+=1
            Np=tuple(Np)
            assert s.boxNS(Np,D,i,())==E(s.boxNS(N,D,i,full),i)
            claim=u.sq().mul(cf[f]); assert r.le(claim.c,claim.e)
            s.put(s.d,(i,s.boxNS(Np,D,i,())),claim); out.append(r)
        return u

def mk(d,a0,a1,t):  return (a0,a1)+tuple(t)

def lemmaC3(P,kmax,mmax,swap=False):
    """Lemma C.3 for the pair of directions (A,Bd)=(0,1) or exchanged (1,0). k in direction A, m in direction Bd."""
    d=P.dim; A,Bd=(1,0) if swap else (0,1)
    tr=list(range(2,d))
    def bx(k,m,t):
        a=[0]*d; a[A]=k; a[Bd]=m
        for j,v in zip(tr,t): a[j]=v
        return tuple(a)
    for k in range(1,kmax+1):
        # (a)
        for m in range(k-1,mmax+2):
            D=[Bd]+tr; N=bx(k,m,[m]*len(tr))
            if m==k-1:
                for i in D: P.eps_fact(i,P.boxNS(N,D,i,()))
            for i in D:
                b=P.d[(i,P.boxNS(N,D,i,()))]
                a=P.boxNS(N,D,i,()); assert a[A]==k and a[i]==m and all(a[j]==m+1 for j in range(d) if j not in (A,i))
                assert b.le(F('0.02') if m==k-1 else F('0.004'), 2**m),('C3a',k,m,i,b)
            P.C2(D,N)
    for k in range(1,kmax+1):
        # (b)
        for m in range(k,mmax+2):
            for p in range(m-1,k+m+3):
                N=bx(k,m,[p]*len(tr))
                for i in tr:
                    b=P.d[(i,P.boxNS(N,tr,i,()))]
                    assert b.le(F('0.02') if p==m-1 else F('0.001'),2**p),('C3b',k,m,p,i,b)
                P.C2(tr,N)
    for k in range(1,kmax+1):
        # (c)
        for m in range(max(1,k-1),mmax+1):
            const=F('0.0041') if m>=k else F('0.0201')
            for p in range(m+1,k+m+4):
                key=(Bd,bx(k,m,[p]*len(tr)))
                b=P.d[key]
                assert b.le(const*4**(p-m-1),2**m),('C3c',k,m,p,b)
                # step p -> p+1 by 1.3 with (Bd,2) and then (Bd,3)
                t=[p]*len(tr)
                for z,j in enumerate(tr):
                    n=bx(k,m,t)
                    # d_j[k,m+1;...] must be a known number of (b) with m+1 in place of m
                    q1=(j,E(n,Bd))
                    if d==4 and z==0:
                        # d_2[k,m+1;p,p] = d_2(E_2 [k,m+1;p-1,p]) <= 0.6 (y'_{p-1})^2,  p-1>=m=(m+1)-1
                        assert p-1>=m
                        r=P.L12c(j,E(n,Bd) if False else E(E(n,Bd),j,-1)); assert r.le(F('0.6')*F('0.0004'),2**p),r
                    else:
                        assert p>=m+1 and P.d[q1].le(F('0.001'),2**p),(q1,P.d[q1])
                    P.L13(Bd,j,n); t[z]+=1
    return bx

def C4(P,Kmax):
    d=P.dim; tr=list(range(2,d)); nt=len(tr); worst={}
    bx01=lambda k,m,t: (k,m)+tuple(t)
    known=set()
    for s in range(2,Kmax+1):
        for k in range(1,s):
            m=s-k
            # 'symmetric' case: name the directions so that the larger exponent sits in direction hi
            lo,hi=(0,1) if m>=k else (1,0)
            kk,mm=min(k,m),max(k,m)
            def bx(a,b,t):         # a in direction lo, b in direction hi
                v=[0]*d; v[lo]=a; v[hi]=b
                for j,w in zip(tr,t): v[j]=w
                return tuple(v)
            Qe=2**(s-1)
            for p in range(mm,s+2):
                box=bx(kk,mm,[p]*nt); assert box==(k,m)+(p,)*nt
                if s==2:
                    if p==1:
                        # d_0(2n) by Theorem 1, step 1
                        P.eps_fact(0,(0,)+(1,)*(d-1)); P.L12c(0,(0,)+(1,)*(d-1)); r=P.C1b(0,box)
                    else: r=P.C1b(1,box)
                    tag='start p=%d'%p
                elif p<=s:
                    Bp=bx(kk,mm-1,[p]*nt)
                    assert mm-1>=max(1,kk-1) and p>=mm and max(kk,mm-1)<=p<=kk+mm-1+1
                    assert Bp in known, ('induction hypothesis missing',Bp)
                    assert P.o[Bp].le(F('0.01'),2**(s-2))
                    P.o[Bp]=B('0.01',2**(s-2))          # only the claim is used, as in the text
                    dd=P.d[(hi,Bp)]; assert dd.le(F('0.0201')*4**(p-mm),2**(mm-1))
                    r=P.C1c(hi,Bp); assert r.le(F('0.00012'),Qe); P.cd[box]=r
                    tag='(i)'
                else:
                    pp=p-1; assert pp==kk+mm
                    b0=bx(kk,mm,[pp]*nt); P.o[b0]=P.cd[b0]
                    g=P.C1a_g_from_o(b0); assert g.le(F('0.00027'),Qe)
                    t=[pp]*nt
                    for z,j in enumerate(tr):
                        n=list(t); n[z]-=1; n=bx(kk,mm,n)      # E_j n = current box, E_j^2 n = next box
                        assert (j,n) in P.d,(j,n)
                        dj=P.d[(j,n)]; assert dj.le(F('0.001')*(1 if z==0 else F('2.006')),2**(pp-1)),(dj,)
                        r=P.C1d(j,n); t[z]+=1
                    assert bx(kk,mm,t)==box
                    r=P.C1a_o_from_g(box); tag='(ii)'
                assert r.le(F('0.01'),Qe),(k,m,p,r)
                ratio=float(r.c*half(r.e-Qe)/F('0.01'))
                if ratio>worst.get(tag,(0,))[0]: worst[tag]=(ratio,(k,m,p))
                known.add(box); P.o[box]=B('0.01',Qe) if tag!='(i)' else P.o[box]
    return worst,known

for d in (4,3):
    stats.clear()
    P=Proof(d); P.cd={}
    # Theorem 1 itself, re-derived from eps(n) only (p=0 facts), with C.2 for all directions
    T=Proof(d); D=list(range(d))
    for i in D: T.eps_fact(i,tuple(0 if j==i else 1 for j in D))
    for p in range(0,8):
        N=(p,)*d; T.C2(D,N)
        for i in D:
            b=T.d[(i,T.boxNS(N,D,i,()))]; assert b.le(F(1,50),2**p),(p,i,b)
    print("d=%d: Theorem 1 iterated 8 times, 50 eps(2^p n)<=q^(2^p): ok"%d)
    K=12
    lemmaC3(P,K,K,False); print("d=%d: Lemma C.3 (a),(b),(c) for 1<=k<=%d, m<=%d ok"%(d,K,K))
    lemmaC3(P,K,K,True);  print("d=%d: Lemma C.3 with 0<->1 exchanged ok"%d)
    w,known=C4(P,K)
    print("d=%d: Prop. C.4 for all k,m>=1, k+m<=%d, all p: ok, %d boxes; largest (derived bound)/(claim):"%(d,K,len(known)))
    for t in sorted(w): print("     ",t,"%.4f at (k,m,p)=%s"%w[t])
    print("   hypotheses: "+"; ".join("%s used %d times, largest argument %.5f"%(a,n,float(x)) for a,(n,x) in sorted(stats.items())))
