# T3: square norm of the tail kernel when the lattice Green function is cut at radius R.
# kernel A: d ((1-chi) G) d*            (cut of G itself)
# kernel B: [(1-chi) (d G)] d*          (cut of the one-derivative kernel)
# kernel C: (1-chi) [d G d*]            (cut of the full kernel; not of the form needed by the identity)
import numpy as np
N=32
k=2*np.pi*np.fft.fftfreq(N)
K=np.meshgrid(k,k,k,k,indexing='ij')
lap=sum(2-2*np.cos(q) for q in K)
lap[0,0,0,0]=1.0
Gh=1/lap; Gh[0,0,0,0]=0.0
G=np.real(np.fft.ifftn(Gh))
print("G(0)=",G[0,0,0,0])
x=np.arange(N); x=np.where(x>N//2,x-N,x)
X=np.meshgrid(x,x,x,x,indexing='ij')
r=np.sqrt(sum(q.astype(float)**2 for q in X))
def fwd(f,m): return np.roll(f,-1,axis=m)-f      # (d f)(x)=f(x+m)-f(x)
def bwd(f,m): return f-np.roll(f,1,axis=m)
def tail_from_link_kernel(H):
    # H[mu][nu] : link-to-link kernel (from link (0,mu) of p's boundary combination) ; build plaquette comps
    pass
def norm_full(f):
    # sum over q=(y,ab) of |(d f d*)(p,q)|^2 for p=(0,12): second differences of scalar f
    # (d f d*)_{12,ab} = delta structure of  D_i D*_a f
    def DD(i,a): return -bwd(fwd(f,i),a)
    comps={}
    tot=0.0
    for a in range(4):
        for b in range(a+1,4):
            T=np.zeros_like(f)
            # p boundary: +D_1 on nu=2 , -D_2 on nu=1 ; q: +D_a on nu=b, -D_b on nu=a
            for (s1,i,nu1) in ((1,0,1),(-1,1,0)):
                for (s2,c,nu2) in ((1,a,b),(-1,b,a)):
                    if nu1==nu2: T=T+s1*s2*DD(i,c)
            tot+=np.sum(T**2)
    return tot
def norm_B(cut):
    # one-derivative kernel (dG)(p;l), l=(y,nu): comps nu=2: D_1 G, nu=1: -D_2 G ; multiply by cut, then apply d* in q
    L=[None]*4
    L[1]=cut*fwd(G,0); L[0]=-cut*fwd(G,1)
    L[2]=np.zeros_like(G); L[3]=np.zeros_like(G)
    tot=0
    for a in range(4):
        for b in range(a+1,4):
            T=-(bwd(L[b],a)-bwd(L[a],b))
            tot+=np.sum(T**2)
    return tot
def smooth(kind,R):
    t=r/R
    if kind=='linear 1/2..1': c=np.clip(2-2*t,0,1)
    if kind=='linear 0..1': c=np.clip(1-t,0,1)
    if kind=='cos2 1/2..1': c=np.where(t<0.5,1,np.where(t>1,0,np.cos(np.pi*(t-0.5))**2))
    if kind=='cos2 0..1': c=np.where(t>1,0,np.cos(np.pi*t/2)**2)
    if kind=='smoothstep 1/2..1':
        s=np.clip(2-2*t,0,1); c=s*s*(3-2*s)
    if kind=='gauss exp(-t^2)': c=np.exp(-t*t)
    if kind=='exp(-t^4)': c=np.exp(-t**4)
    if kind=='(1-t^2)^2': c=np.where(t<1,(1-t*t)**2,0)
    if kind=='1/(1+t^4)': c=1/(1+t**4)
    if kind=='sharp': c=(t<=1).astype(float)
    return c
print("full kernel norm (should be P(p,p)=1/2):",norm_full(G))
for kind in ['linear 1/2..1','linear 0..1','cos2 1/2..1','cos2 0..1','smoothstep 1/2..1','gauss exp(-t^2)','exp(-t^4)','(1-t^2)^2','1/(1+t^4)','sharp']:
    a=[];b=[]
    for R in (4,6,8,10,12,14):
        c=smooth(kind,R)
        a.append(norm_full((1-c)*G)); b.append(norm_B(1-c))
    print(f"{kind:20s} A*R^4:"," ".join(f"{v*R**4:8.4f}" for v,R in zip(a,(4,6,8,10,12,14)))," B*R^4:"," ".join(f"{v*R**4:8.4f}" for v,R in zip(b,(4,6,8,10,12,14))))
    if kind=='sharp':
        print("   sharp, local powers A:"," ".join(f"{-np.log(a[i+1]/a[i])/np.log((6+2*i)/(4+2*i)):6.2f}" for i in range(5)),"  B:"," ".join(f"{-np.log(b[i+1]/b[i])/np.log((6+2*i)/(4+2*i)):6.2f}" for i in range(5)))
