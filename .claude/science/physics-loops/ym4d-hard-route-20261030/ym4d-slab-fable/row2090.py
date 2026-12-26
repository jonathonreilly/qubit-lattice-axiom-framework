"""Row 2090's trial fields at Gaussian order.  D = 2 (d=1 -> bd=2), 'last' slice = lower-wall frame.
C: on-link commutator field on the middle s-links.   T: temporal-link field with velocity (u_s(x)+u_s(x-s)) x h,
which in the lower-wall frame is w(x) += k_x, u_i(x) += k_x - k_{x+i}.
Reports the Gaussian loss (D/n^3)(full - c^T V^-1 c) of the two-parameter family {C,T}, and of C alone."""
import sys
import numpy as np
import slabk
def run(n):
    D=2
    J=slabk.kgrid(n)
    A0,A1,A2,N0,N2=slabk.sector_matrices(D,n,J,"last")
    A0[0,0,:]=0;A0[0,:,0]=0;A0[0,0,0]=1;A1[0,0,:]=0;A1[0,:,0]=0
    G=np.linalg.inv(A0); G[0,0,0]=0
    k=2*np.pi*J/n
    K_=len(J)
    MC=np.zeros((K_,4,4),complex); MC[:,1,1]=1j
    MT=np.zeros((K_,4,4),complex)
    ph=1j*(1+np.exp(-1j*k[:,0]))
    MT[:,0,1]=ph
    for i in range(3): MT[:,1+i,1]=ph*(1-np.exp(1j*k[:,i]))
    MT[0,0,:]=0
    def Kof(M): return 0.5*(A0@M+np.conj(np.swapaxes(M,1,2))@A0)
    Ks=[Kof(MC),Kof(MT)]
    GA1=G@A1
    full=np.einsum("kij,kji->",GA1,GA1).real
    GK=[G@K for K in Ks]
    c=np.array([np.einsum("kij,kji->",GA1,g).real for g in GK])
    V=np.array([[np.einsum("kij,kji->",a,b).real for b in GK] for a in GK])
    f=D/n**3
    capCT=c@np.linalg.solve(V,c)
    capC=c[0]**2/V[0,0]; capT=c[1]**2/V[1,1]
    h1=slabk.H1(1,n); h2=slabk.H1(2,n)
    print("n=%d: Gaussian decrement H1(1)-H1(2) = %.6f ; full variance term %.6f"%(n,h1-h2,f*full))
    print("   loss with {C,T}: %.6f  -> certified decrement %.6f ;  C alone: loss %.6f ; T alone: loss %.6f ; no field: loss %.6f"%(
        f*(full-capCT),h1-h2-f*(full-capCT),f*(full-capC),f*(full-capT),f*full))
    print("   optimal coefficients (C,T):",np.linalg.solve(V,c))
for n in (4,8,16): run(n)
