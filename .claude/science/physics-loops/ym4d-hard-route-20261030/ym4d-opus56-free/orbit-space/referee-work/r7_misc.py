import sys, math, random
sys.path.insert(0,'~/ym4d-runs/field-2652/referee-work')
from lat import *
random.seed(21)
# --- A. |Hess f|^2 = |HH|^2 + Q_U(grad f) on (Z/2)^2 and (Z/3)^2 for f = sum_p c_p w_p + sum_p,q d w_p w_q , exact Hessian by polarised differences
def loopval(U,p): a,b,d,e=p; return qm(qm(U[a],U[b]),qm(qi(U[d]),qi(U[e])))[0]
def test(L):
    S,links,pl=torus(L,2); U=[rnd() for _ in links]; n=3*len(links); c=[random.gauss(0,1) for _ in pl]; d=[[random.gauss(0,.5) for _ in pl] for _ in pl]
    def F(z):
        V=[qm(U[l],ex(z[3*l:3*l+3])) if any(z[3*l:3*l+3]) else U[l] for l in range(len(U))]; w=[loopval(V,p) for p in pl]
        return sum(a*b for a,b in zip(c,w))+sum(d[i][j]*w[i]*w[j] for i in range(len(pl)) for j in range(i+1))
    h=1e-3; f0=F([0.0]*n)
    def e(i,s,j=None,t=0.0):
        z=[0.0]*n; z[i]+=s
        if j is not None: z[j]+=t
        return z
    pp=[F(e(i,h)) for i in range(n)]; mm=[F(e(i,-h)) for i in range(n)]; gr=[(a-b)/(2*h) for a,b in zip(pp,mm)]
    H=[[0.0]*n for _ in range(n)]
    for i in range(n):
        for j in range(i+1):
            if i==j: H[i][i]=(pp[i]+mm[i]-2*f0)/h**2
            else:   # second derivative along geodesics: Hess(ei+ej)-Hess(ei-ej) over 4
                H[i][j]=H[j][i]=(F(e(i,h,j,h))+F(e(i,-h,j,-h))-F(e(i,h,j,-h))-F(e(i,-h,j,h)))/(4*h*h)
    g=Geo(U,links,len(S)).finish(); tot=sum(x*x for r in H for x in r)
    P=[g.PH([1.0*(i==j) for i in range(n)]) for j in range(n)]
    HP=[[dot(H[i],P[j]) for j in range(n)] for i in range(n)]; HH=[[dot(P[i],[HP[k][j] for k in range(n)]) for j in range(n)] for i in range(n)]
    hh=sum(x*x for r in HH for x in r); q=g.Q(gr); g2=dot(gr,gr)
    print("  L=%d: |Hess f|^2=%.5f  HH=%.5f  Q=%.5f  HH+Q=%.5f | ratio |Hess f|^2/|grad f|^2=%.3f >= 1/8"%(L,tot,hh,q,hh+q,tot/g2))
print("A. Lemma 1 splitting on tori D=2"); test(2); test(3)
# --- B. step 3 of Theorem 3: |p(y)-p(y')| <= sum_j |p_j-1| for neighbouring lines, D=3
print("B. Theorem 3 step 3 and step 6 on fields of size eps")
for L in (2,4):
    S,links,pl=torus(L,3); ix={s:i for i,s in enumerate(S)}; worst=0; gmax=0
    for eps in (.1,.5,2.0):
        for _ in range(4):
            U=[ex([eps*random.gauss(0,1) for _ in range(3)]) for _ in links]; lk=lambda s,i: U[3*ix[tuple(t%L for t in s)]+i]
            def line(y): 
                P=[1.0,0,0,0]
                for j in range(L): P=qm(P,lk((j,)+y,0))
                return P[0]
            for y in ((a,b) for a in range(L) for b in range(L)):
                yy=(y[0]+1,y[1]); s=0
                for j in range(L):
                    W=lk((j,)+y,1); Wn=lk((j+1,)+y,1); q=qm(qm(lk((j,)+y,0),Wn),qm(qi(lk((j,)+yy,0)),qi(W))); s+=math.sqrt(max(0,2*(1-q[0])))
                worst=max(worst,abs(line(y)-line(yy))-s)
    print("  L=%d max( |p(y)-p(y')| - sum|p_j-1| ) = %.3f (must be <= 0)"%(L,worst))
# --- C. step 1: one-link integrals
print("C. Theorem 3 step 1: E z <= 3/(4b), kinetic <= (s/2)(3b/8), total <= 6 per link")
for g2 in (0.05,0.2,1.0,4.0,16.0):
    b=16/g2; N=200000; zs=[(i+.5)*2/N for i in range(N)]; w=[math.exp(-2*b*z)*math.sqrt(z*(2-z)) for z in zs]; Z=sum(w); Ez=sum(a*z for a,z in zip(w,zs))/Z; Eg=sum(a*z*(2-z)/4 for a,z in zip(w,zs))/Z
    kin=g2/2*b*b*Eg; pot=(4/g2)*4*4*Ez; print("  g0^2=%5.2f  b*Ez=%.4f (<=0.75)  kinetic/link=%.4f (<=3)  potential bound/plaquette=%.4f (<=3)"%(g2,b*Ez,kin,pot))
# --- D. Theorem 5 heading: Omega=exp(kappa sum_y p(y)^2) is gauge and centre invariant; integrand on the flat circle
print("D. Theorem 5: integrand (1/2)|c'|^2-2 Hess log Omega(c',c') for log Omega=kappa*sum_y p(y)^2, D=3")
for L,kap in ((3,0.1),(3,0.3),(4,0.3)):
    f=lambda th: kap*L**2*math.cos(L*th/2)**2; h=1e-4; T=2*math.pi/L; v=[.5*L**3-2*(f(x+h)+f(x-h)-2*f(x))/h**2 for x in [i*T/40 for i in range(40)]]
    print("  L=%d kappa=%.1f (threshold 1/(2L)=%.3f): min over circle %.3f, mean %.3f = |c'|^2/2 = %.1f"%(L,kap,1/(2*L),min(v),sum(v)/40,.5*L**3))
