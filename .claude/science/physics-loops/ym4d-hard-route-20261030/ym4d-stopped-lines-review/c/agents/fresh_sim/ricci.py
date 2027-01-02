# One-loop (Ricci) flow of the "face" model (infinity, b, b) at long X-distances:
# Y-flat links V_j(x,y)=g(x,y)g(x,y+j)^-1, metric b*M on G^Y / G, G=SU(2)=unit S^3.
# dM/dt = -(1/2pi) Ric(M),  t = ln L / b ; the correlation length is exp(t* b), t* = extinction time.
# Check: independent sheets M=const -> Ric=2 -> t* = pi.
import numpy as np
def ric(m,N):
    # m: array N x N of m(k), m[0,0]=0 allowed (gauge zero mode)
    P=np.zeros_like(m); nz=m>1e-14; P[nz]=1/m[nz]
    My=np.fft.ifft2(m).real; Py=np.fft.ifft2(P).real
    # fix the constant so that P is the potential-kernel form (result does not depend on it up to 1/N^2)
    MP=np.fft.fft2(My*Py).real
    P2=np.fft.fft2(Py*Py).real
    return 4-4*MP+2*m*m*P2
def run(N,kind,dt0=0.002,verbose=False):
    k=2*np.pi*np.arange(N)/N
    kx,ky=np.meshgrid(k,k,indexing='ij')
    K=4-2*np.cos(kx)-2*np.cos(ky)
    m=np.ones((N,N)) if kind=='sheet' else K.copy()
    t=0.0; out=[]
    m0loc=m.mean()
    while True:
        r=-ric(m,N)/(2*np.pi)
        if kind!='sheet': r[0,0]=0
        nz=m>1e-12
        # adaptive step: no mode changes by more than 2 percent
        rate=np.max(np.abs(r[nz]/m[nz])); dt=min(dt0,0.02/rate)
        # RK2
        mm=m+0.5*dt*r; r2=-ric(mm,N)/(2*np.pi)
        if kind!='sheet': r2[0,0]=0
        m=m+dt*r2; t+=dt
        out.append((t,m.mean()/m0loc,m[N//2,N//2],m[1,0]/K[1,0] if kind!='sheet' else m[1,0]))
        if m.mean()/m0loc<0.02 or t>60 or np.min(m[nz])<=0: break
        if len(out)>200000: break
    return t,out
for N in (4,8):
    t,out=run(N,'sheet'); print('sheet N',N,'t*',round(t/(1-out[-1][1]),4))
for N in (4,6,8,12,16,24,32):
    t,out=run(N,'face')
    s=[o for i,o in enumerate(out) if i%max(1,len(out)//8)==0]
    print('face N',N,'t_end %.3f'%t,'mean stiffness left %.3f'%out[-1][1],'min-mode note',' | '.join('%.2f:%.2f,%.2f'%(o[0],o[1],o[3]) for o in s))
print('--- refined')
def tstar(N,frac=0.003,dt0=0.001):
    k=2*np.pi*np.arange(N)/N
    kx,ky=np.meshgrid(k,k,indexing='ij'); K=4-2*np.cos(kx)-2*np.cos(ky); m=K.copy(); t=0; m0=m.mean()
    hist=[]
    while m.mean()/m0>frac and t<40:
        r=-ric(m,N)/(2*np.pi); r[0,0]=0; nz=m>1e-14
        dt=min(dt0,0.01/np.max(np.abs(r[nz]/m[nz])))
        mm=m+0.5*dt*r; r2=-ric(mm,N)/(2*np.pi); r2[0,0]=0
        m=m+dt*r2; t+=dt; hist.append((t,m.mean()/m0))
    (t1,a1),(t2,a2)=hist[-200],hist[-1]
    return t2+a2*(t2-t1)/(a1-a2)
for N in (4,6,8,16,32): print('N',N,'t* =',round(tstar(N),3),' -> needed sheet slack s =',round(tstar(N)/np.pi,3))
