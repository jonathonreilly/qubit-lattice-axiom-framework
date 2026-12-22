# Prediction for G3, made before g3.py is run.  Rotor chain rows 0..4 (V=-beta sum cos(t_{j+1}-t_j)), components on rows 1,2,3,
# windows {1,2} and {2,3}; every row is integrated.  At a critical point with bond signs kappa the leading local operator on components is
# E0 + Lambda_I, Lambda = chain Laplacian with weights kappa on ALL rows, E0 = sum of |negative eigenvalues|.  Two windows: K = 1/(1-s).
import numpy as np, itertools
def lap(k):
    n=len(k)+1; L=np.zeros((n,n))
    for j,c in enumerate(k): L[j,j]+=c; L[j+1,j+1]+=c; L[j,j+1]-=c; L[j+1,j]-=c
    return L
rows=[]
for k in itertools.product((1,-1),repeat=4):
    L=lap(k); ev=np.linalg.eigvalsh(L); E0=-ev[ev<-1e-12].sum(); U=L[1:4,1:4]+E0*np.eye(3)
    S=U[np.ix_([0,2],[0,2])]-np.outer(U[[0,2],1],U[1,[0,2]])/U[1,1]; s=abs(S[0,1])/np.sqrt(S[0,0]*S[1,1])
    rows.append((1/(1-s),k,int((ev<-1e-12).sum()),E0,np.linalg.eigvalsh(U)[0]))
for r in sorted(rows,key=lambda r:-r[0]): print('K=%.4f signs %s index %d E0=%.4f floor %.4f'%(r[0],r[1],r[2],r[3],r[4]))
