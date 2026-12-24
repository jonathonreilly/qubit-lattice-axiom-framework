"""Referee K: numbers of Section 4.2, column F*/16 (and F*, two vacua), and the line S(a;(ra)^3).  Own program.
F*(L) = (V/pi^2) int_0^inf t [1 - prod theta_4(exp(-L_i^2 t))] dt  (t=1/s), by the trapezoidal rule in u=log t.
S for F*/16: prod_{k in N_0^3} (1+exp(-a w_k)) - 1, w_k = 2 pi |((k_i+1/2)/L_i)|."""
import math
def th4(x):
    """theta_4(e^{-x}), x>0"""
    if x>1.0:
        s=1.0;n=1
        while True:
            t=2*(-1)**n*math.exp(-n*n*x); s+=t
            if abs(t)<1e-18: return s
            n+=1
    s=0.0;j=0
    while True:
        t=2*math.exp(-math.pi**2*(j+0.5)**2/x); s+=t
        if t<1e-18*max(s,1e-300) or t==0: break
        j+=1
    return math.sqrt(math.pi/x)*s
def Fstar(L,h=0.01):
    V=1.0
    for l in L: V*=l
    m=min(L); tot=0.0
    u=-45.0
    while u<6.0:
        t=math.exp(u)/(m*m)
        p=1.0
        for l in L: p*=th4(l*l*t)
        tot+=t*t*(1-p)
        u+=h
    return V/math.pi**2*tot*h
def logprod(a,L,cut=60.0):
    """sum_{k in N_0^3} log(1+exp(-a w_k))"""
    s=0.0
    K=[int(cut*l/(2*math.pi*a))+2 for l in L]
    for i in range(K[0]):
        x=((i+.5)/L[0])**2
        for j in range(K[1]):
            y=x+((j+.5)/L[1])**2
            if a*2*math.pi*math.sqrt(y)>cut: break
            for k in range(K[2]):
                e=a*2*math.pi*math.sqrt(y+((k+.5)/L[2])**2)
                if e>cut: break
                s+=math.log1p(math.exp(-e))
    return s
def S16(a,L): return math.expm1(logprod(a,L))
if __name__=="__main__":
    c=Fstar([1,1,1,1]); print("F* on the cube %.12f, (2/3)log2 = %.12f, step check %.12f"%(c,2/3*math.log(2),Fstar([1,1,1,1],0.02)))
    def F(*L): return Fstar(list(L))
    rows=[("E0 16F(D^4)-F((2D)^4)",lambda:16*F(1,1,1,1)-F(2,2,2,2)),
          ("E1/E3 2F(D,(2D)^3)-F((2D)^4)",lambda:2*F(1,2,2,2)-F(2,2,2,2)),
          ("E4 (3/2)F(2u,(3u)^3)-F((3u)^4)",lambda:1.5*F(2,3,3,3)-F(3,3,3,3))]
    for n,f in rows:
        v=f(); print("%-34s F*: %.5f   F*/16: %.6f"%(n,v,v/16))
    print("two vacua: E0 %.4f, E1 %.4f, E4 %.4f"%(15*math.log(2),math.log(2),0.5*math.log(2)))
    # cross check of the symmetric form against the trace form: F*(T,B)-F*(T',B) via the Fock product
    # F*(T;B)/16 = -T E0/16 + logprod ; eliminate E0 with two times
    for B in ([2,2,2],[3,3,3],[1.3,2.1,2.9]):
        T1,T2,T3=1.0,1.7,2.4
        e1=(F(T1,*B)/16-logprod(T1,B))/T1; e2=(F(T2,*B)/16-logprod(T2,B))/T2; e3=(F(T3,*B)/16-logprod(T3,B))/T3
        print("  -E0/16 from times 1,1.7,2.4 on",B,": %.10f %.10f %.10f"%(e1,e2,e3))
    for r in (1,1.2,4/3,1.5,2,2.5,3,3.88,4):
        s=S16(1.0,[r]*3); print("S(a;(ra)^3), r=%.4f : F*/16 %.6f   F* %.5f"%(r,s,(1+s)**16-1))
    lo,hi=3,5
    for _ in range(60):
        m=(lo+hi)/2
        if S16(1.0,[m]*3)>1: hi=m
        else: lo=m
    print("r with S=1 for F*/16: %.5f"%lo)
    # exact lattice version
    def lat(L):
        s=0.0
        def ax(l): return [2-2*math.cos(math.pi*(j+.5)/l) for j in range(l)]
        A=[ax(l) for l in L]
        for a in A[0]:
            for b in A[1]:
                for c in A[2]:
                    for d in A[3]: s+=math.log(a+b+c+d)
        return s
    def latE(B):
        out=[]
        for a in range(B[0]):
            for b in range(B[1]):
                for c in range(B[2]):
                    w=sum(2-2*math.cos(math.pi*(j+.5)/l) for j,l in zip((a,b,c),B))
                    out.append(math.acosh(1+w/2))
        return out
    for L in ([3,4,5,6],[6,4,5,3],[2,3,3,3],[8,8,8,8]):
        E=latE(L[1:]); T=L[0]
        print("lattice",L,"product form %.12f   trace form %.12f"%(lat(L),sum(T*e+math.log1p(math.exp(-2*T*e)) for e in E)))
    for d in (4,8,16):
        E=latE([3*d]*3); print("lattice S(2d;(3d)^3), d=%d: %.6f"%(d,math.expm1(sum(math.log1p(math.exp(-2*2*d*e)) for e in E))))
