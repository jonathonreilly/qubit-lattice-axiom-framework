# GUIDE: exact moment identity for the transverse (static) sign, toy H = p^2/2 + (x^2y^2+y^2z^2+z^2x^2)/2 on R^3
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sla
def ops(n,w):
    a=sp.diags(np.sqrt(np.arange(1,n)),1); x=(a+a.T)/np.sqrt(2*w); p2=-(w/2)*(a-a.T)@(a-a.T); return (x@x).tocsr(),(p2/2).tocsr()
for n,w in ((24,2.2),(30,2.5),(36,2.8)):
    q,k=ops(n+4,w); q=q[:n,:n];k=k[:n,:n]
    ev=np.arange(0,n,2); q=q[ev][:,ev];k=k[ev][:,ev]; m=len(ev); I=sp.identity(m)   # even sector contains the vacuum and all needed states
    k3=lambda A,B,C: sp.kron(sp.kron(A,B),C,format='csr')
    Q=[k3(q,I,I),k3(I,q,I),k3(I,I,q)]; K=[k3(k,I,I),k3(I,k,I),k3(I,I,k)]
    A=[.5*Q[1]@Q[2],.5*Q[0]@Q[2],.5*Q[0]@Q[1]]; W=A[0]+A[1]+A[2]; H=K[0]+K[1]+K[2]+W
    E,O=sla.eigsh(H,k=1,sigma=0.5); E0=E[0]; O=O[:,0]
    Lh=(H-E0*sp.identity(m**3)).tocsc(); solve=sla.factorized(Lh+1e-9*sp.identity(m**3))
    def mom(f,g): # int_0^inf u^2/2 <f;e^{-uL} g> = <f, L^-3 g>
        P=lambda v: v-O*(O@v)
        g=P(g); 
        for _ in range(3): g=P(solve(g))
        return P(f)@g
    par=mom(-(K[0]+K[1]+K[2])@O,W@O)
    perp=mom((-K[0]+A[1]+A[2])@O,(-K[1]-K[2]+A[0])@O)
    print("basis %d  E0=%.8f   u^2 moment: parallel %+.8f   transverse %+.8f"%(n,E0,par,perp))
