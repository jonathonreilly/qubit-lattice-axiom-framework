# referee 6: random tests of Lemmas W1, W2, (W.1), 8.6(c) on symmetric models G(x,y)=sum_i mu_i(y)^x = sum_i mu_i(x)^y
# models: products/sums built from G(x,y)=sum over species of closed gases; exactly symmetric: G = exp(-l x y) * prod_j prod_{k}(1-e^{-x w_j(k,y)})^{-2} is symmetric only
# approximately on a lattice, so use 2D lattice Gaussian determinants (exactly symmetric) with several masses, plus area-law sectors.
import numpy as np, sys
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 0)
def g_gauss(x,y,ms):  # log of prod_modes (1-e^{-x w})^{-1}, w from lattice dispersion with mass m
    t=0.0
    for m in ms:
        p=2*np.pi*np.arange(y)/y
        w=2*np.arcsinh(np.sqrt(m*m+4*np.sin(p/2)**2)/2)
        t+=-np.log1p(-np.exp(-x*w)).sum()
    return t
def e_gauss(y,ms):
    t=0.0
    for m in ms:
        p=2*np.pi*np.arange(y)/y
        t+=-0.5*(2*np.arcsinh(np.sqrt(m*m+4*np.sin(p/2)**2)/2)).sum()
    return t
def logG(x,y,mod):
    # sum over sectors a: c_a e^{-s_a x y} * gaussian det with masses ms_a (each term symmetric under x<->y)
    v=[np.log(c)-s*x*y+x*e_gauss(y,ms)+g_gauss(x,y,ms) for (c,s,ms) in mod]
    M=max(v); return M+np.log(sum(np.exp(u-M) for u in v))
def e(y,mod): return max(-s*y+e_gauss(y,ms) for (c,s,ms) in mod)
bad=0; tested=0; worst=0; worstW=0
for trial in range(4000):
    ns=rng.integers(1,4)
    mod=[]
    for a in range(ns):
        k=rng.integers(1,3); ms=list(np.exp(rng.uniform(np.log(.15),np.log(3),size=k)))
        mod.append((1.0 if a==0 else float(rng.integers(1,4)),0.0 if a==0 else float(np.exp(rng.uniform(-6,0))),ms))
    # leading coefficient must be integer multiplicity; top must be unique
    D=int(rng.integers(3,9))
    # check exact symmetry
    if abs(logG(D,2*D,mod)-logG(2*D,D,mod))>1e-7: bad+=1; print("asym",mod); continue
    g=lambda x,y: logG(x,y,mod)-x*e(y,mod)
    s0=np.expm1(g(D,2*D))
    if not (0<s0<=1/40): continue
    tested+=1
    for k in range(0,3):
        Dk=2**k*D; sk=np.expm1(g(Dk,2*Dk))
        if sk<1e-11: break
        r=18*sk/(18*s0)**(2**k); worst=max(worst,r)
        for M in rng.integers(2*Dk,4*Dk,size=3):
            r2=np.expm1(g(Dk,int(M)))/(4.2*sk); worstW=max(worstW,r2)
print("tested",tested,"asym",bad,"max 18 s_k/(18 s_0)^(2^k)",worst,"max s(D_k;M)/(4.2 s_k)",worstW)
