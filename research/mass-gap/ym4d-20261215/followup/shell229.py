"""Finite self-checks for SH229. No Wilson heat, phase or continuum assertion tested."""
from itertools import combinations, product
import numpy as np

def geometry(r=6,b=3):
    # Check sites of every annular square where a tube cut changes the interaction.
    def tube(z):
        labels = [(i, 1 if x>0 else -1) for i,x in enumerate(z)
                  if r <= abs(x) <= r+b and
                  all(-r+1<=y<=r-2 for k,y in enumerate(z) if k!=i)]
        assert len(labels) <= 1
        return labels[0] if labels else None
    def move(z,i):
        return z[:i]+(z[i]+1,)+z[i+1:]
    cells={z:tube(z) for z in product(range(-r-b,r+b+1),repeat=4)
           if max(map(abs,z))>=r}
    assert sum(t is not None for t in cells.values()) == 8*(b+1)*(2*r-2)**3
    changed=0
    for z in cells:
        for i,j in combinations(range(4),2):
            u,v=move(z,i),move(z,j)
            w=move(u,j)
            if any(x not in cells for x in (u,v,w)):
                continue
            sites=(z,u,v,w)
            if len({cells[x] for x in sites})==1:
                continue
            changed+=1
            assert any(cells[x] and any(x[k] in (-r+1,r-2)
                          for k in range(4) if k!=cells[x][0]) for x in sites)
    assert 0<changed<=8*(b+1)*6*(2*r-2)**2*24
    print("changed original squares",changed)

def marginals():
    # Test a nonsymmetric endpoint tilt and projected coordinates on a PSD power.
    t=np.array([[11,1,2,2],[1,9,3,1],[2,3,12,3],[2,1,3,10]],float)
    t/=np.linalg.norm(t,2)
    b,j=9,4
    c=np.array([[1,1,0,0],[0,0,1,1]])/np.sqrt(2)
    k=c@np.linalg.matrix_power(t,b)@c.T
    a,h=np.array([.005,1]),np.array([.3,.001])
    z=a@k@h
    joint=a[:,None]*k*h[None,:]/z
    u,v=joint.sum(axis=1),joint.sum(axis=0)
    normed=joint/np.sqrt(np.outer(u,v))
    singular=np.linalg.svd(normed,compute_uv=False)
    assert np.isclose(singular[0],1)
    assert not np.isclose(np.linalg.norm(joint,2),1)
    penalty=max(a/np.sqrt(u))*max(h/np.sqrt(v))/z
    assert np.all(singular<=penalty*np.linalg.svd(t,compute_uv=False)[:2]**b+1.e-11)
    assert (singular**2).sum()<=penalty**(j/b)*np.trace(np.linalg.matrix_power(t,j))
    print("tilted singular values",singular)

def cycle():
    for a in (.5,.01):
        prob=np.array([a,1-a])
        for lam in (0.,.4,.99,1.):
            k=(1-lam)+lam*np.diag(1/prob)
            val=sum(np.prod([prob[x[i]]*k[x[i],x[(i+1)%6]] for i in range(6)])
                    for x in product(range(2),repeat=6))-1
            assert np.isclose(val,lam**6)
            if lam>0:
                assert not np.isclose(val,0.) # independent pair on each edge gives zero
    print("shared-cycle test ok")

if __name__=="__main__":
    geometry()
    marginals()
    cycle()

def nested():
    for r,b in [(5,2),(8,3),(1024,125)]:
        lens=[b+1,2*r-2,1,b+1]
        cuts=[a for a in product(range(4),repeat=4)
             if any(i in (0,3) for i in a) and a.count(1)<=2]
        from math import prod
        remaining=sum(prod(lens[i] for i in a) for a in cuts)
        side=sum(prod(lens[i] for i in a[:j]+a[j+1:]) for a in cuts for j in range(4))
        assert remaining+8*(2*r-2)**3*(b+1)==(2*r+2*b+1)**4-(2*r-1)**4
        assert side <=4**5*(b+1)*(2*r)**2
    mats=[np.array([[1.,2.,3.],[.2,.7,.4]]),
          np.array([[1.7,.3],[1.1,.4],[2.,1.]]),np.diag([1.,1.e-4])]
    n=len(mats)
    a=np.linalg.multi_dot(mats)
    assert sum(np.linalg.svd(a,compute_uv=False)**(2/n))<=prod(np.linalg.norm(x,'fro')**(2/n) for x in mats)
    print("collar volume, lateral count and product power ok")

if __name__=="__main__":
    nested()
