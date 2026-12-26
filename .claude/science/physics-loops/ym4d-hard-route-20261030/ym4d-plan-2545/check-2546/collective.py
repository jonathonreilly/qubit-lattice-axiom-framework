# Collective force, exact rationals.  N real coordinates per row, permutation symmetric.
# Collective coordinate X=N^{-1/2} sum x_i has stiffness g*N and one-step factor z; the N-1 relative
# coordinates are independent from row to row with unit stiffness.  Each diagonal force variance stays O(1).
from fractions import Fraction as Fr
import sys
sys.path.insert(0,'.')
from gaussrow import run, Ring
import random
def model(N,g,z,c,L,n,tau):
    gc=g*N; Z=1-z**(2*L)
    cov=lambda d:(z**d+z**(2*L-d))/((1-z*z)*Z*gc)
    v0=cov(0); S=[];r=[];k=[];W=[];Dm=[]
    for j in range(n+1):
        cR=cov(L-j); s2=v0-cR*cR/v0; a_=cov(tau+j); b_=cov(L-tau)
        al=(a_-cR*b_/v0)/s2; be=(b_-cR*al)/v0
        S.append(al*a_+be*b_)
        if j==n: break
        Mc=gc*(1+z*z)-1/s2; Mi=Mc/N; D=1+Mi; lam=1/(D*s2); mu=al/(lam+c); v2=mu*mu/(D*D)
        r.append(al*al*s2*lam/(lam+c)); k.append(v2*(Mc-Mi)); W.append(al*al*s2*(lam/(lam+c))**2+v2*Mc); Dm.append(D)
        assert D>=1+Mi and r[-1]**2<=(S[0] if j<0 else 10**9)*W[-1]
    S0=S[0]; B=sum(r)/(n*S0); K=c*max(sum(k),0)/(n*S0)
    for j in range(n): assert r[j]**2<=(S[j]-S[j+1])*W[j], 'one row'
    lhs=n*c*B*B; f=1-S[n]/S0; full=f*((c+1)*B+K); diag=f*(c+1)*B
    assert lhs<=full,'(5)'
    return S0,S[n]/S0,B,K,sum(r)/sum(S[:n]),lhs,full,diag,Dm[0]
if __name__=='__main__':
    # cross check of the closed form against the full ring program at small N
    rng=random.Random(1)
    for N in (2,3,4):
        g=Fr(1);z=Fr(3,4);gc=g*N; off=lambda A,B:[[ (A-B)/N+(B if i==q else 0) for q in range(N)] for i in range(N)]
        Lam=off(gc*(1+z*z),Fr(1)); C=off(gc*z,Fr(0)); q=[Fr(0)]*(N*8); 
        for a in range(N): q[N+a]=Fr(1)
        bad=run(Lam,C,8,2,[q],Fr(1,20),rng); s=model(N,g,z,Fr(1,20),4,2,1); print('   closed form: Sn/S0 %.4f B %.4f K %.4f'%(s[1],s[2],s[3]))
    hdr='   N       Ea      c      n   D      Sn/S0   V-ratio   B       K        K/T     (5) lhs   (5) rhs   without k   verdict without k'
    def row(N,z,c,L,n,tau,g):
        s=model(N,g,z,c,L,n,tau); T=n*c
        print('%7d %.5f %.3f %5d %.3f  %.5f  %.4f  %.4f  %9.3f %9.3f  %.5f  %.5f  %.5f  %s'%(N,1-float(z),c,n,s[8],s[1],s[4],s[2],s[3],s[3]/T,s[5],s[6],s[7],'VIOLATED' if s[5]>s[7] else 'ok'))
    print('EXACT rationals, rho=1, T=n a, half period L=8/E a'); print(hdr)
    for N in (1,16,256): row(N,Fr(31,32),Fr(1,8),256,12,2,Fr(1))
    print('floating point scan (guide), half period L=12/(E a)'); print(hdr)
    for (z,c,n,tau) in ((0.999,0.01,200,10),(0.9999,0.01,200,10),(0.99999,0.01,200,10),(0.999,0.01,2000,10)):
        for N in (1,10,100,1000,10000,100000,1000000): row(N,z,c,int(12/(1-z)),n,tau,1.0)
