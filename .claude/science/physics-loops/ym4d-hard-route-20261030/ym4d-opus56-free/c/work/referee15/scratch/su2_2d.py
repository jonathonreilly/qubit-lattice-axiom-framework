#!/usr/bin/env python3
"""SU(2), beta_M=0 (planes (0,1) and (2,3) decouple):  Z(n)=z_L(n0 n1)^{n2 n3} z_T(n2 n3)^{n0 n1},
z(A)=sum_j r_j^A, r_j=I_{2j+1}(b)/I_1(b); twist: z^tw(A)=sum_j (-1)^{2j} r_j^A.   d=3: n3=1, z_T=1.
Test of C.3 and C.4 (logs, so that all k,m,p are reachable)."""
import math, itertools, random
from decimal import Decimal as De, getcontext
getcontext().prec=50
def bessel(n,x):
    x=De(x); t=(x/2)**n/De(math.factorial(n)); s=t; k=1
    while True:
        t=t*(x/2)**2/(k*(k+n)); s+=t; k+=1
        if t<s*De(10)**(-48): return s
class Two:
    def __init__(s,b):
        s.b=b
        if b==0: s.r=[De(1)]; return
        I1=bessel(1,b); s.r=[De(1)]
        for t in range(1,60):
            v=bessel(t+1,b)/I1
            if v<De(10)**(-60): break
            s.r.append(v)
        s.c={}
    def sums(s,A):
        """(sum_{j>0} r^A, sum_{half-integer j} r^A)"""
        if s.b==0: return De(0),De(0)
        if A not in s.c:
            S=De(0);O=De(0)
            for t,v in enumerate(s.r):
                if t==0: continue
                x=(v.ln()*A).exp(); S+=x
                if t&1: O+=x
            s.c[A]=(S,O)
        return s.c[A]
def ln1p(x):   # x Decimal, |x| small or not
    if abs(x)<De(10)**(-20): return x-x*x/2
    return (1+x).ln()
class Th:
    def __init__(s,d,n,bL,bT): s.d=d;s.n=n;s.L=Two(bL);s.T=Two(bT)
    def box(s,a): return [ (s.n[i]<<a[i]) if i<s.d else 1 for i in range(4)]
    def d_i(s,i,a):
        n=s.box(a); A=n[0]*n[1]; Y=n[2]*n[3]
        def f(t,A): 
            S,_=t.sums(A); S2,_=t.sums(2*A)
            return 2*ln1p(S)-ln1p(S2)
        if i<2: return Y*f(s.L,A)
        if s.d==3: return De(0)
        return A*f(s.T,Y)
    def o(s,a):
        n=s.box(a); A=n[0]*n[1]; Y=n[2]*n[3]; S,O=s.L.sums(A)
        x=-Y*ln1p(-2*O/(1+S))          # g
        if x<De(10)**(-20): return (x-x*x/2)/2
        return (1-(-x).exp())/2
    def eps(s): return max(s.d_i(i,[0 if j==i else 1 for j in range(s.d)]) for i in range(s.d))
def bracket(d,n,x,y,target):
    lo,hi=0.0,60.0
    for _ in range(60):
        m=(lo+hi)/2
        if Th(d,n,m*x,m*y).eps()<=De(target): lo=m
        else: hi=m
    return Th(d,n,lo*x,lo*y)
worst={}
def cmp(tag,v,c,w):
    r=float(v/c) 
    if tag not in worst or r>worst[tag][0]: worst[tag]=(r,w)
    if r>1+1e-9: print("VIOLATION",tag,r,w)
random.seed(2); K=6
cases=[]
for d in (3,4):
    ns=[(1,1,1,1),(1,1,2,1),(2,1,1,1),(2,2,1,1),(2,2,2,2),(1,3,1,2),(4,4,4,4),(3,5,2,1),(8,8,8,8),(1,1,3,3)]
    for n in ns:
        for (x,y) in (((1,0),) if d==3 else ((1,0),(1,1),(1,.3),(.3,1),(1,2))):
            for target in ('0.01','0.003','0.00001'): cases.append((d,n,x,y,target))
for (d,n,x,y,target) in cases:
    th=bracket(d,n,x,y,target); e=th.eps(); q=50*e; tr=list(range(2,d)); nt=len(tr); lq=q.ln()
    qp=lambda p:(lq*2**p).exp()
    W=(d,n[:d],x,y,target)
    for sw in (0,1):
        A,Bd=(sw,1-sw)
        def bx(k,m,t):
            a=[0]*d; a[A]=k; a[Bd]=m
            for j,v in zip(tr,t): a[j]=v
            return a
        for k in range(1,K):
            for m in range(k-1,K):
                for i in [Bd]+tr:
                    a=[m+1]*d; a[A]=k; a[i]=m
                    cmp("d=%d C3a %s"%(d,'m=k-1' if m==k-1 else 'm>=k'),th.d_i(i,a),De('0.02' if m==k-1 else '0.004')*qp(m),W+(k,m,i))
            for m in range(k,K):
                for p in range(m-1,k+m+3):
                    for i in tr:
                        t=[p+1]*nt; t[i-2]=p
                        cmp("d=%d C3b %s"%(d,'p=m-1' if p==m-1 else 'p>=m'),th.d_i(i,bx(k,m,t)),De('0.02' if p==m-1 else '0.001')*qp(p),W+(k,m,p,i))
            for m in range(max(1,k-1),K):
                for p in range(m+1,k+m+4):
                    cmp("d=%d C3c %s"%(d,'m=k-1' if m==k-1 else 'm>=k'),th.d_i(Bd,bx(k,m,[p]*nt)),De('0.0201' if m==k-1 else '0.0041')*4**(p-m-1)*qp(m),W+(k,m,p))
    for k in range(1,K):
        for m in range(1,K):
            for p in range(max(k,m),k+m+2):
                a=[k,m]+[p]*nt
                cmp("d=%d C4"%d,th.o(a),De('0.01')*qp(k+m-1),W+(k,m,p))
print(len(cases),"theories; largest value/claim:")
for t in sorted(worst): print("  %-14s %.5f  at %s"%(t,worst[t][0],worst[t][1]))
# consistency of the formula with C.1 (c),(d),(b)
bad=0;N=0
for (d,n,x,y,target) in cases[::3]:
    th=bracket(d,n,x,y,target)
    for a in itertools.product(range(3),repeat=d):
        a=list(a); o=th.o(a); g=-(1-2*o).ln()
        for i in (0,1):
            b=list(a);b[i]+=1;N+=1
            if th.o(b)>o*o*(th.d_i(i,a)).exp()*(1+De(10)**-20): bad+=1;print("C1c",n,a,i)
        for i in range(2,d):
            b=list(a);b[i]+=1;c=list(a);c[i]+=2;N+=1
            gb=-(1-2*th.o(b)).ln();gc=-(1-2*th.o(c)).ln()
            if gc>(3*gb+th.d_i(i,a))*(1+De(10)**-20): bad+=1;print("C1d",n,a,i)
print("C.1(c),(d) checks:",N,"violations:",bad)
