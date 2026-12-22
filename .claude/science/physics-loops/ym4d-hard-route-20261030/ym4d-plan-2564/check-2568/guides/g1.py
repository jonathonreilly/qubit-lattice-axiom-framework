import numpy as np, math
rng=np.random.default_rng(25681)
def build(n,q,kind):
    # nearest-neighbour block form on rows 0..n+1 (0 and n+1 are the omitted endpoints), returned on rows 1..n
    N=(n+2)*q; L=np.zeros((N,N))
    for t in range(n+1):
        i=slice(t*q,(t+1)*q); j=slice((t+1)*q,(t+2)*q)
        if kind=='chain':   # sum |w_{t+1}-w_t|^2, one colour copy each
            B=np.hstack([-np.eye(q),np.eye(q)])
        elif kind=='rand':
            B=rng.normal(size=(q+rng.integers(0,q+1),2*q))
        elif kind=='twist': # orthogonal transport with random contraction
            O,_=np.linalg.qr(rng.normal(size=(q,q))); B=np.hstack([-np.eye(q)*rng.uniform(.5,2),O*rng.uniform(.5,2)])
        elif kind=='trap':  # w_{t+1}=x w_t with x>1 left of the middle and <1 right of it: localized soft mode
            x=1.8 if t<(n+1)/2 else 1/1.8
            B=np.hstack([-x*np.eye(q),np.eye(q)])/math.sqrt(max(x,1))
        k=np.r_[np.arange(t*q,(t+2)*q)]
        L[np.ix_(k,k)]+=B.T@B
    L+=1e-9*np.eye(N)*np.trace(L)/N
    if kind in('rand','twist') and rng.random()<.5:
        # lower the diagonal as far as positivity on the union allows: signed charges occur
        S=L[q:-q,q:-q]; lo=np.linalg.eigvalsh(S)[0]; L-=0.999*lo*np.eye(N)
    return L[q:-q,q:-q]
worst=0; bad=0; cnt=0; neg=0; bad25=0
for trial in range(4000):
    kind=['chain','rand','twist','trap'][trial%4]; q=int(rng.integers(1,4)); m=int(rng.integers(2,7))
    cells=[int(c) for c in rng.integers(1,6,size=m+1)] if trial%3 else [int(rng.integers(2,6))]*(m+1)
    s=np.cumsum([0]+cells); n=s[-1]-1
    if n*q>60 or n<2: continue
    L=build(n,q,kind); rows=lambda a,b: np.arange((a)*q,(b-1)*q)   # component indices of rows a+1..b-1
    inv=np.linalg.inv(L)
    P=np.zeros_like(L)
    for i in range(1,m+1):
        k=rows(s[i-1],s[i+1]); P[np.ix_(k,k)]+=np.linalg.inv(L[np.ix_(k,k)])
    loads=[rng.normal(size=n*q)]
    g=np.zeros(n*q)
    for i in range(1,m+1): g[(s[i]-1)*q:s[i]*q]=rng.normal(size=q)
    loads.append(g)
    C=np.linalg.cholesky(P); Ci=np.linalg.inv(C); ev,V=np.linalg.eigh(Ci@inv@Ci.T); loads.append(Ci.T@V[:,-1])   # worst load
    for g in loads:
        w=inv@g; E2=g@w; D=g@P@g; ratio=E2/D
        W=w.reshape(n,q)
        c=np.array([-(W[j]@L[j*q:(j+1)*q,(j+1)*q:(j+2)*q]@W[j+1]) for j in range(n-1)])  # c between rows j+1 and j+2
        neg+=int((c<0).any())
        h=[]
        for i in range(1,m):
            cc=c[s[i]-1:s[i+1]-1]
            h.append(0. if (cc<=0).any() else 1/np.sum(1/cc))
        bound=math.pi**2/(2*E2)*sum(h); cnt+=1
        if ratio-1>bound*(1+1e-9)+1e-7: bad+=1
        if bound>0: worst=max(worst,(ratio-1)/bound)
        if ratio>1+1e-6:
            K=1+(ratio-1)*(1-1e-6); H=2*(K-1)*E2/(math.pi**2*(m-1)); ok=False
            for i in range(1,m):
                cc=np.sort(c[s[i]-1:s[i+1]-1])
                if (cc>0).all() and h[i-1]>H and all(cc[:r].sum()>r*r*H for r in range(1,len(cc)+1)): ok=True
            bad25+=not ok
print('cases',cnt,'violations of (24):',bad,' of (25):',bad25,' cases with a negative charge:',neg,' largest (ratio-1)/bound: %.4f'%worst)
