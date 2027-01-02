# 2060 thin-box sum S(n)=(1/(4n^2)) sum_{i,j=1}^{n-1} cos(pi i/n)/lambda_ij ; claim ~ log(n)/(8 pi) (c_H=1)
import numpy as np
def S(n):
    i=np.arange(1,n); I,Jg=np.meshgrid(i,i,indexing='ij')
    lam=4*np.sin(np.pi*I/(2*n))**2+4*np.sin(np.pi*Jg/(2*n))**2
    return np.sum(np.cos(np.pi*I/n)/lam)/(4*n*n)
ns=[64,128,256,512,1024,2048]; v=[S(n) for n in ns]
for a,b,n in zip(v,v[1:],ns): print(n,"->",2*n," slope per log =",(b-a)/np.log(2)," target 1/(8pi)=",1/(8*np.pi))
