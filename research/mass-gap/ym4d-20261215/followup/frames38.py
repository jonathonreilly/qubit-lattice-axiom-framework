"""FR38 finite diagnostics. Geometry and matrix comparisons only."""
from itertools import product
import numpy as np

for d in (2,3,6):
    P=list(product(range(0,3*d,3),repeat=3))
    private={(0,x,y+1,z) for x,y,z in P}
    for x,y,z in P:
        paths={(0,k,0,0) for k in range(x)} | {(1,x,k,0) for k in range(y)} | {(2,x,y,k) for k in range(z)}
        face={(0,x,y+1,z),(1,x,y,z),(1,x+1,y,z),(0,x,y,z)}
        assert not private&paths and face&private=={(0,x,y+1,z)}
    print("cube side",3*d+1,"private links",len(private))

rng=np.random.default_rng(8038)
def rows(z):
    u,s,w=np.linalg.svd(z,full_matrices=False)
    return u@w,s.min()
for _ in range(128):
    z=rng.normal(size=(3,8))
    z[2]*=1.e-4
    u,s,w=np.linalg.svd(z,full_matrices=False)
    cross=np.cross(z.T[None,:,:],z.T[:,None,:])
    area=np.linalg.norm(cross,axis=2)
    j,k=np.unravel_index(area.argmax(),area.shape)
    n=cross[j,k]/area[j,k]
    assert abs(n@z).max()<=3*abs(u[:,-1]@z).max()+1.e-13
    q,t=rows(z)
    z1=z+1.e-6*rng.normal(size=z.shape)
    q1,t1=rows(z1)
    assert np.linalg.norm(q-q1)*min(t,t1)<=np.linalg.norm(z-z1)+1.e-13
    np.testing.assert_allclose(q@q.T,np.eye(3),atol=3.e-14)
    a,b=[np.linalg.qr(rng.normal(size=(3,3)))[0] for _ in range(2)]
    np.testing.assert_allclose((q.T@a@q1)@(q1.T@b@q),q.T@(a@b)@q,atol=3.e-14)
print("128 largest minors, polar stability and shared contractions passed")

# Conditional deletion on a strictly positive reversible 3-state transfer.
r=np.array([[.70,.28,.02],[.28,.71,.01],[.02,.01,.97]])
# Choose a rarer uncoupled third coordinate by tensor product.
x=.01
w=np.sqrt([1-x,x])
k=np.kron(r,np.outer(w,w))
bad=np.diag([0.,1.]*3)
g=np.eye(6)-bad
assert np.linalg.eigvalsh(k).min()>-1.e-13
p=((k@bad@k)/(k@k)).max()
assert abs(p-x)<1.e-12
assert np.linalg.eigvalsh(bad@k@bad)[-1]<=p+1.e-14
top=np.linalg.eigvalsh(g@k@g)[-1]
assert top>=1-p-1.e-12
for b in (2,3,8,30,200):
    z=np.trace(np.linalg.matrix_power(k,b))
    z1=np.trace(np.linalg.matrix_power(g@k@g,b))
    assert (1-p)**b*z-1.e-12<=z1<=z+1.e-12
    assert np.linalg.norm(np.linalg.matrix_power(k,b)-k@np.linalg.matrix_power(g@k,b-1),2)<=(b-1)*p+1.e-12
print("uniform conditional cost",round(p,6),"restricted top",round(top,6))

# Same invariant mass, slow mixing. Conditional smallness is then false.
j=.001*np.outer(w,w)+.999*np.eye(2)
assert abs(w[1]**2-x)<1.e-12 and j[1,1]>.999
print("same rare mass, bad compression norm",round(j[1,1],6))
