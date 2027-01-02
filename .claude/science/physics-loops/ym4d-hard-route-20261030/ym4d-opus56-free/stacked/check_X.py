# X > 0: closed form at N/2, X = (V^2/24) sum_p [2 (sum_a l_a)(sum_a m_a) + 4 sum_a l_a m_a], l_a(p) = sum_E <F_p^a F_E^a>^2, m_a(p) = sum_B <F_p^a F_B^a>^2; Feynman gauge momentum sums. Compare with tw2x.c (3 x 1^3: .03442388, 3 x 2^3: 1.47356606, 3 x 3^3: 15.98798068)
import numpy as np, itertools
def X(N,S):
    dims=np.array([N,S,S,S]); V=N*S**3; pl=list(itertools.combinations(range(4),2))
    r=[np.arange(d) for d in dims]; n=np.stack(np.meshgrid(*r,indexing='ij'),-1).reshape(-1,4)
    sites=n.copy(); xs=np.array([(N-1)//2,0,0,0]); L=np.zeros((V,6,3)); M=np.zeros((V,6,3))
    for a in range(3):
        nu=np.array([0.]+[0. if j==a else .5 for j in range(3)]); k=2*np.pi*(n+nu)/dims; d=np.exp(1j*k)-1; kk=(abs(d)**2).sum(1)
        F=np.zeros((V,6,4),complex)                       # F_mn = d_m A_n - d_n A_m
        for q,(m,nn) in enumerate(pl): F[:,q,nn]=d[:,m]; F[:,q,m]=-d[:,nn]
        for src,sel,out in ((xs,[q for q in range(6) if pl[q][0]==0],L),(np.zeros(4),[q for q in range(6) if pl[q][0]>0],M)):
            for q in sel:
                amp=np.einsum('kpm,km->kp',F,F[:,q].conj())/kk[:,None]/V         # <F_p(k) F_q(k)*>
                ph=np.exp(1j*(sites@k.T-(k@src)[None,:]))                      # sites x k
                c=ph@amp; out[:,:,a]+=c.real**2+c.imag**2
    return V**2/24*(2*L.sum(2)*M.sum(2)+4*(L*M).sum(2)).sum()
for N,S in ((3,1),(5,1),(3,2),(5,2),(3,3)): print(N,S,'X = %.8f'%X(N,S))
