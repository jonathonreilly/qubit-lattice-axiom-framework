# free-intercept weighted fit of b(H-b-F) = A + B/b at s=2 (three simulated couplings)
import numpy as np
b=np.array([8.,16.,32.]); y=np.array([-0.993,-1.065,-1.117]); e=np.array([0.004,0.007,0.014])
X=np.vstack([np.ones(3),1/b]).T; W=np.diag(1/e**2)
C=np.linalg.inv(X.T@W@X); p=C@X.T@W@y; r=(y-X@p)/e
print("free fit: A = %.4f +- %.4f, B = %.3f +- %.3f, chi2 = %.2f (1 dof)"%(p[0],C[0,0]**.5,p[1],C[1,1]**.5,(r**2).sum()))
A=-1.139994; w=1/(e*b)**2; B=((y-A)/b/e**2).sum()/((1/b/e)**2).sum(); r=(y-A-B/b)/e
print("A fixed at the two-loop code value: B = %.3f, chi2 = %.2f (2 dof)"%(B,(r**2).sum()))
print("A(free)/A(code) - 1 = %.4f +- %.4f"%(p[0]/A-1,C[0,0]**.5/abs(A)))
