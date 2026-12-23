# one-loop coefficient of the abelian background field strength on the lattice with couplings (b e^u, b, b e^-u)
# charged field W_mu, background phi_{mu0}(x) = eps cos(p x_rho); background Feynman gauge that is isotropic in physical units;
# infrared regulator: the same physical mass m^2 for W and ghosts.
import numpy as np, sys
def run(u,m,Np,Nt,p,mu0=2,rho=0,chunk=None):
    g=np.array([np.exp(u/2),np.exp(u/2),np.exp(-u/2),np.exp(-u/2)])
    N=[Np,Np,Nt,Nt]
    ks=[2*np.pi*(np.arange(n)+0.5)/n for n in N]
    q=np.zeros(4); q[rho]=p
    tot=0.0; tot0=0.0
    k2,k3=np.meshgrid(ks[2],ks[3],indexing='ij')
    eye=np.eye(4)
    def rows(k):   # k: (...,4) ; returns dict of plaquette row vectors
        return np.exp(1j*k)
    S=0.0
    # symmetry k1 -> -k1, k3 -> -k3 : use half ranges
    k1s=ks[1][:Np//2] if Np%2==0 else ks[1]
    w1=2.0 if Np%2==0 else 1.0
    for k1 in k1s:
        k0,kk2,kk3=np.meshgrid(ks[0],ks[2],ks[3][:Nt//2],indexing='ij')
        k=np.stack([k0.ravel(),np.full(k0.size,k1),kk2.ravel(),kk3.ravel()],axis=1)
        n=k.shape[0]
        def forms(k):
            return np.exp(1j*k)
        def K0(k):
            return (g*(2-2*np.cos(k))).sum(1)+m*m
        eK=forms(k)
        def M1(sgn):   # vertex  k' = k + sgn q  <- k   for phi = e^{i sgn q x}
            qq=sgn*q; kp=k+qq; eP=forms(kp); eq=np.exp(1j*qq)
            M=np.zeros((n,4,4),complex); H=np.zeros(n,complex)
            for mu in range(4):
                for nu in range(mu+1,4):
                    w=g[mu]*g[nu]
                    fm=1.0 if mu==mu0 else 0.0; fn=1.0 if nu==mu0 else 0.0
                    def vec(e):
                        a=np.zeros((n,4),complex);b=a.copy();c=a.copy();d=a.copy()
                        a[:,mu]=1;b[:,nu]=e[:,mu];c[:,mu]=e[:,nu];d[:,nu]=1
                        return a,b,c,d
                    a,b,c,d=vec(eK);A,B,C,D=vec(eP)
                    X=a+b-c-d;XP=A+B-C-D
                    if fm or fn:
                        X1=-1j*fm*b+1j*fn*c; X1P=-1j*fm*B+1j*fn*C
                        M+=w*(np.einsum('ni,nj->nij',XP.conj(),X1)+np.einsum('ni,nj->nij',X1P.conj(),X))
                    f=fm*(1-eq[nu])+fn*(eq[mu]-1)
                    if abs(f)>0:
                        o=lambda s,t:np.einsum('ni,nj->nij',s.conj(),t)
                        Q=o(A,b)+o(C,d)+o(A,c)+o(A,d)+o(B,c)+o(B,d)
                        Qd=np.conj(np.transpose(o(a,B)+o(c,D)+o(a,C)+o(a,D)+o(b,C)+o(b,D),(0,2,1)))
                        M+=-w*f*(Q-Qd)/(2j)
            # gauge fixing G = sum g_mu [W_mu(x) - e^{i phi_mu(x-mu)} W_mu(x-mu)]
            G=g*(1-np.conj(eK));GP=g*(1-np.conj(eP))
            # first order: - g i phi(x-mu) W(x-mu); phi(x-mu)=e^{-i qq_mu}
            G1=np.zeros((n,4),complex);G1P=G1.copy()
            G1[:,mu0]=-1j*g[mu0]*np.exp(-1j*qq[mu0])*np.conj(eK[:,mu0])
            G1P[:,mu0]=-1j*g[mu0]*np.exp(+1j*qq[mu0])*np.conj(eP[:,mu0])
            M+=np.einsum('ni,nj->nij',GP.conj(),G1)+np.einsum('ni,nj->nij',G1P.conj(),G)
            # ghost: g |e^{-i phi} c(x+mu)-c(x)|^2
            E=eK[:,mu0]-1;EP=eP[:,mu0]-1
            H=g[mu0]*(EP.conj()*(-1j)*eK[:,mu0]+np.conj(-1j*eP[:,mu0])*E)
            return M,H,K0(kp)
        # second order, diagonal, average over x with phi = cos: <phi^2>=1/2
        D2=np.zeros(n);H2=np.zeros(n)
        eq=np.exp(1j*q)
        M2=np.zeros((n,4,4),complex)
        for mu in range(4):
            for nu in range(mu+1,4):
                w=g[mu]*g[nu]
                fm=1.0 if mu==mu0 else 0.0; fn=1.0 if nu==mu0 else 0.0
                f=fm*(1-eq[nu])+fn*(eq[mu]-1)
                if not(fm or fn): continue
                a=np.zeros((n,4),complex);b=a.copy();c=a.copy();d=a.copy()
                a[:,mu]=1;b[:,nu]=eK[:,mu];c[:,mu]=eK[:,nu];d[:,nu]=1
                o=lambda s,t:np.einsum('ni,nj->nij',s.conj(),t)
                X=a+b-c-d
                X1=-1j*fm*b+1j*fn*c
                M2+=w*0.5*o(X1,X1)
                X2=-0.25*fm*b+0.25*fn*c
                t=o(X,X2);M2+=w*(t+np.conj(np.transpose(t,(0,2,1))))
                M2+=-w*abs(f)**2/16*o(X,X)
                b1=-1j*fm*b;c1=-1j*fn*c
                Q1=o(a,b1)+o(c1,d)+o(a,c1)+o(b1,c)+o(b,c1)+o(b1,d)
                M2+=-w*0.5*f.real*(Q1-np.conj(np.transpose(Q1,(0,2,1))))/(2j)
        G=g*(1-np.conj(eK))
        G1=np.zeros((n,4),complex);G1[:,mu0]=-1j*g[mu0]*np.conj(eK[:,mu0])
        M2+=0.5*np.einsum('ni,nj->nij',G1.conj(),G1)
        G2=np.zeros((n,4),complex);G2[:,mu0]=0.25*g[mu0]*np.conj(eK[:,mu0])
        t=np.einsum('ni,nj->nij',G.conj(),G2);M2+=t+np.conj(np.transpose(t,(0,2,1)))
        E=eK[:,mu0]-1
        H2=g[mu0]*(0.5*1.0+2*np.real(np.conj(E)*(-0.25)*eK[:,mu0]))
        # propagators: M0 = K^2 in the basis w' = sqrt(g) w ; in the basis w: M0 = diag(g) K^2
        K=K0(k)
        # W: log det second order in eps: tr(M0^-1 M2) - 1/2 * sum_s (1/4) tr(M0^-1 M1^dag M0'^-1 M1)
        gi=1/g
        s=np.real(np.einsum('nii,i->n',M2,gi))/K
        h=H2/K
        for sg in (1,-1):
            M,H,KP=M1(sg)
            s-=0.5*0.25*np.einsum('nij,i,j->n',np.abs(M)**2,gi,gi)/(K*KP)
            h-=0.5*0.25*np.abs(H)**2/(K*KP)
        S+=w1*2*np.sum(s-2*h)
    vol=Np*Np*Nt*Nt
    return S/vol   # Gamma_1/(eps^2 V)
def C(u,m,Np,Nt,p,mu0=2,rho=0):
    ph=2*np.sin(p/2)
    a=run(u,m,Np,Nt,p,mu0,rho); z=run(u,m,Np,Nt,0.0,mu0,rho)
    return 16*(a-z)/ph**2, z
if __name__=="__main__":
    import time
    t=time.time()
    print("zero momentum (must vanish):",run(0.0,0.5,24,24,0.0),"  longitudinal wave (must vanish):",run(0.0,0.5,24,24,0.1,mu0=0,rho=0))
    print("anisotropic: ",run(1.0,0.5,32,20,0.0),run(1.0,0.5,32,20,0.1,mu0=0,rho=0))
    for m,N in ((0.8,16),(0.4,32),(0.2,48)):
        print("m",m,"C_iso",C(0.0,m,N,N,0.02)[0],"time %.1f"%(time.time()-t),flush=True)
