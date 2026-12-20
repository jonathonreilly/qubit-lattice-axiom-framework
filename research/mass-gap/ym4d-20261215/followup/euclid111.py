"""Finite diagnostics for EO111. No Monte Carlo or asymptotic verification."""
from itertools import product
from math import exp, pi
import numpy as np
from scipy.special import iv


def wilson_saddle():
    """Actual spatial Wilson faces at n=4. Check the tilted minimum and gauges."""
    rng = np.random.default_rng(111)
    n = 4
    coords = list(product(range(n),repeat=3))
    V = n**3
    ends = np.mod(np.array(coords)[:,None,:]+np.eye(3,dtype=int),n)
    other = ((ends[...,0]*n+ends[...,1])*n+ends[...,2])
    faces = np.array([(3*x+i,3*other[x,i]+j,3*other[x,j]+i,3*x+j)
                      for x in range(V) for i,j in ((0,1),(0,2),(1,2))])
    subset = [3*i for i,(x,y,z) in enumerate(coords) if x%2==0 and y%2==0]
    assert len(set(faces[subset].flat)) == 4*len(subset)
    def mul(a,b):
        return np.concatenate((a[...,:1]*b[...,:1]-(a[...,1:]*b[...,1:]).sum(-1, keepdims=True),
            a[...,:1]*b[...,1:]+b[...,:1]*a[...,1:]+np.cross(a[...,1:], b[...,1:])),axis=-1)
    def unit(a):
        return a/np.linalg.norm(a,axis=-1,keepdims=True)
    def conj(a):
        return a*np.array([1.,-1.,-1.,-1.])
    def trace(row):
        a,b,c,d = [row[col] for col in faces.T]
        return mul(mul(a,b),conj(mul(d,c)))[:,0]
    def action(row):
        return (1-trace(row)).sum()
    q = unit(np.array([1.,0.,0.,0.])+0.0004*rng.normal(size=(3*V,4)))
    g = np.zeros_like(q)
    # The spatial action is affine in each quaternion separately.
    # The two opposite basis points extract its ambient derivative.
    for e in range(3*V):
        for j in range(4):
            u=q.copy()
            u[e]=np.eye(4)[j]
            s=action(u)
            u[e]*=-1.
            g[e,j]=(s-action(u))/2
    g -= (q*g).sum(-1,keepdims=True)*q
    center = q*np.sqrt(1-(g*g).sum(-1,keepdims=True)/4)+g/2
    def cost(row):
        return action(row)+np.sum((row-center)**2)
    ratios=[]
    for scale in [1e-5,.001,.1,10.]:
        u=unit(q+scale*rng.normal(size=q.shape))
        ratios.append((cost(u)-cost(q))/np.sum((u-q)**2))
        a=unit(rng.normal(size=(V,4)))
        au=mul(mul(a.repeat(3,0),u),conj(a[other.ravel()]))
        np.testing.assert_allclose(trace(au),trace(u),rtol=0,atol=3e-15)
        assert cost(au)-cost(q) >= .125*np.sum((trace(u)[subset]-trace(q)[subset])**2)
    assert min(ratios) > .9 and max(ratios)<12.
    print("n=4 tilted Wilson costs per squared distance",*[round(x,6) for x in ratios])


def main():
    wilson_saddle()
    # A single SU(2) link with a fixed admissible six-staple field.
    # The answer is 2 I_1(|a|)/|a| by the S^3 class integral.
    m, L = 6, 18
    K = 12*m+1
    y = np.array([0.0, 0.2726, 0.481])
    n = np.arange(K**3, dtype=np.int64)
    th, ph, ps = (2*pi*((n * K**i % K**3)/(K**3)+y[i]) for i in range(3))
    weights_ph = np.ones_like(ph)
    for j in range(1, L+1):
        weights_ph -= 2*np.cos(2*j*ph)/(4*j**2-1)
    assert np.min(weights_ph) >= 1/(2*L+1)-2e-14
    weight = 2*np.sin(th)**2*weights_ph
    q = np.stack((np.cos(th), np.sin(th)*np.cos(ph),
                  np.sin(th)*np.sin(ph)*np.cos(ps),
                  np.sin(th)*np.sin(ph)*np.sin(ps)), axis=1)
    a = np.array([0.83, -1.22, 3.87, 2.01])
    r = np.linalg.norm(a)
    actual = np.mean(weight*np.exp(q@a))
    reference = 2*iv(1, r)/r
    assert abs(actual-reference) < 2e-12
    assert abs(weight.mean()-1) < 2e-14
    print("one-link weighted nodes", len(n), "mass %.10f" % weight.mean(),
          "integral %.10f class %.10f" % (actual, reference))
    # All three-coordinate frequencies below K tested at smaller radices.
    for k in range(2,8):
        for x in product(range(1-k,k),repeat=3):
            assert ((x[0]+x[1]*k+x[2]*k*k)%(k**3)==0) == (not any(x))
    print("radix nonaliasing exhausted in dimension 3 at K=2,...,7")
    # Pair-law identification, real finite transfer, common endpoints.
    V = np.array([[0.8, 0.1, 0.9], [0.2, 0.2, 0.7], [0.1, 0.71, 0.2],
                  [0.21, 0.11, 0.41], [0.8, 0.11, 0.18]])
    T = V@V.T
    p = np.array([0.12, 0.15, 0.20, 0.32, 0.21])
    h = 3
    H = np.linalg.matrix_power(T, h)
    W = H*np.sqrt(p)
    A = W@W.T
    # Compute the long circle by powers separately from the Gram.
    Q = np.outer(p,p)*np.linalg.matrix_power(T, 2*h)**2
    Q /= Q.sum()
    R = np.sqrt(Q)
    s = np.linalg.svd(R, compute_uv=False)
    eig = np.linalg.eigvalsh(A)[::-1]
    np.testing.assert_allclose(s/s[0], eig/eig[0], atol=1e-12)
    assert abs(np.trace(R)/s[0] - np.trace(A)/eig[0]) < 1e-13
    print("pair-law heat %.10f second %.10f" % (np.trace(R)/s[0], s[1]/s[0]))
    # A hidden two-state mode. The high-frequency sign has both values
    # exactly equally often on any such grid away from cosine zeros.
    k, d = 5, 6
    t = (np.arange(2*k**(d-1))+.13)/(2*k**(d-1))
    for shift in (0., .33, .891):
        f = np.sign(np.cos(2*pi*(k**(d-1)*t+shift)))
        np.testing.assert_equal([np.mean(f), np.mean(f**2)], [0., 1.])
    for S in (20, 200, 2000):
        a = 1./S
        B = 2*round(S*np.log(S)/2)
        r = exp(-a/S**2)
        sig = r**S
        c = (1+r**(2*B))/(1+r**B)**2
        print("hidden sign S=%d B=%d purity %.9f signal %.9f" % (S,B,c,sig))
        assert sig > .99 and .5 <= c < .501

if __name__ == "__main__":
    main()
