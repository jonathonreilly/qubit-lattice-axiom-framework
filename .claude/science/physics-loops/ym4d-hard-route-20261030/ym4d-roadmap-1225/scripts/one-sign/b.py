# controls: Maxwell and the canonical massless scalar, X=T11-T22, Wick contraction from the propagator 1/(4 pi^2 x^2), at three displacements of length 1; and the limit (5) for a massive free scalar shell.
import numpy as np, itertools as it
def hess(p): n=p; r2=n@n; return 2*np.eye(4)/r2**2-8*np.outer(n,n)/r2**3   # <d_i phi d_j phi> = -d_i d_j (1/x^2)
def scal(p): K=hess(p); D=np.diag([0,1,-1,0.]); return 2*np.trace(D@K@D@K.T)
def F(p):
    K=hess(p); G=np.zeros((4,)*4)
    for i,b,j,c in it.product(range(4),repeat=4): G[i,b,j,c]=(b==c)*K[i,j]-(b==j)*K[i,c]-(i==c)*K[b,j]+(i==j)*K[b,c]
    return G
def maxw(p):  # X = F_1b F_1b - F_2b F_2b
    G=F(p); s=[(1,1.),(2,-1.)]; t=0
    for (i,u) in s:
        for (j,v) in s:
            for b in range(4):
                for c in range(4): t+=2*u*v*G[i,b,j,c]**2
    return t
q=1/np.sqrt(2)
for n,f in (('scalar',scal),('maxwell',maxw)):
    P,Z,V=f(np.array([0,1.,0,0])),f(np.array([0,0,0,1.])),-f(np.array([0,q,q,0])); print(n,'P:Z:V',P,Z,V,'I/V',(7*P+Z-8*V)/V,'M/V',(P+3*Z-4*V)/V)
