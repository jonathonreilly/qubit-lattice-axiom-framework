# Test of the argument of 6.6.3 in a small exactly solvable model: Z_2 gauge theory in 2+1 dimensions on a 2x2 space torus, infinite time side, plaquette couplings beta*G_P(phi),
# phi constant in space (one oscillator). E = two time-like plaquettes at a site, B = one space-like plaquette. Transfer matrix on gauge orbits x grid for phi.
import numpy as np, itertools, sys
beta=float(sys.argv[1]) if len(sys.argv)>1 else .5; m=float(sys.argv[2]) if len(sys.argv)>2 else .3; delta=.15
sites=[(x,y) for x in range(2) for y in range(2)]; ix={s:i for i,s in enumerate(sites)}
lk=lambda s,i:2*ix[s]+i; sh=lambda s,i:((s[0]+(i==0))%2,(s[1]+(i==1))%2)
bits=np.array(list(itertools.product((0,1),repeat=8)))                                # link configurations, U=(-1)^bit
gs=np.array(list(itertools.product((0,1),repeat=4)))
cob=np.array([[ (g[ix[s]]+g[ix[sh(s,i)]])%2 for s in sites for i in range(2)] for g in gs])   # coboundaries
code=bits@(1<<np.arange(7,-1,-1)); assert (code==np.arange(256)).all()
rep=np.array([min(((b+c)%2)@(1<<np.arange(7,-1,-1)) for c in cob) for b in bits]); orb=sorted(set(rep)); no=len(orb); size=np.array([(rep==o).sum() for o in orb])
def cB(b): return np.array([1-2*((b[lk(s,0)]+b[lk(sh(s,0),1)]+b[lk(sh(s,1),0)]+b[lk(s,1)])%2) for s in sites])   # 4 space-like plaquettes
CB=np.array([cB(bits[o]) for o in orb])
n=41; phi=np.linspace(-1,1,n); 
def build(eps,kap,insert=None):
    w0=2*np.arcsinh(m/2); sig=1/np.sqrt(8*np.sinh(w0)); x=phi*7*sig; dx=x[1]-x[0]; chi=np.tanh(delta*x)/delta
    GB=np.exp(eps*4*(1-kap)*chi**2); GE=np.exp(eps*((chi[:,None]+chi[None])**2-2*kap*(chi[:,None]**2+chi[None]**2)))
    K=np.exp(-2*(x[:,None]-x[None])**2-m*m*(x[:,None]**2+x[None]**2))*dx
    A0=np.exp(.5*beta*np.einsum('o,p->op',CB.sum(1),GB)); T=np.zeros((no,n,no,n)); TE=np.zeros_like(T)
    for a,o in enumerate(orb):
        # sum over all U' in orbit o' = sum over gauge transformations (each U' counted 256/... times): use all 256 U'
        d=(bits[o][None]+bits)%2; c=1-2*d; tot=c.sum(1); e=c[:,lk((0,0),0)]+c[:,lk((0,0),1)]     # temporal gauge; the projection on invariant functions does the sum over time links
        for b,o2 in enumerate(orb):
            I=np.where(rep==o2)[0]
            f=np.exp(beta*GE[None]*tot[I][:,None,None]); T[a,:,b,:]+=f.sum(0)*K; TE[a,:,b,:]+=((2-e[I])[:,None,None]*f).sum(0)*K
    s=np.sqrt(size); 
    for M in (T,TE):
        M*=A0[:,:,None,None]*A0[None,None]; M*=s[:,None,None,None]/s[None,None,:,None]        # symmetric form on orbits
    N=no*n; return T.reshape(N,N),TE.reshape(N,N),np.repeat(1-CB[:,0],n).astype(float),np.tile(x,no)
def run(eps,kap):
    T,TE,B,x=build(eps,kap); assert abs(T-T.T).max()<1e-9*abs(T).max(); TE=(TE+TE.T)/2; T=(T+T.T)/2
    w,v=np.linalg.eigh(T); w=w[::-1]; v=v[:,::-1]; v=v*np.sign(v[:,0].sum())
    return w,v,TE,B,x
def cov(w,v,TE,B,ts):
    b=v.T@(B*v[:,0]); e=v.T@(TE@v[:,0])/w[0]; r=w/w[0]; return [float(np.sum((r[1:]**t)*e[1:]*b[1:])) for t in ts],e,b,r
def chis(w,v,TE,B,wt):      # chi^w matrices at eps=0 (phi factor drops out): sums over plaquettes P of <A(0);D_P> e^{-wt s(P)}; E, B averaged over sites by symmetry
    pass
if __name__=='__main__':
    w0=2*np.arcsinh(m/2); q=np.exp(-w0); k1=(1+q)**2/(2*(1+q*q)); print('beta=%g m=%g: 2 omega_0 = %.4f, q=%.4f, kappa_1=%.4f'%(beta,m,2*w0,q,k1))
    w,v,TE,B,x=run(0.,.5); r=w/w[0]; print('eps=0: energies',np.round(-np.log(abs(r[1:8])),4)); ts=(0,1,2,3,4,6,8,12,16)
    c,_,_,_=cov(w,v,TE,B,ts); print('eps=0: Cov(E(t),B(0)) =',' '.join('%+.3e'%z for z in c))
    even=lambda v: np.array([abs(v[:,k].reshape(no,n)-v[:,k].reshape(no,n)[:,::-1]).max()<1e-6 for k in range(12)])
    lo,hi,ep=(float(sys.argv[3]),float(sys.argv[4]),float(sys.argv[5])) if len(sys.argv)>5 else (k1-.02,1.02,.02)
    for kap in np.linspace(lo,hi,9):
        out=[]
        for eps in (ep,ep/2):
            w,v,TE,B,x=run(eps,kap); c,e,b,r=cov(w,v,TE,B,ts); k=[j for j in range(1,12) if abs(b[j])+abs(e[j])>1e-12 and even(v)[j]][0]; sg=np.sign(v[:,k]@(x*x*v[:,0])); out.append((sg*e[k]/eps,sg*b[k]/eps,c))
        rb=(1+1/r[k])/2; print('kappa=%.4f  e1/eps=%+.5f %+.5f  b1/eps=%+.5f %+.5f  (o_E,o_B)=(%+.4f,%+.4f)  Cov at t=8,12,16: %+.2e %+.2e %+.2e  Ebar+B amplitude/eps %+.5f'%(kap,out[0][0],out[1][0],out[0][1],out[1][1],(1+q)**2-2*kap*(1+q*q),4*(1-kap),*out[1][2][-3:],rb*out[1][0]+out[1][1]))
