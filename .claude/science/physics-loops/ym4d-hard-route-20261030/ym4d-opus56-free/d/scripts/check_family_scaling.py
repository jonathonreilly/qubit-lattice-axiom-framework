# Scaling of the two family costs in Appendix A: claim  minsum <= C(1+log N)  and  |T|_HS^2 <= C(1+log N).
# Smooth profile so that N = 8..32 resolves it. Plain Python; |T|^2 is computed in mode space: |T|_HS^2 = sum_{i,j} |<u_i,u_j>|^2.
import math, cmath, random
def st(t):
    if t<=0: return 1.0
    if t>=1: return 0.0
    return 0.5*(1+math.cos(math.pi*t))      # C^1 profile, enough for a scaling test
def Theta(z): return st((abs(z[0])-1.25)/0.5)*st((abs(z[1])-1.25)/0.5)
def gm(m,z,h=1e-5):
    zp=list(z); zm=list(z); zp[m]+=h; zm[m]-=h
    return (Theta(zp)-Theta(zm))/(2*h)
def chi(z):
    r=max(abs(z[0]),abs(z[1])); return (1-st((r-1.0)/0.25))*st((r-1.75)/0.25)
def phi(m,sg,z): return 0.5*(chi(z)+sg*gm(m,z))
def run(N,doT):
    pts=[(x,y) for x in range(-2*N,2*N+1) for y in range(-2*N,2*N+1) if N<=max(abs(x),abs(y))<=2*N]
    S=set(pts)
    edges=[(p,(p[0]+1,p[1]),0) for p in pts if (p[0]+1,p[1]) in S]+[(p,(p[0],p[1]+1),1) for p in pts if (p[0],p[1]+1) in S]
    groups=[(m,sg) for m in (0,1) for sg in (1,-1)]
    ph={g:{p:phi(g[0],g[1],(p[0]/N,p[1]/N)) for p in pts} for g in groups}
    # |df_p|^2 depends on p only through (p1,p2): expand |b e - a|^2 = a^2+b^2-2ab cos
    co={g:[[0.0,0.0],[0.0,0.0]] for g in groups}; sup={}
    for g in groups:
        fr=ph[g]; sup[g]=max(abs(v) for v in fr.values())
        for (x,y,j) in edges:
            a=fr[x]; b=fr[y]; co[g][j][0]+=a*a+b*b; co[g][j][1]+=2*a*b
    nm=[]
    for g in groups:
        for p1 in range(-N,N+1):
            for p2 in range(-N,N+1):
                if (p1,p2)==(0,0) or g[1]*((p1,p2)[g[0]])<=0: continue
                r=max(abs(p1),abs(p2)); d2=0
                for j,pj in ((0,p1),(1,p2)): d2+=co[g][j][0]-co[g][j][1]*math.cos(2*math.pi*pj/(16*N))
                nm.append((r**-3*sup[g]**2, r**-3*d2))
    # sum of min(a_i d_j, a_j d_i): group equal values by sorting on ratio d/a
    nm.sort(key=lambda t:t[1]/t[0])       # ratio rho_i=d_i/a_i ; min(a_i d_j,a_j d_i)=a_i a_j min(rho_i,rho_j)
    tot=0; sa=sum(t[0] for t in nm); pref=0
    for (a,d) in nm:
        # pairs with later index have larger ratio -> min = d/a of this one
        sa_after=sa-pref-a
        tot+=2*a*(d/a)*sa_after + a*a*(d/a); pref+=a
    lam=N*sum(max(abs(p1),abs(p2))**-3*math.sin(2*math.pi*p1/(16*N)) for p1 in range(1,N+1) for p2 in range(-N,N+1))
    T2=None
    if doT:
        # T_{el} on a random sample of edges e (all l), scaled up: estimate of sum_{e,l}|T_el|^2
        random.seed(5); ns=24; samp=random.sample(edges,ns); acc=0
        W=2*math.pi/(16*N)
        # T_el = sum_modes u(e) conj(u(l)); for each group convolution kernel tabulated in displacement
        ker={}
        for g in groups:
            K={}
            ker[g]=K
        def kern(g,dx,dy):
            K=ker[g]; k=(dx,dy)
            if k in K: return K[k]
            s=0
            for p1 in range(-N,N+1):
                for p2 in range(-N,N+1):
                    if (p1,p2)==(0,0) or g[1]*((p1,p2)[g[0]])<=0: continue
                    s+=max(abs(p1),abs(p2))**-3*cmath.exp(1j*W*(p1*dx+p2*dy))
            K[k]=s; return s
        for (x,y,j) in samp:
            for (x2,y2,j2) in edges:
                t=0
                for g in groups:
                    fr=ph[g]
                    for (P,sP) in ((y,1),(x,-1)):
                        if fr[P]==0: continue
                        for (Q,sQ) in ((y2,1),(x2,-1)):
                            if fr[Q]==0: continue
                            t+=sP*sQ*fr[P]*fr[Q]*kern(g,P[0]-Q[0],P[1]-Q[1])
                acc+=abs(t)**2
        T2=acc*len(edges)/ns
    return lam,tot,T2
for N in (8,16,32,64):
    lam,ms,T2=run(N,N<=8)
    print("N=%3d lam/log N=%.3f  minsum=%.1f  minsum/(1+log N)=%.1f  |T|^2 (sampled)=%s"%(N,lam/math.log(N),ms,ms/(1+math.log(N)),T2),flush=True)
