# Guide: infinite-lattice 4D Green function G = (-Delta)^{-1}, -Delta = 8 - sum of shifts,
# G(x) = int_0^inf e^{-8t} prod_mu I_{x_mu}(2t) dt (scaled Bessel ive for stability).
import numpy as np
from scipy.special import ive
from scipy.integrate import quad
from functools import lru_cache
@lru_cache(maxsize=None)
def G(x):
    x = tuple(sorted(abs(c) for c in x))
    f = lambda t: np.prod([ive(c,2*t) for c in x])   # e^{-2t} I_c(2t) each, product gives e^{-8t} prod I
    val=0.0; a=0.0
    for b in [1,10,100,1000,1e4,1e5,1e6]:
        v,_ = quad(f,a,b,limit=500,epsabs=1e-15,epsrel=1e-12); val+=v; a=b
    # tail beyond 1e6: integrand ~ (4 pi t)^{-2}; tail = 1/(16 pi^2 * 1e6)
    val += 1/(16*np.pi**2*1e6)
    return val
if __name__=="__main__":
    print("G(0)=%.10f G(e1)=%.10f G(0)-G(e1)=%.10f (exact 1/8)"%(G((0,0,0,0)),G((1,0,0,0)),G((0,0,0,0))-G((1,0,0,0))))
    print("G(e4)-G(e1+e4)=%.8f"%(G((0,0,0,1))-G((1,0,0,1))))
