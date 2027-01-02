"""G3. The polynomial of 5.4 against very light tails and a gapped tail (guide).
mu has density exp(-c (rho/(rho-x))^q) on (0,rho). Fixed before the run, for eta = 0.2, u = b = 1:
 FAIL if 0 <= p <= 1 is violated on the support, if the absolute coefficient sum exceeds (9), or if
 the certified exponent log(lower bound on sqrt S)/k does not approach log(rho) - eta or better from below as k grows.
Everything is computed from the exact binomial form: p(x) = P(Bin(k+l, x/rho) >= k)."""
import numpy as np
from scipy.special import betainc, gammaln, logsumexp
from math import log, exp, sqrt, floor
eta=0.2
for rho in (1.0,0.7,0.05):
    B=1+1/rho
    z=(1-exp(-0.98*eta/2))/B
    alpha=0.98*(eta/2)/log(1/z)
    for c,q in ((1.0,1.0),(1.0,3.0)):
        # log-mass on a grid clustered at rho
        t=np.concatenate([np.linspace(1e-6,1,200001)])      # t = 1-x/rho
        logw=-c*t**(-q); 
        dt=t[1]-t[0]
        logZ=logsumexp(logw)+log(dt)
        logA0=0.0                                            # normalised measure
        cut=t<alpha/(1+alpha)
        logd=(logsumexp(logw[cut])+log(dt)-logZ) if cut.any() else -np.inf
        for k in (200,2000,20000,200000,2000000):
            l=floor(alpha*k)
            y=1-t
            p=betainc(k,l+1,np.clip(y,0,1))
            assert p.min()>=0 and p.max()<=1+1e-12
            with np.errstate(divide='ignore'):
                logint=logsumexp(logw+np.log(p))+log(dt)-logZ
            j=np.arange(0,l+1)
            logcoef=-k*log(rho)+logsumexp(gammaln(k+j)-gammaln(j+1)-gammaln(k)+j*log(B))
            logbound=-k*log(rho)-l*log(z)-k*log(1-B*z)
            ok9=logcoef<=logbound+1e-6*k
            # certified: (int - d/4)/ (M*coef), M=1, using int >= d/2 when true
            ready=logint>=logd-log(2)
            cert=(logd-log(4)-logcoef)/k if ready else float('nan')
            print('rho %.2f c %.0f q %.0f k %8d  log d %.1f  log int %.1f ready %s (9) ok %s  certified rate %.4f  target %.4f'%(rho,c,q,k,logd,logint,ready,ok9,cert,log(rho)-eta))
