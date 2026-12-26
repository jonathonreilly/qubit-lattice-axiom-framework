# T(N/2) = V^2 beta^2 (<E;E>+<B;B>) at tree level in the twisted box N x S^3 (twist in three planes), analytically continued to t = N/2; all momentum shells.
# Prediction from the two-gluon levels: c_1(N/2)/T(N/2) = const(S) + (536/9)/(64 pi^2) * N/S * (1+O(1/S^2)) for N/S -> infinity.
import numpy as np, itertools, sys
def T(N,S):
    n=np.arange(S); tot=0.
    for a in range(3):
        ks=[2*np.pi/S*(n+(0 if j==a else .5)) for j in range(3)]
        k=np.stack(np.meshgrid(*ks,indexing='ij'),-1).reshape(-1,3)
        kh=2*np.sin(k/2); k2=(kh**2).sum(1); w=2*np.arcsinh(np.sqrt(k2)/2)
        D=1/(2*np.sinh(w)*np.sinh(w*N/2))                # sum over p0 of e^{i p0 t}/(p0^2+k^2)/N at t=N/2
        # electric: F_0i centred at x+i/2 ; magnetic B_i = F_jk centred at x+(j+k)/2
        for kind in (0,1):
            for i,j in itertools.product(range(3),repeat=2):
                st=(kh[:,i]*kh[:,j]-(k2 if i==j else 0)) if kind==0 else ((k2 if i==j else 0)-kh[:,i]*kh[:,j])
                ph=np.cos((k[:,i]-k[:,j])/2)             # real part; +k and -k both occur
                G=(st*ph*D).sum()/S**3
                tot+=.5*G**2
    return (N*S**3)**2*tot
if __name__=='__main__':
    print('T for the 3^4, 5^4, 7^4, 15^4 cubes (continuum: 97.07):',[round(T(x,x),2) for x in (3,5,7,15,31)])
