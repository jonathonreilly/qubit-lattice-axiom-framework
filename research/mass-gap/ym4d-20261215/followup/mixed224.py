"""MX224 exploratory checks. Run python3 -I mixed224.py with assertions."""
from fractions import Fraction as F
from itertools import product, permutations
from math import sqrt
import numpy as np

# Mixed projection with different conditional sizes represented
# by exact rational weights. The active spin value is an antipodal quaternion.
def mixed():
    rows = list(product((-1, 1), repeat=3))
    q = F(1, 7)  # e^(-2 beta)
    weight = {(x, y): (3+x[0]*x[2]+x[0])*(4+2*y[0]*y[1]+y[1]*y[2])
              * q**sum(a != b for a,b in zip(x,y)) for x in rows for y in rows}
    den = sum(weight.values())
    mu = {k:v/den for k,v in weight.items()}
    def mean(f):
        return sum(mu[k]*f[k] for k in mu)
    def proj(f, obs):
        s,t = {},{}
        for k,p in mu.items():
            a = obs(*k)
            s[a] = s.get(a,0)+p*f[k]
            t[a] = t.get(a,0)+p
        return {k:s[obs(*k)]/t[obs(*k)] for k in mu}
    def loss(u,v):
        return mean({k:(u[k]-v[k])**2 for k in mu})
    f = {(x,y):x[0]+x[1]*x[2]+x[2] for x,y in mu}
    last = proj(f, lambda x,y:y)
    for order in permutations(range(3)):
        a = f
        total, first, differences = F(0), None, []
        for j,i in enumerate(order):
            obs = lambda x,y: (tuple(y[k] for k in order[:j]),
                               tuple(x[k] for k in order[j+1:]))
            b = proj(f, lambda x,y:(obs(x,y),y[i]))
            assert b == proj(a, lambda x,y:(obs(x,y),y[i]))
            assert a == proj(f, lambda x,y:(obs(x,y),y,x[i]))
            S,D = loss(a,proj(a,obs)),loss(a,b)
            assert 4*q*S/(1+q)**2 <= D <= S
            delta = {k:a[k]-b[k] for k in mu}
            for d in differences:
                assert mean({k:delta[k]*d[k] for k in mu}) == 0
            differences.append(delta)
            sw = F(0)
            for k,p in mu.items():
                x,y=k
                z=sum(t for (u,v),t in mu.items() if obs(u,v)==obs(x,y))
                for r,t in mu.items():
                    u,v=r
                    if obs(x,y)==obs(u,v):
                        odds = q**(-((x[i]-u[i])*(y[i]-v[i])//2))
                        sw += p*t/z*(a[k]-a[r])**2/(1+odds)/2
            assert 0 <= sw <= D
            if first is None:
                first = D
            total += D
            a = b
        assert total==loss(f,last) and total-first !=loss(f,last)

def chart():
    rng = np.random.default_rng(512)
    y = rng.normal(size=(33,4))
    y /= np.linalg.norm(y,axis=1)[:,None]
    q = np.exp(rng.normal(size=33))
    beta = 14.
    w0 = np.array([.25,.12,-.1])
    points = np.vstack((w0,w0+1e-4*rng.normal(size=(18,3)),
                        .14*rng.normal(size=(15,3))))
    assert np.max(np.linalg.norm(points,axis=1))<sqrt(3)/2
    w = np.column_stack((np.sqrt(1-np.sum(points**2,axis=1)),points))
    p = np.exp(beta*w@y.T)*q
    p /= p.sum(axis=1)[:,None]
    m = p@y
    x = 9*points+m[:,1:]-points*m[:,:1]/w[:,:1]
    J = ((p[:,None]-p[None,:])*(np.log(p[:,None])-np.log(p[None,:]))).sum(axis=-1)
    assert np.allclose(J,beta*((w[:,None]-w[None,:])*(m[:,None]-m[None,:])).sum(axis=-1))
    assert (J<=beta/4*((x[:,None]-x[None,:])**2).sum(axis=-1)+1e-11).all()
    eps=.1
    ids=np.floor(x*sqrt(beta/eps)).astype(int)
    same=np.all(ids[:,None]==ids[None,:],axis=2)
    assert np.sum(same)>len(w) and np.max(J[same])<=eps
    # Simultaneous variance comparison by quadratic forms.
    def check(probs):
        marginal=probs.mean(axis=0)
        coarse=np.diag(marginal)-np.outer(marginal,marginal)
        actual=np.diag(marginal)-probs.T@probs/len(probs)
        return np.linalg.eigvalsh(actual-(1-eps)*coarse)[0]
    assert all(check(p[same[i]])>=-1e-12 for i in range(len(p)))
    assert check(p)<-1e-4   # Erasing the entire new coordinate fails.
    # Rejecting both labels and retrying changes the intended weights.
    probs=[F(1,3),F(2,3)]
    assert sum(1/p*p for p in probs)==2
    assert probs[0]**2/sum(z*z for z in probs)!=probs[0]

if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    mixed()
    chart()
    print("MX224 mixed channels, swaps and chart controls passed")
