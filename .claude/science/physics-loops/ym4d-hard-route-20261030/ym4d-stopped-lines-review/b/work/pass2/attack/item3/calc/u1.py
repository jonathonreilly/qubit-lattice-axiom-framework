# Same slab, compact U(1) Wilson action sum_p (1 - cos theta_p): order-1/b coefficient of H_b(s).  I_s(b) = -F2/b^2 + ...
import numpy as np, sys
def W2(s,alpha):
    n=s; a=alpha/s**2; W=3*(s-1); nv=W+1; V=n**3; u=np.eye(3,dtype=int); o=np.zeros(3,int); lk=lambda t,i:3*(t-1)+i
    P=[]
    for i in range(3):
        ph=-a if i==0 else 0.0
        P.append(([(W,o,1),(W,u[i],-1),(lk(1,i),o,-1)],ph))
        for t in range(1,s-1): P.append(([(lk(t,i),o,1),(lk(t+1,i),o,-1)],ph))
        P.append(([(lk(s-1,i),o,1)],ph))
    for t in range(1,s):
        for i,j in ((0,1),(0,2),(1,2)): P.append(([(lk(t,i),o,1),(lk(t,j),u[i],1),(lk(t,i),u[j],-1),(lk(t,j),o,-1)],0.0))
    A=np.zeros((n,n,n,nv,nv))
    for p,ph in P:
        for sk,ok,ek in p:
            for sl,ol,el in p:
                r=(ol-ok)%n; A[r[0],r[1],r[2],sk,sl]+=np.cos(ph)*ek*el
    Ah=np.fft.fftn(A,axes=(0,1,2)); G0=np.zeros((nv,nv)); G0[:W,:W]=np.linalg.inv(Ah[0,0,0,:W,:W].real); ld=np.linalg.slogdet(Ah[0,0,0,:W,:W].real)[1]
    Ah[0,0,0]=np.eye(nv); ld+=np.linalg.slogdet(Ah)[1].sum(); Ah=np.linalg.inv(Ah); Ah[0,0,0]=G0
    G=np.fft.ifftn(Ah,axes=(0,1,2)).real        # G(r;A,B), r = position of B minus position of A
    m=len(P); g=np.zeros((m,m,n,n,n))
    for x,(p,_) in enumerate(P):
        for y,(q,_) in enumerate(P):
            for sk,ok,ek in p:
                for sl,ol,el in q:
                    d=ol-ok; g[x,y]+=ek*el*np.roll(G[:,:,:,sk,sl],tuple(-d),axis=(0,1,2))   # value at site r of plaquette y
    c=np.array([np.cos(ph) for _,ph in P]); sn=np.array([np.sin(ph) for _,ph in P]); v=np.array([g[x,x,0,0,0] for x in range(m)])
    # S = sum 1-cos(theta+ph): D3 = -sin(ph), D4 = -cos(ph)
    w=V*(-(c*v*v).sum()/8-np.einsum('x,y,xyabc->',sn,sn,g**3)/12-np.einsum('x,x,y,y,xyabc->',sn,v,sn,v,g)/8)
    return w,0.5*ld
h=0.1
for s in map(int,sys.argv[1:]):
    w0,l0=W2(s,0.);w1,l1=W2(s,h);w2,l2=W2(s,2*h)
    F2=(4*2*(w1-w0)/h**2-2*(w2-w0)/(4*h*h))/3; F1=(4*2*(l1-l0)/h**2-2*(l2-l0)/(4*h*h))/3
    print('U(1) s=%d F=%.8f  -F2=%.6f  W2(0)/s^4=%.5f'%(s,F1,-F2,w0/s**4),flush=True)
