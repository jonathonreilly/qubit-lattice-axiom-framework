# Two exact checks on solvable models for the pieces of Lemma T1 and of 12.5.
# (A) log A <= 4 log Z(b,b) - log Z(2b,2b), i.e. b^2 l_1 >= log Z(2b,2b) - 3 log Z(b,b), on the 2D Ising torus (exchange symmetric).
# (B) area law of 12.5 on small 3D Z_2 gauge tori (t, L, thin side 2) by exact transfer matrices:
#     <W>_{t,L}(R,T) <= ( <P_a P_b>_{t,L} )^{T/t}   (n = 1-dimensional representation, so Y Y^* = 1).
import numpy as np, itertools
def ising(K,b):
    n=2**b; s=1-2*((np.arange(n)[:,None]>>np.arange(b))&1)
    V=np.exp(K/2*(s*np.roll(s,-1,1)).sum(1)); C=np.exp(K*(s@s.T)); return V[:,None]*C*V[None]
def logtr(T,p):
    e=np.linalg.eigvalsh(T); m=np.abs(e).max(); return p*np.log(m)+np.log(((e/m)**p).sum())
def onsager(K):
    k=2*np.sinh(2*K)/np.cosh(2*K)**2; th=(np.arange(200000)+.5)*np.pi/200000
    return np.log(2*np.cosh(2*K))+np.mean(np.log((1+np.sqrt(np.maximum(0,1-(k*np.sin(th))**2)))/2))/2
print('(A) 2D Ising: b, K, b^2 l_1, lower bound log Z(2b,2b) - 3 log Z(b,b), log A, bound on log A')
for b in (4,5):
    for K in (.2,.4407,.7):
        z1=logtr(ising(K,b),b); z2=logtr(ising(K,2*b),2*b); l1=onsager(K)
        print('   %d %.3f %10.5f %10.5f   %8.5f <= %8.5f'%(b,K,b*b*l1,z2-3*z1,z1-b*b*l1,4*z1-z2), z1-b*b*l1<=4*z1-z2+1e-9)
# (B) Z_2 gauge theory on slice (axis y: 2 sites, axis x: L sites), time t. Slice links: x-links (L*2), y-links (L*2).
def gauge(L,beta,t):
    nl=4*L; N=2**nl
    X=lambda i,j:(2*(i%L)+(j%2)); Y=lambda i,j:2*L+(2*(i%L)+(j%2))
    bits=1-2*((np.arange(N)[:,None]>>np.arange(nl))&1).astype(np.int8)
    act=np.zeros(N)
    for i in range(L):
        for j in range(2): act+=bits[:,X(i,j)]*bits[:,Y(i+1,j)]*bits[:,X(i,j+1)]*bits[:,Y(i,j)]
    MV=np.exp(beta/2*act)
    # kernel K = product over links of exp(beta u u'): diagonal in Walsh basis; do matrix products by fast Walsh transform
    def fwt(a):
        a=a.copy(); h=1
        while h<N:
            a=a.reshape(-1,2,h,*a.shape[1:]) if False else a
            a=a.reshape(N//(2*h),2,h,-1); u=a[:,0]+a[:,1]; v=a[:,0]-a[:,1]; a=np.stack([u,v],1).reshape(N,-1); h*=2
        return a
    pc=np.array([bin(i).count('1') for i in range(N)])
    lam=(2*np.cosh(beta))**(nl-pc)*(2*np.sinh(beta))**pc
    # gauge projection with charge at sites a, b: average over site transformations with character
    sites=[(i,j) for i in range(L) for j in range(2)]
    masks=[]
    for (i,j) in sites:
        m=0
        for l in (X(i,j),X(i-1,j),Y(i,j),Y(i,j-1)): m^=1<<l
        masks.append(m)
    def proj(a,charged):
        for k,m in enumerate(masks):
            sg=-1 if sites[k] in charged else 1
            a=(a+sg*a[np.arange(N)^m])/2
        return a
    def apply(a,charged):     # T = MV P K MV
        a=MV[:,None]*a; a=fwt(a); a=lam[:,None]*a; a=fwt(a)/N; a=proj(a,charged); return MV[:,None]*a
    I=np.eye(N)
    T0=apply(I,[]); T0=(T0+T0.T)/2
    out=[]
    e0=np.linalg.eigvalsh(T0); Z=(np.clip(e0,0,None)**t).sum()
    for R in range(1,L//2+1):
        ch=[(0,0),(R,0)]
        Tc=apply(I,ch); Tc=(Tc+Tc.T)/2
        y=np.ones(N)
        for i in range(R): y=y*bits[:,X(i,0)]
        PP=np.trace(np.linalg.matrix_power(Tc,t))/Z
        Tp=[I]
        for _ in range(t): Tp.append(Tp[-1]@T0)
        Cp=[I]
        for _ in range(t): Cp.append(Cp[-1]@Tc)
        P0=proj(I,[]) ; Pc=proj(I,ch)
        for T in range(1,t):
            W=np.trace(Tp[t-T]@(y[:,None]*Cp[T]*y[None]))/Z
            out.append((R,T,W,PP**(T/t),W<=PP**(T/t)+1e-10))
    return out
print('(B) Z_2 gauge, thin side 2: (R,T), <W>, bound (<P_a P_b>)^{T/t}')
for L,beta,t in ((2,.4,3),(2,.8,4),(3,.5,3)):
    for r in gauge(L,beta,t): print('   L=%d beta=%.1f t=%d'%(L,beta,t),'R=%d T=%d  %.6f <= %.6f  %s'%r)
