# Recompute, with 90 digits, the cases of ising_prop74.py in which 'log r <= Th/39' was flagged (cancellation in double precision).
from decimal import Decimal as D, getcontext
import re
getcontext().prec=90
def pi():
    # Machin
    def at(n):
        x=D(1)/n; s=x; t=x; k=1
        while abs(t)>D(10)**-88:
            t=-t/(n*n); k+=2; s+=t/k
        return s
    return 4*(4*at(5)-at(239))
PI=pi()
def cos(x):
    x=x%(2*PI); s=D(1);t=D(1);k=0
    while abs(t)>D(10)**-88:
        k+=2; t=-t*x*x/(k*(k-1)); s+=t
    return s
def mk(K):
    e=(2*K).exp(); ch=(e+1/e)/2; sh=(e-1/e)/2
    return ch*ch/sh
memo={}
def eps(K,q):
    x=mk(K)-cos(q); return (x+(x*x-1).sqrt()).ln()
def lists(K,L):
    if (K,L) not in memo:
        memo[(K,L)]=([eps(K,PI*(2*j+1)/L) for j in range(L)],[eps(K,2*PI*j/L) for j in range(L)])
    return memo[(K,L)]
def l1(K,L): return sum(lists(K,L)[0])/2
def Fm1(K,M3,L):  # F(M3,L)
    A,P=lists(K,L); p1=p2=q1=q2=D(1)
    for e in A: x=(-M3*e).exp(); p1*=1+x; p2*=1-x
    for e in P: x=(-M3*e).exp(); q1*=1+x; q2*=1-x
    r=(M3*(sum(P)-sum(A))/2).exp()
    return M3*sum(A)/2+((p1+p2)/2+r*(q1-q2)/2).ln()
bad=0
for line in open('ising_prop74.out'):
    m=re.match(r"VIOLATION r \(([\d.]+), (\d+), (\d+)\)",line)
    if not m: continue
    K=D(m.group(1)); M=int(m.group(2)); k=int(m.group(3))
    Phi=4*Fm1(K,M,M)-Fm1(K,2*M,2*M); th=13*Phi; Th=th**(2**(k+1)); a=2**k*M; b=2*a
    lr=a*(2*l1(K,b)-l1(K,2*b)); ok=lr<=Th/39; bad+=not ok
    print('K',K,'M',M,'k',k,'log r = %.3e   Th/39 = %.3e  %s'%(lr,Th/39,'ok' if ok else 'VIOLATED'))
print('violations with 90 digits:',bad)
