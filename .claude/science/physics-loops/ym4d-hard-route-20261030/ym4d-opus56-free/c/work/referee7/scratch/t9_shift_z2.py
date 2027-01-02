# Independent test of the vacuum shift  log Z = n log lambda_Y(N) - n N |Y| * E_p[1-<Omega_h,Omega_vh>] + ...   (the finite-group form of  -1/2 alpha_Y |Y| n N varpi)
# G=Z_2, d=3, |Y|=2.  (i) sheet overlap <Omega_+,Omega_-> of K^{1/2}e^{-V}K^{1/2} against Yang's m (exact, disordered matter = ordered dual)
# (ii) full Z_2 gauge theory by duality: layers of 2d Ising (weights 1/u) coupled by weights 1/r_L, r_L=1-2eps; top eigenvalue, slope in eps
import math
def conv2(v,pos,a,b):   # kernel [[a,b],[b,a]] on bit pos
    st=1<<pos; out=v[:]
    for base in range(0,len(v),2*st):
        for i in range(base,base+st):
            x=v[i];y=v[i+st]; out[i]=a*x+b*y; out[i+st]=b*x+a*y
    return out
def sheet(N,u,tw):     # weights w=1+u s s'; K^{1/2} has eigenvalues 1, sqrt(u)
    su=math.sqrt(u); a,b=(1+su)/2,(1-su)/2
    dg=[]
    for s in range(1<<N):
        x=1.0
        for i in range(N):
            ss=1 if ((s>>i)&1)==((s>>((i+1)%N))&1) else -1
            if i==0: ss*=tw
            x*=1+u*ss
        dg.append(x)
    v=[1.0]*(1<<N); l=0
    for it in range(200):
        w=v
        for i in range(N): w=conv2(w,i,a,b)
        w=[x*y for x,y in zip(w,dg)]
        for i in range(N): w=conv2(w,i,a,b)
        nn=math.sqrt(sum(x*x for x in w)); w=[x/nn for x in w]
        d=max(abs(x-y) for x,y in zip(v,w)); v=w
        if d<1e-13: break
    # sign: K^{1/2} v >0
    w=v
    for i in range(N): w=conv2(w,i,a,b)
    if w[0]<0: v=[-x for x in v]
    return nn,v
yang=lambda u:(1-(2*u/(1-u*u))**4)**.125
print(" u     N   <O+,O->        Yang m      difference   lambda_0(-)/lambda_0(+)")
for u in (0.1,0.2,0.3):
    for N in (4,6,8,10):
        lp,op=sheet(N,u,1); lm,om=sheet(N,u,-1)
        o=sum(x*y for x,y in zip(op,om)); print("%.2f %3d   %.10f  %.10f  %+.2e   %.8f"%(u,N,o,yang(u),o-yang(u),lm/lp),flush=True)
def full(N,u,eps):    # dual transfer matrix on 2 layers x N spins, both interlayer bonds of Y=Z_2
    rL=1-2*eps; L=2*N; D=1<<L; dg=[]
    for s in range(D):
        x=1.0
        for z in range(2):
            for i in range(N):
                if ((s>>(z*N+i))&1)!=((s>>(z*N+(i+1)%N))&1): x*=u
        for i in range(N):
            if ((s>>i)&1)!=((s>>(N+i))&1): x*=rL*rL
        dg.append(math.sqrt(x))
    v=[1.0]*D; l=0
    for it in range(400):
        w=[x*y for x,y in zip(v,dg)]
        for i in range(L): w=conv2(w,i,1.0,u)
        w=[x*y for x,y in zip(w,dg)]
        nn=math.sqrt(sum(x*x for x in w)); w=[x/nn for x in w]
        d=max(abs(x-y) for x,y in zip(v,w)); v=w
        if d<1e-12: break
    return math.log(nn)
print("\nfull theory, |Y|=2.  s1 = -(log Lambda(eps)-log Lambda(0))/(N|Y|eps); s2 = s1 with the holonomy average log mean_h lambda_0(h)/lambda removed; ext = 2 s2(eps/2)-s2(eps)")
for N,us in ((4,(0.1,0.15)),(6,(0.1,0.2,0.25))):
    for u in us:
        l0=full(N,u,0.0); lp=sheet(N,u,1)[0]; lm=sheet(N,u,-1)[0]; mean=math.log(.5*(1+(lm/lp)**2)); old=None
        for eps in (0.04,0.02,0.01):
            dl=full(N,u,eps)-l0; s1=-dl/(2*N*eps); s2=-(dl-mean)/(2*N*eps)
            print("N=%d u=%.2f eps=%.2f  s1 %.6f  s2 %.6f  ext %s   1-m^2=%.6f"%(N,u,eps,s1,s2,"%.6f"%(2*s2-old) if old else "   --   ",1-yang(u)**2),flush=True); old=s2
