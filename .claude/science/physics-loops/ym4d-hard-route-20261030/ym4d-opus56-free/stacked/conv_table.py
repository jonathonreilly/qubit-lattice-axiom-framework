# table of L(d) = -log(w/w(1)), w = g*g, d = 1-c, for the Monte Carlo program mcgent.c. g by quadrature on SU(2) directly (all terms positive, no cancellation).
# w(U) = int g(U V^-1) g(V) dV ; U = rotation phi about z: V = (cos a, sin a * n): with x = n_z : c(V) = cos a, c(UV^-1) = cos phi cos a + sin phi sin a x ; dV = (2/pi) sin^2 a da dx/2
import numpy as np, sys
beta=float(sys.argv[1]); r=float(sys.argv[2]); out=sys.argv[3]; dmax=float(sys.argv[4]) if len(sys.argv)>4 else .8
b=beta*(1+8*r/3)/2; zg=(3+32*r)/(3+8*r); print('beta',beta,'r',r,'b',b,'zeta_w',zg/4)
s=lambda c:(1-c)*(1+(4*r/3)*(1+c))
xa,wa=np.polynomial.legendre.leggauss(600); xx,wx=np.polynomial.legendre.leggauss(400)
def logw(phi):
    # integrate a in [0,pi] with extra resolution near phi/2 (split), x in [-1,1] with resolution near 1
    tot=[]; 
    w0=6/np.sqrt(max(4*b,1)); a0=phi/2; cuts=sorted(set([0.,max(0.,a0-w0*3),max(0,a0-w0),min(np.pi,a0+w0),min(np.pi,a0+3*w0),np.pi]))
    terms=[]
    for lo,hi in zip(cuts[:-1],cuts[1:]):
        if hi-lo<1e-14: continue
        a=(hi-lo)/2*xa+(hi+lo)/2; W=wa*(hi-lo)/2
        # x = 1 - y^2*2, y in [0,1] : resolution near x = 1
        y=(xx+1)/2; Wy=wx/2; x=1-2*y*y; J=4*y
        C=np.cos(phi)*np.cos(a)[:,None]+np.sin(phi)*np.sin(a)[:,None]*x[None,:]
        E=-beta*(s(C)+s(np.cos(a))[:,None]); A=(2/np.pi)*np.sin(a)[:,None]**2*W[:,None]*Wy[None,:]*J[None,:]/2
        terms.append((E.ravel(),A.ravel()))
    E=np.concatenate([t[0] for t in terms]); A=np.concatenate([t[1] for t in terms]); m=E.max(); return m+np.log((A*np.exp(E-m)).sum())
n=2001; d=np.linspace(0,dmax,n); L0=logw(0.); L=np.array([L0-logw(np.arccos(1-x)) for x in d]); np.savetxt(out,L,header='%d %.17g'%(n,dmax),comments='')
ph=np.array([.02,.04,.06]); y=np.array([L0-logw(p) for p in ph]); M=np.array([[p*p/2,-p**4/24,p**6] for p in ph]); q=np.linalg.solve(M,y); print('fit: A/b = %.6f  B/b = %.5f   L(dmax) = %.1f'%(q[0]/b,q[1]/b,L[-1]))
