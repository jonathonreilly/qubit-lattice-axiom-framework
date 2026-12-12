"""Quadrature convergence for R5 on the 4^4 box (m2=1). Guide only."""
import numpy as np
import two_cut_scalar as T
n=[4,4,4,4]; V=256
Lint={(i,j):T.lap_int(n,3,i,j).astype(float) for i in (0,1) for j in (0,1)}
H={k:v+np.eye(2*V) for k,v in Lint.items()}
ld={k:np.linalg.slogdet(v)[1] for k,v in H.items()}
M=ld[1,1]-ld[1,0]-ld[0,1]+ld[0,0]
X=H[1,0]-H[0,0]; Y=H[0,1]-H[0,0]
for nodes in (4,6,8,12):
    xs,ws=np.polynomial.legendre.leggauss(nodes); xs=(xs+1)/2; ws=ws/2
    q=0.0
    for si,wi in zip(xs,ws):
        for tj,wj in zip(xs,ws):
            Hi=np.linalg.inv(H[0,0]+si*X+tj*Y); q+=wi*wj*(-np.trace(Hi@X@Hi@Y))
    print(f"nodes={nodes} quadrature={q:.15f} direct={M:.15f} diff={q-M:.3e}")
