"""LR55. Conditional force and profile checks. No Wilson scaling fit."""
import math
from itertools import product
import numpy as np
from scipy.special import ive,logsumexp

assert 16/3+3*math.log(972)<26
assert 1/24 < 8/(3*math.pi**3) < 2/(3*math.pi) < 8/(3*math.pi**2)
def check_open(L):
    internal=set()
    sites=set(product(range(L),repeat=4))
    def shift(x,k):
        p=list(x)
        p[k]+=1
        return tuple(p)
    for s in sites:
        for a in range(4):
            if shift(s,a) in sites:
                internal.add((s,a))
    assert len(internal)-L**4+1==3*L**4-4*L**3+1
    bulk=cross=0
    for s in product(range(-1,L),repeat=4):
        for i in range(4):
            for j in range(i):
                face={(s,i),(s,j),(shift(s,i),j),(shift(s,j),i)}
                count=len(face & internal)
                assert count in (0,1,4)
                bulk+=count==4
                cross+=count==1
    assert bulk==6*(L-1)**2*L**2 and cross==24*(L-1)*L**2
    print("open box",L,bulk,cross)
for k in (2,3,5): check_open(k)
# Exact normalized S^3 integral proportional to exp(-r) I_1(r)/r.
for r in (1.e-6,.1,1,10,100,10000):
    assert 2*ive(1,r/2)/ive(1,r)<=2**1.5
# Ten-layer profile and two deterministic wells.
a,b,c,d=np.eye(4)
r=.5*np.array((a,-a,b,-b,c,-c,c,-b,b,-a))
A=2*r-np.roll(r,1,axis=0)-np.roll(r,-1,axis=0)
assert set(np.sum(A*A,axis=1))=={4,2.5}
up=r+np.sqrt(.75)*d
um=r-np.sqrt(.75)*d
for u in (up,um):
    assert np.allclose(np.sum(u*u,axis=1),1)
    H=A+np.roll(u,1,axis=0)+np.roll(u,-1,axis=0)
    assert np.allclose(H,2*u)
# A common neighbor exterior cannot make both systems' forces vanish.
for delta,field in zip(up-um,A):
    v=delta/np.linalg.norm(delta)
    assert np.linalg.norm(field-v*(v@field))>1.5
    # Four units whose transverse face contribution is this field.
    f=field/4
    w=np.sqrt(1-f@f)*d
    ff=(f+w,f-w,f+w,f-w)
    assert np.allclose(sum(ff),field) and all(abs(z@z-1)<1e-12 for z in ff)
    assert max(np.linalg.norm(delta-z*(z@delta)) for z in ff)>.5
print("ten-layer profile, squared transverse field",np.sum(A*A,axis=1))
# Force difference really uses the quaternion isometry, including inversions.
def mult(p,q):
    return np.r_[p[0]*q[0]-p[1:]@q[1:],p[0]*q[1:]+q[0]*p[1:]+np.cross(p[1:],q[1:])]
B=np.array([1.,-3.,2.,2.])/np.sqrt(18)
C=np.array([-.5,.5,.5,.5])
for inv in (np.ones(4),np.array([1,-1,-1,-1])):
    M=np.stack([mult(mult(B,e*inv),C) for e in np.eye(4)],axis=1)
    assert np.allclose(M.T@M,np.eye(4))
    for u,v in zip(up,um):
        force=lambda t: (np.eye(4)-np.outer(B,B))@(M.T@t+3*C)
        f=M@B
        assert np.allclose(M@(force(u)-force(v)),u-v-f*(f@(u-v)))
# Exact missing direction if the central field is allowed to cancel spatially.
assert np.allclose(a+a-a-a,0)
assert np.allclose((np.eye(4)-np.outer(a,a))@(2*a),0)
# A late loss in a bounded observation of a gapless sign product.
for b in (10,100,500):
    h=np.arange(1,b*b+1)
    rand=2*np.mean(-np.expm1(-1/h))
    x=np.exp(-1/(b*b))
    print("bits",b*b,"random-site upper %.8g angle %.8g"%(rand,np.sqrt(2)*x/(1+x*x)))
for w in (1.,100.,1.e4,1.e6):
    h=np.arange(1,20001)
    weight=-h*math.log(4)-2*w/h
    ratio=np.exp(logsumexp(weight-2/h)-logsumexp(weight))
    print("truncated waiting control %.0f %.9f"%(w,ratio))
assert ratio>.998
