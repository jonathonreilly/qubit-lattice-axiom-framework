"""G9. The joint invariant test (16)/(18) in a small solvable analogue (guide): 2D Ising strips, spatial ring N = period 2L.
No train: gamma_V is the diameter marginal. The supremum over |H|<=1 invariant under common translations equals
 D(P) = E | average over common translations of |f|^2/E|f|^2 - 1 |.
Fixed before the run: at high temperature D must decrease in P. At low temperature with a mark whose reading differs between the two phases
 (Q = s+1/2) D must NOT tend to zero without a selector and must stay above, and approach, the phase spread integral |C_chi - C|/C of (18).
The same sup without invariance is printed as a control: it need not decrease."""
import numpy as np
def strip(N,J,c,t0=1):
    S=1<<N; bits=((np.arange(S)[:,None]>>np.arange(N))&1)*2-1
    E=(bits*np.roll(bits,-1,axis=1)).sum(1); v=np.exp(J*E/2)
    same=np.array([[np.exp(J),np.exp(-J)],[np.exp(-J),np.exp(J)]]); K=np.array([[1.0]])
    for _ in range(N): K=np.kron(same,K)
    U=v[:,None]*K*v[None,:]; U/=np.linalg.norm(U,2)
    L=N//2; X=bits[:,0]+c
    pw=lambda n: np.linalg.matrix_power(U,n) if n>0 else np.eye(S)
    D0=pw(L); A=(pw(t0)*X[None,:])@pw(L-t0); Z=(D0**2).sum(); mu=D0**2/Z; f2=(A/D0)**2; Y=(mu*f2).sum(); g=f2/Y
    sh=((np.arange(S)<<1)&(S-1))|(np.arange(S)>>(N-1)); perm=np.arange(S); avg=np.zeros_like(g)
    for _ in range(N): avg+=g[np.ix_(perm,perm)]; perm=sh[perm]
    avg/=N
    return (mu*abs(avg-1)).sum(),(mu*abs(g-1)).sum(),Y
for J,c,name in ((0.15,0.0,'high temperature, Q=s'),(0.30,0.0,'nearer to critical, Q=s'),(0.65,0.5,'low temperature, Q=s+1/2')):
    out=[]
    for N in (4,6,8,10): out.append(strip(N,J,c))
    print('%-28s invariant sup D: '%name+' '.join('%.4f'%x[0] for x in out)+'   all H: '+' '.join('%.4f'%x[1] for x in out)+'   Y: '+' '.join('%.4f'%x[2] for x in out))
J=0.65; m=(1-np.sinh(2*J)**-4)**0.125
cp,cm=(m+.5)**2,(m-.5)**2
print('phase spread for the low temperature case with <s>=+-m and factorised readings: %.4f'%(abs(cp-cm)/(cp+cm)))
