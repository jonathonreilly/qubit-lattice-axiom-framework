# Guide for (Y10) and the constant in (Y3): lazy walk K=1-Delta/16 on faces, u=(1/16) sum_{k=n}^{n'-1} K^k e_p.
# Norms of d*u, du; 3<d*u,d*b> summed over scales against (3/2)(1-|K^N e|^2).  Torus side 48 (kernel range << 48).
import numpy as np, os, time
assert os.environ.get("OPENBLAS_NUM_THREADS")=="1"
N=48; k=2*np.pi*np.fft.fftfreq(N); kr=2*np.pi*np.arange(N//2+1)/N
s=4*np.sin(k/2)**2; sr=4*np.sin(kr/2)**2
lam=s[:,None,None,None]+s[None,:,None,None]+s[None,None,:,None]+sr[None,None,None,:]
K=1-lam/16
def real(f): return np.fft.irfftn(f,s=(N,)*4,axes=(0,1,2,3))
# face orientation (0,1).  d* gives edges along 0 (difference in 1) and along 1 (difference in 0);
# d gives cubes (0,1,m), m=2,3 (difference in m).  All are single first differences of the scalar kernel.
scales=[0,1,4,16,64]; tot=0; prev=None
print("  n   r   |d*u|_1/r  |du|_1/r  |d*u|_inf r^3  |du|_inf r^3   3<d*u,d*b>")
for n,n2 in zip(scales[:-1],scales[1:]):
    uh=sum(K**j for j in range(n,n2))/16; r=max(1,np.sqrt(n)); u=real(uh)
    dif=lambda f,m: np.roll(f,1,axis=m)-f
    ds=[dif(u,1),dif(u,0)]; du=[dif(u,2),dif(u,3)]
    b=real(K**n+K**n2); db=[dif(b,1),dif(b,0)]
    pair=3*sum((x*y).sum() for x,y in zip(ds,db)); tot+=pair
    print(f"{n:4d} {r:4.0f}   {sum(abs(x).sum() for x in ds)/r:8.4f}  {sum(abs(x).sum() for x in du)/r:8.4f}  {max(abs(x).max() for x in ds)*r**3:10.4f}  {max(abs(x).max() for x in du)*r**3:10.4f}   {pair:.6f}",flush=True)
e=(real(K**scales[-1])**2).sum()
print("sum over scales",tot," (3/2)(1-|K^N e|^2) =",1.5*(1-e)," |K^64 e|^2 =",e," times N^2:",e*64**2)
