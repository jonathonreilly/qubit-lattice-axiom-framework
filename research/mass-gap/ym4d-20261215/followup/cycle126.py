"""WT126 & CY126, finite algebra only. Python 3, NumPy."""
from itertools import product
from math import log, pi, sqrt
import numpy as np

def tr(a):
    return float(np.trace(a))

def power(a, k):
    return np.linalg.matrix_power(a, k)

def cost(p, k):
    a = np.sqrt(p)
    return tr(power(a.T @ a, k))

def test_cycles(p, k):
    q, m, fourier = 0., 0., 0j
    for x in product(range(len(p)), repeat=k):
        for y in product(range(p.shape[1]), repeat=k):
            a = np.prod(p[x, y])
            b = np.prod(p[x, y[1:]+y[:1]])
            q += sqrt(a*b)
            m += min(a,b)
            fourier += sqrt(a*b)*np.exp(.37j*log(a/b))
    d = p**(.5+.37j)
    assert abs(fourier-np.trace(power(d@d.conj().T,k))) < 1e-10
    assert abs(q-cost(p,k)) < 1e-10
    r = log(cost(p,k-1)/q)
    assert q/(3*pi*sqrt(k)*(6+r)) <= m <= q+1e-12
    return q,m

def replacement(t, k):
    # input indices z,x,y. T below is the density of one cycle edge.
    p=t.sum(1)
    a=np.sqrt(p)
    g=power(a.T@a,k-1)
    q=cost(p,k)
    T=a*(a@g)/q
    assert abs(T.sum()-1)<1e-11
    assert k*np.sum(T*np.log(T/p)) <= -log(q)+1e-10
    tilted=T[:,None,:]*t/p[:,None,:]
    indep=tilted.sum(2)[:,:,None]*T[:,None,:]/T.sum(1)[:,None,None]
    i=np.sum(tilted*np.log(tilted/indep))
    aug=np.sqrt(t.reshape(-1,t.shape[-1]))
    b=np.sqrt(t.sum(0))
    qa=tr(aug.T@aug@g)
    qm=tr(b.T@b@g)
    out=cost(t.sum(0),k)
    assert -log(qa/q)<=i+1e-11 and qa<=qm+1e-11
    assert qm<=q**(1-1/k)*out**(1/k)+1e-11
    assert -log(out)<=-log(q)+k*i+1e-10
    return out<q-1e-5

if __name__=='__main__':
    for j in (1,5,9):
        d=j/10
        p=np.array([[1+d,1-d],[1-d,1+d]])/4
        q,m=test_cycles(p,2)
        assert abs(q-1+d*d/2)<1e-12 and abs(m-1+d/2)<1e-12
        for k in (3,4,5): test_cycles(p,k)
        # A hidden binary coordinate, with a useless old observation.
        assert replacement(p[None,:,:],3)
    rng=np.random.default_rng(126)
    for k in (2,3,4,9,17):
        for _ in range(30):
            t=np.exp(rng.normal(size=(4,3,5))*2)
            replacement(t/t.sum(),k)
    # OP126, copied bit with fresh flips against independent bits.
    channel=np.array([[15,1],[1,15]])/16
    for src,ref in ((np.eye(2)/2,49/256),(np.ones((2,2))/4,0)):
        law=channel.T@src@channel
        assert law[1,1]-.25==ref
        assert (law[1,1]*2-.5)**2==4*ref**2
    print("Cyclic minima and Fourier check, 150 vertex tests, hidden-bit and soft-bit controls passed.")
