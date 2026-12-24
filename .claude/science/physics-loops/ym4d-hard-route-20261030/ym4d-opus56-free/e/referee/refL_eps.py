# Referee L: size of eps_5 that the proof of section 3 gives (upper bound for eps_5, i.e. lower bound for log 1/eps_5).  Every constant is taken as small as the proof allows.
from math import log,pi,factorial,atan
b=32.0            # || (d_t -+ d_i) h ||_1 for h >= 0, integral 1, support in |t|+|x| < 1/16: a chord in the direction (1,-+e_i) has parameter length <= 1/16, so >= 2*16
C2=324*b/(4*pi)   # Lemma 2: |mean - p_inf| <= (C2 E/X)^(1/2);  sum over i=1,2,3, cell volume 27, factor 4b
def logM(K):
    X=64*C2*K; B=8*(X+1); eta=1/(128*K)
    w1=(2/pi)*atan((1/16)/(2*B)); w2=1.3863/(log(B)+1+log(16)); w3=2*eta*log(2)/(2.801*B)   # the three harmonic measures, at the values the proof uses
    return 5/(w1*w2*w3),X
def K5(kmin=9):
    best=None
    for k in range(kmin,40):
        d=factorial(k)*8.0**k*2.0**(k-1)     # least possible ||d_t^k rho||_1 for integral 1 and support in |t|<1/8 (Chebyshev)
        s=0.0
        for n in range(0,200000):
            triv=(n+1)*2*(2.0+n)**5
            fil=triv*d/(n-1.0)**k if n>=2 else triv
            t=min(triv,fil); s+=t
            if n>2 and t<1e-6*s/(n+1): break
        if best is None or s<best[0]: best=(s,k)
    return best
two=2*2*3**5
for name,K in (('two lowest bands only (K_5 = %d)'%two,2*two),('all bands, best k (K_5 = %.3g, k = %d)'%K5(),2*K5()[0])):
    L,X=logM(K); print('%s: K = %.3g, X = %.3g, log(1/eps_5) >= log M = %.3g'%(name,K,X,L))
