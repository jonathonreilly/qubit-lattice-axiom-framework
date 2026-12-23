# Guide only. Discrete spectra: masses^2 s_i with weights rho_i (spin 2), sigma_i (spin 0), null part b.
# Uses closed Bessel forms. Fail line fixed in advance:
#   identities: relative error above 1e-7 fails; inequalities: any violation beyond 1e-9 relative fails.
import math,random
random.seed(2575)
def quad(f,a,b,n):
    xs=[0.0,0.5384693101056831,-0.5384693101056831,0.9061798459386640,-0.9061798459386640]
    ws=[0.5688888888888889,0.4786286704993665,0.4786286704993665,0.2369268850561891,0.2369268850561891]
    h=(b-a)/n; s=0.0
    for i in range(n):
        c=a+(i+0.5)*h
        for x,w in zip(xs,ws): s+=w*f(c+0.5*h*x)
    return s*h/2
from functools import lru_cache
@lru_cache(maxsize=None)
def K(nu,z):
    if z>300: return 0.0
    tmax=math.acosh(1+60.0/z)+1.0
    return quad(lambda t: math.exp(-z*math.cosh(t))*math.cosh(nu*t),0,tmax,120)
pi=math.pi
def I5(u): a=math.sqrt(u); return 15*pi/4*a**3*K(3,2*a)
def I3(u): a=math.sqrt(u); return 1.5*pi*a*a*K(2,2*a)
def I1(u): a=math.sqrt(u); return pi*a*K(1,2*a)
def Phi(x): return 15*pi/4*x*x*K(4,2*math.sqrt(x))
I0=3.75*pi
class Sp:
    def __init__(s,rho,sig,b): s.rho=rho; s.sig=sig; s.b=b
    def Z(s,t): return sum(w*(t*t*m)*I5(t*t*m) for m,w in s.rho)/3
    def B(s,t):  # (6-L)M/8 with -L I5 = 5 u I3
        f=lambda u:(6*I5(u)+5*u*I3(u))/8
        return sum(w*f(t*t*m) for m,w in s.sig)+2/3*sum(w*f(t*t*m) for m,w in s.rho)+6*s.b*I0/8
    def Binf(s): return 6*s.b*I0/8
    def V(s,t): return 5*sum(w*(t*t*m)*I3(t*t*m) for m,w in s.rho)
    def IT(s,T): return sum(w*Phi(T*T*m) for m,w in s.rho)/6       # Tonelli route
    def f(s,t): return s.Z(t)/t**8
    # moments of single component energy measure: int E e^{-2tE}, int E^2 e^{-2tE}: via derivatives in closed form
    def tau(s,T):  # -T^9 f'(T) = 8Z - L Z ;  L(uI5) = 2uI5 - 5u^2 I3
        return 8*s.Z(T)-sum(w*(2*(T*T*m)*I5(T*T*m)-5*(T*T*m)**2*I3(T*T*m)) for m,w in s.rho)/3
ident=0.0; viol=0.0; worst={}
def lt(name,l,r):
    global viol
    q=l/r if r>0 else (0 if l<=0 else 9e9)
    worst[name]=max(worst.get(name,0),q); viol=max(viol,(l-r)/max(abs(r),1e-300))
for trial in range(12):
    k=random.randint(1,6)
    rho=[(10**random.uniform(-6,1.2),10**random.uniform(-3,1)) for _ in range(k)]
    sig=[(10**random.uniform(-6,1.2),10**random.uniform(-3,1)) for _ in range(random.randint(0,3))]
    S=Sp(rho,sig,random.choice([0,0.3]))
    for T in (0.7,3.0,40.0):
        U=T*7.3
        num=quad(lambda y:S.Z(math.exp(y)),math.log(T),math.log(U),40)
        ex=S.IT(T)-S.IT(U)
        if ex>1e-200: ident=max(ident,abs(num/ex-1))
        lt("(2) finite",ex,S.B(T)-S.B(U)+1e-300); lt("(2) infinite",S.IT(T),S.B(T)-S.Binf()+1e-300)
        intV=quad(lambda y:S.V(math.exp(y)),math.log(T),math.log(T)+16,90)
        rhs=S.V(T)/12+intV/2
        if S.IT(T)>1e-12: ident=max(ident,abs(rhs/S.IT(T)-1))
        # (14): 4 J_T by direct quadrature of t^8 * (tE)^2 term: t^10 f''/4 ; use L^2 on f in closed form
        Zt=lambda t:S.Z(t)
        def LZ(t): return 8*Zt(t)-S.tau(t)            # L Z
        # numeric second derivative free route: J = int t^10 f''/4 dt/t, t^2 f'' = L(L-1) f, f = t^-8 Z
        def LLZ(t):  # L^2(uI5)= 4uI5-20u^2I3... from kernel algebra: L(uI5)=2uI5-5u^2I3 ; L(u^2I3)=4u^2I3-3u^3I1
            r=0
            for m,w in S.rho:
                u=t*t*m; r+=w*(2*(2*u*I5(u)-5*u*u*I3(u))-5*(4*u*u*I3(u)-3*u**3*I1(u)))
            return r/3
        def integrand(y):
            t=math.exp(y); z,lz,llz=Zt(t),LZ(t),LLZ(t)
            Lf=lz-8*z; LLf=llz-16*lz+64*z                 # t^8 L f, t^8 L^2 f
            return (LLf-Lf)/4
        J=quad(integrand,math.log(T),math.log(T)+14,90)
        if S.IT(T)>1e-12:
            ident=max(ident,abs(4*J/(72*S.IT(T)+9*Zt(T)+S.tau(T))-1))
        # (15)
        def absLX(y):
            t=math.exp(y); return abs(LZ(t)+2*Zt(t))       # t^-2 L X = L Z + 2 Z
        lhs=quad(absLX,math.log(T),math.log(T)+14,200)
        lt("(15)",lhs,2*math.sqrt(S.IT(T)*max(0,3*S.IT(T)+(S.tau(T)-11*Zt(T))/4))+1e-300)
        # (5)
        C=2**9/math.log(2); tot=0
        for j in range(0,9):
            tot+=max(Zt(T*2**(j+q/12)) for q in range(13))
        lt("(5)",tot,C*(S.B(T/2)-S.B(T*2**9))+1e-300)
        lt("(5) with exact spin cost",tot,C*(S.IT(T/2)-S.IT(T*2**9))+1e-300)
        # (13), intervals of ratio 2^(1/4)
        f=S.f; a1=b1=0.0
        for j in range(40):
            a=T*2**(j/4); b=a*2**0.25; fa,fm,fb=f(a),f((a+b)/2),f(b)
            a1+=a**8*math.sqrt((fa+2*fm+fb)*max(0.0,fa-2*fm+fb))
            b1+=a**8*math.tanh(5*math.log(b/a))*(fa+fb)
        lt("(13) first",a1,2*16*math.sqrt(S.IT(T/2)*J)+1e-300)
        lt("(13) second",b1,10*256*S.IT(T/2)+1e-300)
print("largest identity error",ident," largest violation",viol)
for k,v in worst.items(): print(f"{k:28s} max LHS/RHS {v:.4f}")
print("PASS" if ident<1e-7 and viol<1e-9 else "FAIL")
# radiation floor d rho = eps ds: X = eps*15 pi for all t; B = M = (2/3) eps t^-2 * 45pi/4 ; equality in (2)
eps=1e-9; A=15*pi
for T in (1.0,1e3): print("floor: I_T",eps*A/(2*T*T)," B(T)",2/3*eps*45*pi/4/(T*T)," X",eps*A)
