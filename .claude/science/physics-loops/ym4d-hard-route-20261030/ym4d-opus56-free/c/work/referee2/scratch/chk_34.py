# Lemma 3.4 step 1: (i) complex bond inequality, (ii) substitution identity on a small lattice incl. beta_T plaquettes
import random, math, cmath, sys
sys.path.insert(0,"(SSD)/Mac Storage/Work/Codex/ym4d/opus-free-c/work/referee2/scratch")
from su2 import *
random.seed(5)
# (i)  Re 1/2 tr(e(d xi) Z e(-d xi') Z') <= 1/2 tr(W1 W2) + v^2/2 (|xi|^2+|xi'|^2),  |v|(|xi|+|xi'|)/2<=1
worst=-1e9
for _ in range(200000):
    xi=vec(); xp=vec()
    n=math.sqrt(sum(t*t for t in xi+xp)); s=random.random()/n
    xi=[t*s for t in xi]; xp=[t*s for t in xp]
    u=random.uniform(-6,6); v=random.uniform(-1,1)
    if random.random()<.5: Z=haar(); Zp=haar()
    else:
        Z=haar(); Zp=mul(inv(Z),near(.2))
    d=complex(u,v)
    lhs=htr(prod(e(d,xi),Z,e(-d,xp),Zp)).real
    W1=mul(Z,e(-u,xp)); W2=mul(Zp,e(u,xi))
    rhs=htr(mul(W1,W2)).real+0.5*v*v*(sum(t*t for t in xi)+sum(t*t for t in xp))
    worst=max(worst,lhs-rhs)
print("(i) max(lhs-rhs) =",worst)
# (ii) lattice n x 4a x Y, Y=(M2,M3)
n=5; a=2; M2=2; M3=3
Y=[(p,q) for p in range(M2) for q in range(M3)]
def sh(y,i): return ((y[0]+1)%M2,y[1]) if i==2 else (y[0],(y[1]+1)%M3)
U={}
for t in range(1,n+1):
    for x in range(1,4*a+1):
        for y in Y:
            for i in (2,3): U[t,x,y,i]=haar()
g={y:haar() for y in Y}
X={y:vec() for y in Y}
nm=math.sqrt(sum(t*t for y in Y for t in X[y])); X={y:[t/nm for t in X[y]] for y in Y}
f=[{},{}]
for j in (0,1):
    for t in range(1,n+1):
        for x in range(1,4*a+1):
            f[j][t,x]=0.0 if (t==1 or x==1 or x==4*a) else random.uniform(-1,0)
def zz(x,z): return z[0] if a+1<=x<=2*a else (z[1] if 2*a+1<=x<=3*a else 0)
def action(V,z,h_of_x):
    # returns sum of (1/2 tr) over all bonds [kinetic x, t incl. twisted], and over transverse plaquettes
    S=0; P=0
    for y in Y:
        for i in (2,3):
            yp=sh(y,i)
            for x in range(1,4*a+1):
                for t in range(1,n+1):
                    if x<4*a: S+=htr(mul(V[t,x,y,i],inv(V[t,x+1,y,i])))
                    if t<n: S+=htr(mul(V[t+1,x,y,i],inv(V[t,x,y,i])))
                h=h_of_x(x)
                S+=htr(prod(h[y],V[1,x,y,i],inv(h[yp]),inv(V[n,x,y,i])))
    for y in Y:
        for x in range(1,4*a+1):
            for t in range(1,n+1):
                P+=htr(prod(V[t,x,y,2],V[t,x,sh(y,2),3],inv(V[t,x,sh(y,3),2]),inv(V[t,x,y,3])))
    return S,P
z=(complex(.7,.3),complex(-.4,-.55))
def h_of_x(x):
    zx=zz(x,z)
    return {y:mul(e(zx,X[y]),g[y]) for y in Y}
Ft=lambda t,x: z[0]*f[0][t,x]+z[1]*f[1][t,x]
V={}
for (t,x,y,i),u in U.items():
    V[t,x,y,i]=prod(e(-Ft(t,x),X[y]),u,e(Ft(t,x),X[sh(y,i)]))
S1,P1=action(V,z,h_of_x)
S0,P0=action(U,z,h_of_x)
# delta form
def bond(d,y,yp,Z,Zp): return htr(prod(e(d,X[y]),Z,e(-d,X[yp]),Zp))
S2=0; Ev=0; bound=0
for y in Y:
    for i in (2,3):
        yp=sh(y,i)
        w=sum(t*t for t in X[y])+sum(t*t for t in X[yp])
        for x in range(1,4*a+1):
            for t in range(1,n+1):
                if x<4*a:   # bond p=(t,x+1) , q=(t,x): 1/2 tr(U(q)U(p)^-1)
                    d=Ft(t,x+1)-Ft(t,x); S2+=bond(d,y,yp,U[t,x,y,i],inv(U[t,x+1,y,i])); bound+=.5*d.imag**2*w
                if t<n:
                    d=Ft(t,x)-Ft(t+1,x); S2+=bond(d,y,yp,U[t+1,x,y,i],inv(U[t,x,y,i])); bound+=.5*d.imag**2*w
            d=zz(x,z)+Ft(n,x)
            S2+=bond(d,y,yp,prod(g[y],U[1,x,y,i],inv(g[yp])),inv(U[n,x,y,i])); bound+=.5*d.imag**2*w
print("(ii) substituted action vs delta form:",abs(S1-S2)," transverse plaquettes invariant:",abs(P1-P0))
# real parts comparison: integrand at Re z
z_save=z; z=(complex(z_save[0].real),complex(z_save[1].real))
V={}
for (t,x,y,i),u in U.items():
    V[t,x,y,i]=prod(e(-Ft(t,x),X[y]),u,e(Ft(t,x),X[sh(y,i)]))
S3,P3=action(V,z,h_of_x)
print("(iii) Re S(z) - S(Re z) =",(S1.real-S3.real)," <= sum v^2/2(..) =",bound, S1.real-S3.real<=bound)
