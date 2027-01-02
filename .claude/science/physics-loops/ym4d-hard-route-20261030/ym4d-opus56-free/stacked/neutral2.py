# leading order of the covariances for Theorem K: S_EB = Cov(sum O_P, sum O_Q), also S_EE, S_BB with the centred electric part; ratio R = (EE+2EB+BB)/(EE-2EB+BB)
import numpy as np
from neutral import props, plaq
def cov(C,A,B,kap):          # A, B: lists of plaquettes (x,m,n)
    tot=0.
    for a in A:
        L1,c1=plaq(*a)
        for b in B:
            L2,c2=plaq(*b)
            q1=[(1.,u,v) for u,v in L1]+[(-kap,u,u) for u in c1]; q2=[(1.,u,v) for u,v in L2]+[(-kap,u,u) for u in c2]
            for f,u,v in q1:
                for g,y,z in q2: tot+=f*g*(C(u-y)*C(v-z)+C(u-z)*C(v-y))
    return tot
E=lambda t:[((t,0,0,0),0,i) for i in (1,2,3)]; B=lambda t:[((t,0,0,0),j,k) for j,k in ((1,2),(1,3),(2,3))]
if __name__=='__main__':
    m2=1.; C=props(m2,34,n=40); q=np.exp(-2*np.arcsinh(np.sqrt(m2)/2)); k1=(1+q)**2/(2*(1+q*q))
    kap=.9; print('m2=1, kappa=.9: limit of S_EB/C(t)^2 = %.4f'%(72*(1-kap)*((1+q)**2-2*kap*(1+q*q))))
    for t in (0,1,2,3,4,5,6,7,8,10,12,16,24,32): print('  t=%d S_EB/C(t)^2 = %+.5f'%(t,cov(C,E(t),B(0),kap)/C((t,0,0,0))**2))
    # ratio: amplitudes at threshold  Ebar: 3*(1+q^-2)/2*((1+q)^2-2k(1+q^2)),  B: 12(1-k); zero of the sum:
    c=(1+q**-2)/2; ks=(3*c*(1+q)**2+12)/(6*c*(1+q*q)+12); print('kappa* with (Ebar+B) amplitude zero: %.6f'%ks)
    for t in (2,4,6,8,10,12,16,24,32):
        EE=(2*cov(C,E(t),E(0),ks)+cov(C,E(t+1),E(0),ks)+cov(C,E(t-1),E(0),ks))/4; EB=(cov(C,E(t),B(0),ks)+cov(C,E(t-1),B(0),ks))/2; BB=cov(C,B(t),B(0),ks)
        print('  t=%d R = %.5f   t^2 R = %.3f'%(t,(EE+2*EB+BB)/(EE-2*EB+BB),t*t*(EE+2*EB+BB)/(EE-2*EB+BB)))
