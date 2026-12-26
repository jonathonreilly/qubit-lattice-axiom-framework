# Independent test of Lemma T5 (and of the path w_tau of Lemma T4 in closed form), SU(n), n = 2, 3.
# Path: w_tau(x) = exp(2 pi i tau (P(x) - 1/n)), P(x) a rank one projector that is a section of the
# twisted adjoint bundle over the thin torus (theta-like vector psi).  w_1 = exp(-2 pi i/n) central.
# Everything is a closed formula on lifts (Gamma-twisted boundary conditions), so planes over single
# thin points can be evaluated without storing the 4-dimensional field.
import numpy as np, sys, time
rng = np.random.default_rng(12345)

def dag(a): return np.conj(np.swapaxes(a,-1,-2))
def expih(H):
    e,v = np.linalg.eigh(H)
    return (v*np.exp(1j*e)[...,None,:]) @ dag(v)
def logu(U):   # returns Hermitian h with U = exp(i h), eigenphases in (-pi,pi)
    A = (U+dag(U))/2; B = (U-dag(U))/2j
    e,v = np.linalg.eigh(A+0.734519*B)
    lam = np.einsum('...ji,...jk,...ki->...i',np.conj(v),U,v)
    h = (v*np.angle(lam)[...,None,:])@dag(v)
    return h
def opn(M):    # operator norm
    return np.sqrt(np.maximum(np.linalg.eigvalsh(dag(M)@M)[...,-1],0))

def run(n,rho,mfac,amp,nthin,eps,seed,kmaxf=1.0):
    rg = np.random.default_rng(seed)
    m = int(round(mfac*rho)); w = np.exp(-2j*np.pi/n); om = np.exp(2j*np.pi/n)
    G1 = np.diag(om**np.arange(n)); G2 = np.roll(np.eye(n),1,axis=1).astype(complex)  # (G2 v)_j = v_{j+1}
    assert np.allclose(G2@np.arange(n), np.roll(np.arange(n),-1))
    E = {(a,b):np.linalg.matrix_power(G1,a)@np.linalg.matrix_power(G2,b) for a in range(n) for b in range(n)}
    # random smooth twisted fields H_mu
    K = max(1,int(round(kmaxf*mfac/ (2*np.pi)*2)))
    modes=[]
    rg2 = np.random.default_rng(seed+777)
    for mu in range(4):
        L=[]
        for r in range(14):
            while True:
                a,b = rg2.integers(0,n,2)
                if (a,b)!=(0,0): break
            k1,k2 = rg2.integers(-K,K+1,2); kap = rg2.uniform(-1.5,1.5,2)
            c = rg2.normal()+1j*rg2.normal()
            L.append((a,b,k1-b/n,k2+a/n,kap[0],kap[1],c))
        modes.append(L)
    N = 3*rho+2
    ax = np.arange(-N,N+2)            # p sits at (1/2,1/2)
    X0,X3 = np.meshgrid(ax,ax,indexing='ij')
    o = N                             # index of coordinate 0
    r = np.hypot(X0-.5,X3-.5)
    ang = (np.arctan2(X3-.5,X0-.5)/(2*np.pi))%1.0
    def Hmu(mu,x1,x2,X0=X0,X3=X3):
        H = np.zeros(X0.shape+(n,n),complex)
        for (a,b,k1,k2,q0,q3,c) in modes[mu]:
            ph = 2*np.pi*(k1*x1+k2*x2)/m + (q0*X0+q3*X3)/rho
            T = (c*np.exp(1j*ph))[...,None,None]*E[(a,b)]
            H += T+dag(T)
        return H*(amp/rho/np.sqrt(28*n))
    def P(x1,x2):
        x,y = x1/m,x2/m
        psi = np.zeros(n,complex)
        q0 = int(np.floor(-y))
        for q in range(q0-14,q0+15):
            psi[q%n] += np.exp(-np.pi/n*(y+q)**2+2j*np.pi*x*q/n)
        return np.outer(psi,psi.conj())/np.vdot(psi,psi).real, np.vdot(psi,psi).real
    # check of boundary conditions of P and of H
    x1,x2 = 3,5
    assert np.allclose(P(x1+m,x2)[0],G1@P(x1,x2)[0]@dag(G1)) and np.allclose(P(x1,x2+m)[0],G2@P(x1,x2)[0]@dag(G2))
    assert np.allclose(Hmu(1,x1+m,x2),G1@Hmu(1,x1,x2)@dag(G1)) and np.allclose(Hmu(2,x1,x2+m),G2@Hmu(2,x1,x2)@dag(G2))
    smooth = lambda t: np.clip(t,0,1)**2*(3-2*np.clip(t,0,1))
    chi  = smooth((r-rho/3)/(rho/2-rho/3)); chip = smooth((r-.6*rho)/(.3*rho))
    I = np.eye(n)
    cdir3 = np.where((X3==0)&(X0>=1),1/w,1.0+0j)      # c on links in direction 3 that cross the ray upwards
    cc = {0:np.ones_like(cdir3),1:np.ones_like(cdir3),2:np.ones_like(cdir3),3:cdir3}
    def plane(x1,x2):
        F = {mu:expih(Hmu(mu,x1,x2)) for mu in range(4)}
        # transport to base point (0,0): along axis 0 at fixed X3, then along axis 3 at X0=0
        G0 = np.empty(X0.shape+(n,n),complex); G0[o]=I
        for i in range(o+1,len(ax)): G0[i] = dag(F[0][i-1])@G0[i-1]
        for i in range(o-1,-1,-1):   G0[i] = F[0][i]@G0[i+1]
        G3 = np.empty((len(ax),n,n),complex); G3[o]=I
        for i in range(o+1,len(ax)): G3[i] = dag(F[3][o,i-1])@G3[i-1]
        for i in range(o-1,-1,-1):   G3[i] = F[3][o,i]@G3[i+1]
        Px = G0@G3[None]
        PP = P(x1,x2)[0]
        wt = np.exp(-2j*np.pi*ang/n)[...,None,None]*(I+(np.exp(2j*np.pi*ang)-1)[...,None,None]*PP)
        g = Px@wt@dag(Px)
        return F,g
    sh = {0:(1,0),3:(0,1)}
    def shift(A,mu): return np.roll(A,-1,axis=0 if mu==0 else 1)
    inner = np.zeros(X0.shape,bool); inner[1:-2,1:-2]=True
    out = dict(eta=0,bmax=0,Fv=0,Fv_tr=0,VeqU=0,Vp=0,VpU=0,Uv=0,ident=0,psimin=1e9,wdiff=0)
    pts = [(int(rg.integers(0,m)),int(rg.integers(0,m))) for _ in range(nthin-2)]+[(m-1,m-1),(m//2,m//2)]
    e_ = {1:(1,0),2:(0,1)}
    for (x1,x2) in pts:
        cor = {(a,b):plane(x1+a,x2+b) for a in (0,1) for b in (0,1)}
        out['psimin']=min(out['psimin'],P(x1,x2)[1])
        tube = inner&(r<=3*rho)
        def links(a,b,mus):       # b_e, Fv, U, Uv, V at thin corner (a,b)
            F,g = cor[(a,b)]; res={}
            for mu in mus:
                if mu in (0,3): gy = shift(g,mu); ry = shift(r,mu)
                else:
                    a2,b2 = a+e_[mu][0],b+e_[mu][1]; gy = cor[(a2,b2)][1]; ry = r
                full = cc[mu][...,None,None]*(g@F[mu]@dag(gy))
                be = logu(full@dag(F[mu]))
                sel = tube&(r>=rho/4)
                if mu==3 or True:
                    res[mu]=dict(b=be,sel=sel)
                    out['bmax']=max(out['bmax'],opn(be[sel]).max())
                    out['wdiff']=max(out['wdiff'],opn((full-F[mu])[sel]).max())
                Fv = expih(chi[...,None,None]*np.where((r<rho/4)[...,None,None],0,be))@F[mu]
                rq = np.random.default_rng((seed,x1+a,x2+b,mu))
                Q = rq.normal(size=X0.shape+(n,n))+1j*rq.normal(size=X0.shape+(n,n)); Q=(Q+dag(Q))/2
                Q -= np.trace(Q,axis1=-2,axis2=-1)[...,None,None]*I/n
                Q *= eps/np.maximum(opn(Q),1e-30)[...,None,None]
                U = expih(Q)@F[mu]
                Uv = expih(chip[...,None,None]*(g@Q@dag(g)))@Fv
                ax_ = np.where((r>=.9*rho)[...,None,None],dag(g),I); ay_ = np.where((ry>=.9*rho)[...,None,None],dag(gy),I)
                V2 = np.conj(cc[mu])[...,None,None]*(ax_@Uv@dag(ay_))
                both = tube&(r>=.9*rho)&(ry>=.9*rho)
                out['VeqU']=max(out['VeqU'],opn((V2-U)[both]).max())
                core = (r<.9*rho)|(ry<.9*rho)
                V = np.where(core[...,None,None],V2,U)
                res[mu].update(Fv=Fv,U=U,Uv=Uv,V=V,F=F[mu])
            return res
        L00 = links(0,0,(0,3,1,2)); L10 = links(1,0,(0,3,2)); L01 = links(0,1,(0,3,1))
        def plaq(key,mu,nu):
            if (mu,nu)==(0,3):
                return L00[0][key]@shift(L00[3][key],0)@dag(shift(L00[0][key],3))@dag(L00[3][key])
            if (mu,nu)==(1,2):
                return L00[1][key]@L10[2][key]@dag(L01[1][key])@dag(L00[2][key])
            Ln = L10 if nu==1 else L01
            return L00[mu][key]@shift(L00[nu][key],mu)@dag(Ln[mu][key])@dag(L00[nu][key])
        reg = inner&(r<=3*rho-2)
        for (mu,nu) in ((0,3),(0,1),(0,2),(3,1),(3,2),(1,2)):
            out['eta']=max(out['eta'],opn((plaq('F',mu,nu)-I)[reg]).max())
            d = opn(plaq('Fv',mu,nu)-I)
            out['Fv']=max(out['Fv'],d[reg].max())
            tr = reg&(r>rho/3-2)&(r<rho/2+2); out['Fv_tr']=max(out['Fv_tr'],d[tr].max())
            pV = plaq('V',mu,nu); pUv = plaq('Uv',mu,nu)
            out['Uv']=max(out['Uv'],opn(pUv-I)[reg].max())
            isp = (X0==0)&(X3==0)
            if (mu,nu)==(0,3):
                out['Vp']=max(out['Vp'],opn(pV[isp]-w*I).max())
                pV = np.where(isp[...,None,None],pV/w,pV)
            # gauge invariant comparison V <-> Uv: traces of plaquettes
            out['ident']=max(out['ident'],np.abs(np.trace(pV-pUv,axis1=-2,axis2=-1))[reg&(r<3*rho-3)].max() if True else 0)
            out['VpU']=max(out['VpU'],opn(pV-I)[reg].max())
    return m,out

if __name__=="__main__":
    print(' n rho   m | rho^2*eta  rho*max|b|  rho^2*maxplaq(F^v)  (in transition)  |V-U| outside   |V_p-w|/eta   maxplaq(V)-check  min|psi|^2')
    for n,rhos in ((2,(8,12,16,24,32,48,64)),(3,(8,12,16,24,32,48))):
        for mf in (2.0,):
            for rho in rhos:
                t=time.time()
                m,o = run(n,rho,mf,0.55,4,1e-9 if False else 0.2/rho,11)
                print('%2d %3d %4d | %8.3f  %9.3f  %12.2f  %14.2f  %12.1e  %10.2f   eps=%.4f plV=%.4f ident=%.1e  %.3f  (%.0fs)'%(
                    n,rho,m,rho**2*o['eta'],rho*o['bmax'],rho**2*o['Fv'],rho**2*o['Fv_tr'],o['VeqU'],o['Vp']*rho**2,0.2/rho,o['VpU'],o['ident'],o['psimin'],time.time()-t))
                sys.stdout.flush()
