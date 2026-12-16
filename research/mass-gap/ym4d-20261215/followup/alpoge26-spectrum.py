"""AL26S toy polynomial rank and spectral sandwich diagnostics."""
import math
import numpy as np
from alpoge26 import cubic_rule


def nodes(d):
    z,t,w=cubic_rule(d)
    x=np.stack([z.real,z.imag,t.real,t.imag],axis=-1).reshape((-1,4))
    return x,w.flatten()


def test():
    beta=.3
    q,w=nodes(4) # degree 4 integrates range products of degree 2
    X=np.clip(q@q.T,-1,1)
    x=beta*(1+X)
    P=np.exp(-2*beta)*(1+x+x*x/2)
    C=np.sqrt(w[:,None]*w[None,:])*P
    eig=np.linalg.eigvalsh(C)[::-1]
    p0=np.exp(-2*beta)*(1+beta+beta*beta/2+beta*beta/8)
    p1=np.exp(-2*beta)*(beta+beta*beta)/4
    p2=np.exp(-2*beta)*beta*beta/24
    expected=np.array([p0]+[p1]*4+[p2]*9+[0.]*(len(w)-14))
    assert np.max(np.abs(eig-expected))<1e-12
    delta=(2*beta)**3/math.factorial(3)
    T=np.exp(-beta*(1-X))
    assert np.all(P<=T+1e-14) and np.all(P>=(1-delta)*T-1e-14)
    Ct=np.sqrt(w[:,None]*w[None,:])*T
    et=np.linalg.eigvalsh(Ct)[::-1] # finite check, not exact true Wilson spectrum
    rp=eig[1]/eig[0]
    lo=max(0,(1-delta)*rp-delta);hi=min(1,rp+delta)
    assert lo<=et[1]/et[0]<=hi
    # Actual one-link fundamental spectral ratio (not claim of ordering).
    q2,w2=nodes(18)
    boltz=np.exp(beta*q2[:,0])
    rfund=(w2*boltz)@q2[:,0]/(w2@boltz)
    assert lo<=rfund<=hi
    print(f"polynomial exact-spectrum matrix dimension {len(w)}, nonzero rank 14, max eig discrepancy {np.max(np.abs(eig-expected)):.3g}")
    print(f"r_p={rp:.12f}; one-link actual fundamental ratio ~{rfund:.12f}; illustrative finite sandwich=[{lo:.12f},{hi:.12f}]")
    print("AL26S diagnostics: PASS (finite toy; not physical Wilson cube)")


if __name__=="__main__":
    test()
