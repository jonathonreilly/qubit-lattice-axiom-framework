# D=1 kernel mu(k) = sin k_s / lambda(k): infinite-volume tail constants by Richardson in 1/n
import numpy as np
res={}
for n in (64,128,256):
    k=2*np.pi*np.fft.fftfreq(n)
    ks,k1,k2=np.meshgrid(k,k,k,indexing="ij",sparse=True)
    lam=(2-2*np.cos(ks))+(2-2*np.cos(k1))+(2-2*np.cos(k2))
    lam[0,0,0]=1.0
    mu=np.sin(ks)/lam; mu[0,0,0]=0
    mx=np.fft.ifftn(mu); w2=np.abs(mx)**2
    c=np.arange(n); c=np.where(c>n//2,c-n,c)
    r=np.maximum(np.maximum(np.abs(c)[:,None,None],np.abs(c)[None,:,None]),np.abs(c)[None,None,:])
    cs=np.bincount(r.ravel(),weights=w2.ravel(),minlength=n//2+1)
    tail=4*(cs.sum()-np.cumsum(cs))
    res[n]=tail
    print("n=%d: 4 sum mu^2 = %.8f ; R*tail(R) for R=1,2,4,8,16,32:"%(n,4*cs.sum()),[round(float(R*tail[R]),6) for R in (1,2,4,8,16,32)],flush=True)
    del mu,mx,w2,lam,r
for a,b in ((64,128),(128,256)):
    ext=2*res[b][:33]-res[a][:33]
    print("Richardson %d,%d: R*tail_inf(R), R=1,2,3,4,6,8,12,16,24,32:"%(a,b),[round(float(R*ext[R]),6) for R in (1,2,3,4,6,8,12,16,24,32)])
np.save("d1tail_inf.npy",2*res[256][:65]-res[128][:65])
