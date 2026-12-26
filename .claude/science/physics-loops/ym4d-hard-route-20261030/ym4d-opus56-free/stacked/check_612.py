# GUIDE checks of formulas in the proof of Theorem E: (6.11) closed sums over p0; (6.12) G(a)>=c|a|; (6.13) |sum f(p+a)-f(p)| <= C S |a|^2
import numpy as np
rng=np.random.default_rng(1); worst=0
om=lambda k: 2*np.arcsinh(.5*np.sqrt((4*np.sin(k/2)**2).sum(0)))
for _ in range(200):
    N=int(rng.choice([3,5,7,11])); a0=rng.uniform(-np.pi/N,np.pi/N); k=rng.uniform(-3,3,3); o=om(k); X=N*o; f=N*a0; D=np.cosh(X)-np.cos(f)
    k0=2*np.pi*np.arange(N)/N+a0; kk=4*np.sin(k0/2)**2+4*np.sinh(o/2)**2
    e1=abs(np.prod(kk)/(2*D)-1); e2=abs((4*np.sin(k0/2)**2/kk).sum()-N*(1-np.tanh(o/2)*np.sinh(X)/D)); e3=abs((np.exp(1j*k0*(N-1)/2)*(np.exp(1j*k0)-1)/kk).sum()-N*(np.exp(1j*f)-1)*np.cosh(X/2)/(2*np.cosh(o/2)*D)); worst=max(worst,e1,e2,e3)
print("largest error in (6.11):",worst)
for S in (2,3,4,6,8,12,16,24):
    p=2*np.pi*np.arange(S)/S; P=np.array(np.meshgrid(p,p,p,indexing='ij')).reshape(3,-1); lo,hi1,hi2=9,0,0
    for _ in range(300 if S<16 else 60):
        a=rng.uniform(-np.pi/S,np.pi/S,3)*rng.random()**2; A=np.linalg.norm(a); w=om(P+a[:,None]); w0=om(P); G=(w-w0).sum(); lo=min(lo,G/A); hi1=max(hi1,abs((w-w0)[1:].sum())/(S*A*A)); hi2=max(hi2,abs((np.tanh(w/2)-np.tanh(w0/2))[1:].sum())/(S*A*A))
    print("S=%2d  min G/|a| = %.4f   max |sum'|/(S a^2): omega %.4f  tanh(omega/2) %.4f"%(S,lo,hi1,hi2))
