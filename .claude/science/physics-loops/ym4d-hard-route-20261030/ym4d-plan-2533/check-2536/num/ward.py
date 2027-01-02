"""Guide only.  Direct free-field value of PLAN's F reading, without the Ward law.
<T_ab(y) P(0) P(e)>_0 = 8 D_g tr[ tau^{ab} K(y) K(e) K(e-y) ],  K(x) = (I^I)(x)/(pi^2 |x|^4) on the six faces,
T_ab = -(F_al F_bl - delta_ab F^2/4),  P = sum_{i<j} F_ij^2.
CRITERIA FIXED FIRST (units p = D_g/pi^4):
  W1 sphere flux  oint n_a e_b <T_ab P P> dS  = +96 for each radius 0<r<1, to 1e-9 (radius independence tests conservation).
  W2 PLAN's compact shell  - int D_ab <T_ab P P> d^4y = +96 to 1e-5, for two different cutoffs chi.
  W3 V_0 = d/dx_e 12|x-e|^-8 at 0 = +96.
  A minus sign, or a factor, in any of these is a FAIL of (6)/(7).
"""
import math
F=[(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]            # axis 0 = direction e
def refl(x):
    r2=sum(v*v for v in x)
    return [[(1.0 if a==b else 0.0)-2*x[a]*x[b]/r2 for b in range(4)] for a in range(4)], r2
def K(x):
    I,r2=refl(x)
    return [[(I[a][k]*I[b][l]-I[a][l]*I[b][k])/r2**2 for (k,l) in F] for (a,b) in F]     # strip 1/pi^2
def tau(a,b):
    m=[[0.0]*6 for _ in F]
    def ent(i,j):                                   # F_ij as signed face
        if i==j: return None
        return (F.index((min(i,j),max(i,j))), 1.0 if i<j else -1.0)
    for l in range(4):
        u,v=ent(a,l),ent(b,l)
        if u and v:
            m[u[0]][v[0]]-=0.5*u[1]*v[1]; m[v[0]][u[0]]-=0.5*u[1]*v[1]
    if a==b:
        for f in range(6): m[f][f]+=0.5             # delta/4 * F^2, F^2 = 2*sum_{faces}
    return m
TAU={(a,b):tau(a,b) for a in range(4) for b in range(4)}
def mul(A,B): return [[sum(A[i][k]*B[k][j] for k in range(6)) for j in range(6)] for i in range(6)]
E=(1.0,0,0,0); KE=K(E)
def TPP(y):
    """matrix over (a,b) of <T_ab(y)P(0)P(e)> in units D_g/pi^6"""
    M=mul(mul(K(y),KE),K([E[i]-y[i] for i in range(4)]))
    return [[8*sum(TAU[a,b][i][j]*M[j][i] for i in range(6) for j in range(6)) for b in range(4)] for a in range(4)]
# W1: y=r(c,s,0,0); S^3 average has weight (2/pi) sin^2(th) dth
def flux(r,n=64):
    tot=0.0
    for k in range(n):
        th=math.pi*(k+0.5)/n; c,s=math.cos(th),math.sin(th)
        T=TPP((r*c,r*s,0,0)); tot+=(c*T[0][0]+s*T[1][0])*(2/math.pi)*s*s*math.pi/n
    return 2*math.pi**2*r**3*tot/math.pi**2         # units D_g/pi^4 = p
for r in (0.05,0.2,0.5,0.8): print("W1 r=%.2f flux/p = %.12f"%(r,flux(r,400 if r>0.6 else 96)))
# W2
def bump(r,r1,r2):
    if r<=r1: return 1.0,0.0,0.0
    if r>=r2: return 0.0,0.0,0.0
    x=(r-r1)/(r2-r1); w=1/(r2-r1)
    # C^2 at least: chi=1-S(x), S = degree-9 smoothstep
    S=x**5*(126-420*x+540*x*x-315*x**3+70*x**4)
    dS=630*x**4*(1-x)**4
    ddS=2520*x**3*(1-x)**3*(1-2*x)
    return 1-S,-dS*w,-ddS*w*w
def shell(r1,r2,nr=60,nt=48):
    tot=0.0
    xs=[]
    for i in range(nr):
        r=r1+(r2-r1)*(i+0.5)/nr
        _,c1,c2=bump(r,r1,r2)
        for k in range(nt):
            th=math.pi*(k+0.5)/nt; c,s=math.cos(th),math.sin(th)
            y=(r*c,r*s,0.0,0.0); n=(c,s,0,0)
            # chi(r): grad = c1 n ; Hess = c2 n n + c1/r (1-nn)
            H=[[c2*n[a]*n[b]+c1/r*((1.0 if a==b else 0)-n[a]*n[b]) for b in range(4)] for a in range(4)]
            g=[c1*n[a] for a in range(4)]
            # v_b = e_b chi + (1/3)[ e_b y.g - y_b e.g ]
            dv=[[0.0]*4 for _ in range(4)]            # d_a v_b
            for a in range(4):
                yg=g[a]+sum(y[m]*H[a][m] for m in range(4))
                for b in range(4):
                    dv[a][b]=E[b]*g[a]+(E[b]*yg-(1.0 if a==b else 0)*g[0]-y[b]*H[a][0])/3
            assert abs(sum(dv[a][a] for a in range(4)))<1e-9
            T=TPP(y)
            val=-sum(0.5*(dv[a][b]+dv[b][a])*T[a][b] for a in range(4) for b in range(4))
            tot+=val*4*math.pi*(r*s)**2*r*(math.pi/nt)*((r2-r1)/nr)
    return tot/math.pi**2
for (r1,r2) in ((0.15,0.45),(0.25,0.49)): print("W2 shell (%.2f,%.2f): F_0/p = %.8f"%(r1,r2,shell(r1,r2)))
h=1e-5; print("W3 V_0/p = %.6f"%((12*abs(1-h)**-8-12*abs(1+h)**-8)/(2*h)))
