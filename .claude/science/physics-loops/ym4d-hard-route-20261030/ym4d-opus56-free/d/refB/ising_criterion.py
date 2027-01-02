# Exact 2D Ising torus (Kaufman) as a test of the Section 1 inequalities exactly as they are USED in Section 4 (D=2, elongated boxes).
from math import *
import itertools
from fractions import Fraction
def logZ(N,t,K):
    # returns log Z(N,t)
    a=cosh(2*K)/tanh(2*K)
    g=[]
    for l in range(2*N):
        if l==0: g.append(2*K+log(tanh(K)))
        else: g.append(acosh(a-cos(pi*l/N)))
    def prodlog(idx,f):
        s=0.0;sg=1
        for l in idx:
            x=t*g[l]/2
            if f=='c': s+=abs(x)+log1p(exp(-2*abs(x)))
            else:
                if x==0: return -inf,1
                s+=abs(x)+log(-expm1(-2*abs(x)))
                if x<0: sg=-sg
        return s,sg
    odd=range(1,2*N,2); ev=range(0,2*N,2)
    T=[prodlog(odd,'c'),prodlog(odd,'s'),prodlog(ev,'c'),prodlog(ev,'s')]
    m=max(x[0] for x in T)
    S=sum(x[1]*exp(x[0]-m) for x in T[:3])+T[3][1]*exp(T[3][0]-m)
    return -log(2)+N*t/2*log(2*sinh(2*K))+m+log(S)
def brute(N,t,K):
    z=0.0
    for s in itertools.product((1,-1),repeat=N*t):
        e=sum(s[i*N+j]*(s[i*N+(j+1)%N]+s[((i+1)%t)*N+j]) for i in range(t) for j in range(N)); z+=exp(K*e)
    return log(z)
print("Kaufman vs brute:",[ (n,t,round(logZ(n,t,0.31)-brute(n,t,0.31),12)) for n,t in ((3,3),(4,3),(3,4),(4,4))])
def Phi(a,K): return 4*logZ(a[0],a[1],K)-logZ(2*a[0],2*a[1],K)
def P(i,b,K):
    d=(2*b[0],b[1]) if i==1 else (b[0],2*b[1]); return 2*logZ(*b,K)-logZ(*d,K)
def Q1(x): return 2*x+2*expm1(x)**2
def Psi2(x): return 4*expm1(x)**2+2*expm1(Q1(x))**2
bad=0; n=0; worst=0
for K in (0.05,0.1,0.2,0.3,0.35,0.4,0.42):
    for a1 in range(1,13):
        for a2 in range(1,13):
            x=Phi((a1,a2),K)
            if x>0.5 or x<1e-11: continue
            y=Phi((2*a1,2*a2),K); n+=1
            if y>Psi2(x)*(1+1e-6)+1e-10: bad+=1
            worst=max(worst,(y-1e-11)/x**2)
            for (i,c,b1,b2) in ((2,(4*a1,a2),Q1(x),0),(1,(a1,4*a2),Q1(x),0),(2,(2*a1,a2),x,0),(1,(a1,a2),x/2,0),(2,(a1,a2),x/2,0)):
                if P(i,c,K)>b1*(1+1e-6)+1e-10: bad+=1
print("boxes tested",n,"violations",bad,"max Phi(2a)/Phi(a)^2 =",worst,"(bound -> 12)")
# elongated base boxes: theta=13 Phi(a)<=0.26, check s_i<=theta^{2^k} on boxes b between 2^k a and 2^{k+1} a through P_i >= log(1+s_i)-... (use P_i<=0.21 theta^{2^k})
bad=0;m=0
for K in (0.2,0.3,0.36,0.40):
    for a in ((40,4),(60,6),(90,9),(200,12),(150,16),(300,20)):
        x=Phi(a,K)
        if x>1/50 or x<1e-12: continue
        th=13*x
        for k in (0,1):
            for f1 in (1,1.5,2):
                for f2 in (1,1.25,1.5,2):
                    b=(int(2**k*a[0]*f1),int(2**k*a[1]*f2))
                    if b[0]>700: continue
                    m+=1
                    for i in (1,2):
                        if P(i,b,K)>0.21*th**(2**k)+1e-9: bad+=1
print("elongated boxes b checked",m,"violations of P_i(b)<=0.21 theta^{2^k}:",bad)
