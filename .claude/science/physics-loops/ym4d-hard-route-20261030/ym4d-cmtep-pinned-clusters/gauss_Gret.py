"""GUIDE (floating point). Canonical set G_ret={x: p_k(x,x) <= 1+1/515} in the lattice massive scalar.
Mehler: log p_k(x,x) = sum_l u_l xi_l^2/(1+u_l) - (1/2) sum_l log(1-u_l^2).
So G_ret = {sum e_l xi_l^2 <= T}, e_l=u_l/(1+u_l), T = log(516/515) + (1/2) sum log(1-u_l^2).
Chernoff bounds for H3 (vacuum, eta=1/16384), H4 (periodic 2k slice: xi_l ~ N(0,v_l), v=(1+u^2)/(1-u^2)),
H2 (escape in lag k from the worst x in G_ret). Also theta(k)=prod(1-u)^-1 - 1 (exact Fock trace)."""
import math, numpy as np
from gauss_G import modes, chernoff
ETA, ETA1, ETAP = 1/16384, 1/1024, 1/32768
def rep(mr, L, j):
    u = modes(L, j, mr); e = u/(1+u)
    T = math.log(516/515) + 0.5*np.sum(np.log1p(-u*u))
    v = (1+u*u)/(1-u*u); um = u.max()
    h3 = chernoff(e, T); h4 = chernoff(e*v, T); h2 = chernoff(e*(1-u*u), T*(1-um)**2)
    theta = math.expm1(-np.sum(np.log1p(-u)))
    ok = h3 <= math.log(ETA) and h4 <= math.log(ETAP) and h2 <= math.log(ETA1)
    return theta, T, h3, h4, h2, ok
if __name__ == "__main__":
    for mr in [16, 20, 22, 24, 26, 30]:
        for L in [32, 64]:
            for j in [0, 1, 2, 3]:
                th, T, h3, h4, h2, ok = rep(mr, L, j)
                print(f"mr={mr:>3} L={L:>3} j={j} theta(k)={th:.3e} T={T:.6e} lnP3={h3:9.2f} lnP4={h4:9.2f} lnP2={h2:9.2f} H2-H4={ok}")
    for L in [32, 64]:
        lo, hi = 10.0, 60.0
        for _ in range(14):
            mid = 0.5*(lo+hi)
            if all(rep(mid, L, j)[5] for j in range(4)): hi = mid
            else: lo = mid
        print(f"L={L}: G_ret passes H2,H3,H4 (Chernoff) on all four shapes for m r >= ~{hi:.2f}")
