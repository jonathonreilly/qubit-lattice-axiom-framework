# Independent re-implementation: dense matrices, no Fourier transform, Heun steps, explicit zero-sum projection.
import numpy as np
def lap_torus(N):
    n=N*N; K=np.zeros((n,n)); idx=lambda a,b:(a%N)*N+(b%N)
    for a in range(N):
        for b in range(N):
            i=idx(a,b)
            for j in (idx(a+1,b),idx(a,b+1)):
                K[i,i]+=1;K[j,j]+=1;K[i,j]-=1;K[j,i]-=1
    return K
def ric(M,J):
    n=len(M); P=np.linalg.inv(M+np.ones((n,n))/n)-np.ones((n,n))/n
    return J@(4*np.eye(n)-4*M*P+2*M@(P*P)@M)@J
def run(N,h=0.02):
    M=lap_torus(N); n=len(M); J=np.eye(n)-np.ones((n,n))/n; tr0=np.trace(M); t=0; H=[]
    ev0=np.linalg.eigvalsh(M)[1:]
    frac404=None
    while True:
        r=-ric(M,J)/(2*np.pi); ev=np.linalg.eigvalsh(M)[1:]
        if frac404 is None and t>=4.04: frac404=(np.trace(M)/tr0, (ev/ev0).min())
        rate=np.linalg.norm(r,2)/ev.min(); dt=min(h,0.02/rate)
        r2=-ric(M+dt*r,J)/(2*np.pi); M=M+0.5*dt*(r+r2); M=0.5*(M+M.T); t+=dt
        f=np.trace(M)/tr0; H.append((t,f))
        if f<0.01: break
    (a,x),(b,y)=H[-40],H[-1]
    return b+y*(b-a)/(x-y), frac404
for N in (3,4,6,8):
    ts,f=run(N); print('transverse side',N,'t* = %.3f'%ts,' stiffness left at ln L = 4.04 b: mean %.3f, softest-mode ratio %.3f'%f)
