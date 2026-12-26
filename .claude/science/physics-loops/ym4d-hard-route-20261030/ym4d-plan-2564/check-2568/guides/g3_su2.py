# same local form as g3_predict.py, but three colours share each inverted bond (antipode on S^3): E0 = 3 * sum|negative eigenvalues| of one colour
import numpy as np, itertools
def lap(k):
    n=len(k)+1; L=np.zeros((n,n))
    for j,c in enumerate(k): L[j,j]+=c; L[j+1,j+1]+=c; L[j,j+1]-=c; L[j+1,j]-=c
    return L
def K(k,cols):
    L=lap(k); ev=np.linalg.eigvalsh(L); E0=-cols*ev[ev<-1e-12].sum(); U=L[1:4,1:4]+E0*np.eye(3)
    S=U[np.ix_([0,2],[0,2])]-np.outer(U[[0,2],1],U[1,[0,2]])/U[1,1]; s=abs(S[0,1])/np.sqrt(S[0,0]*S[1,1]); return 1/(1-s),np.linalg.eigvalsh(U)[0]
for c,name in ((1,'one angle per link'),(3,'unit quaternion per link')):
    r=sorted(((*K(k,c),k) for k in itertools.product((1,-1),repeat=4)),reverse=True)
    print(name,'largest local ratio %.4f at signs %s; at one inverted shared bond %.4f with floor %.4f'%(r[0][0],r[0][2],*K((1,-1,1,1),c)))
