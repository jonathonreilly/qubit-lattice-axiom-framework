# Referee L: values of the torus data F* and F*/16 (sections 4.1 to 4.3), own program.
from math import *
import itertools
def modes(L,cut):               # one fermion mode for each k in N_0^3: energies w_k on the box L
    n=[int(cut*l/(2*pi))+2 for l in L]
    out=[]
    for k in itertools.product(*[range(m) for m in n]):
        w=2*pi*sqrt(sum(((a+.5)/l)**2 for a,l in zip(k,L)))
        if w<cut: out.append(w)
    return sorted(out)
def logtr(T,L,mult):            # log of prod (1+e^{-T w})^mult
    ws=modes(L,46.0/T)
    return mult*fsum(log1p(exp(-T*w)) for w in ws)
def S(T,L,mult): return expm1(logtr(T,L,mult))
# value of F* on the unit cube from the theta function
def theta4(q):
    s=1.0;n=1
    while q**(n*n)>1e-20: s+=2*(-1)**n*q**(n*n); n+=1
    return s
def simpson(f,a,b,n):
    h=(b-a)/n; return h/3*(f(a)+f(b)+4*fsum(f(a+(2*i+1)*h) for i in range(n//2))+2*fsum(f(a+2*i*h) for i in range(1,n//2)))
def th4small(t):  # theta4(e^{-t}), modular form for small t
    if t>pi: return theta4(exp(-t))
    return 2*sqrt(pi/t)*fsum(exp(-pi*pi*(j+.5)**2/t) for j in range(0,8))
F1=simpson(lambda t: t*(1-th4small(t)**4) if t>0 else 0.0,0,45,20000)/pi**2
print('F*(cube) by quadrature = %.10f ; (2/3) log 2 = %.10f'%(F1,2/3*log(2)))
for name,m in (('F*/16',1),('F*',16)):
    Fc=(2/3*log(2))*m/16
    E0=15*Fc
    D=1.0
    E1=2*logtr(1,(2,2,2),m)-logtr(2,(2,2,2),m)
    E2=S(1,(2,2,2),m)
    E4=1.5*logtr(2,(3,3,3),m)-logtr(3,(3,3,3),m)
    S23=S(2,(3,3,3),m)
    S11=S(1,(1,1,1),m)
    print(name,'E0 %.4f E1=E3 %.4f E2 %.4f E4 %.4f S(2d;3d) %.4f S(b;b) %.4f'%(E0,E1,E2,E4,S23,S11))
    print('   S(1;r^3) r=1,1.2,4/3,1.5,2,2.5,3:',['%.4f'%S(1,(r,r,r),m) for r in (1,1.2,4/3,1.5,2,2.5,3)])
lo,hi=3.5,4.2
for _ in range(40):
    mid=(lo+hi)/2
    if S(1,(mid,)*3,1)>1: hi=mid
    else: lo=mid
print('S(1;r^3)=1 for F*/16 at r = %.4f'%lo)
# elementary symmetric functions of the weights at aspect 2 (time 1, side 2), via Newton: e_r from Z(j)/Z(1)^j
from fractions import Fraction
def er(mult,r,L=(2,2,2),T=1.0):
    P=[exp(logtr(j*T,L,mult)-j*logtr(T,L,mult)) for j in range(1,r+1)]
    e=[1.0]
    for k in range(1,r+1): e.append(fsum((-1)**(i-1)*e[k-i]*P[i-1] for i in range(1,k+1))/k)
    return e[r]
# Newton loses digits for r=9; do it by listing the weights as well
def weights(mult,L=(2,2,2),T=1.0,emax=46.0):
    ws=[w for w in modes(L,emax/T) for _ in range(mult)]
    lev={0.0:1}
    levels=[0.0]
    import heapq
    # enumerate all subsets with energy < emax
    ws=[T*w for w in ws]; out=[]
    def rec(i,e):
        out.append(e)
        for j in range(i,len(ws)):
            if e+ws[j]>emax: break
            rec(j+1,e+ws[j])
    rec(0,0.0); return out
W=sorted((exp(-e) for e in weights(1,emax=36.0)),reverse=True)
Z=exp(logtr(1,(2,2,2),1)); print('number of levels kept',len(W),' sum/Z',fsum(W)/Z)
w=[x/Z for x in W]
e=[1.0]+[0.0]*9
for x in w:
    for k in range(9,0,-1): e[k]+=x*e[k-1]
for m in (1,2,4,8): print('F*/16: m=%d  e_{m+1}(w) = %.4e   tail fraction beyond m levels = %.4f'%(m,e[m+1],1-fsum(w[:m])))
print('F*: e_{m+1}, m=1,2,4,8:',['%.4g'%er(16,m+1) for m in (1,2,4,8)])
