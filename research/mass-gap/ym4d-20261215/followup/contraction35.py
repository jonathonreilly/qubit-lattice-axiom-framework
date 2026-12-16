"""Finite saddle test for SC35. No sampling of gauge fields."""
import numpy as np
from math import cos, sin

def mul(q,p):
    s, v = q[0], q[1:]
    t, w = p[0], p[1:]
    return np.r_[s*t-v@w,s*w+t*v+np.cross(v,w)]

def conj(q):
    return q*np.array([1.,-1.,-1.,-1.])

def mat(l,r):
    return np.stack([mul(mul(l,e),conj(r)) for e in np.eye(4)],axis=1)

def axis(i,t):
    return np.r_[cos(t), sin(t)*np.eye(3)[i]]

def compute(gamma):
    n, u = 4, [0.,1.,2.,1.]
    dim = [4,9,3,3]
    laps = [np.zeros((n*n*d,n*n*d)) for d in dim]
    for x,y in np.ndindex(n,n):
        for j in range(2):
            i0 = n*x+y
            i1 = n*((x+1-j)%n)+(y+j)%n
            z = gamma*u[(y,x)[j]]
            l,r=axis(j,z),axis(j,-z/2)
            left, right = mat(l,l)[1:,1:],mat(r,r)[1:,1:]
            for D,d,A in zip(laps,dim,[mat(l,r),np.kron(left,right),left,right]):
                a,b = slice(d*i0,d*(i0+1)),slice(d*i1,d*(i1+1))
                D[a,a]+=np.eye(d)
                D[b,b]+=np.eye(d)
                D[a,b]-=A
                D[b,a]-=A.T
    floor = np.array([np.linalg.eigvalsh(d)[0] for d in laps])
    D = laps[0]
    q = np.tile(np.eye(4)[0],n*n)
    v = np.tile(np.eye(4)[3],n*n)
    correction = (D@q).reshape(-1,4)[:,0]
    assert np.max(abs((D@q).reshape(-1,4)[:,1:])) < 1e-12
    curvature = v@D@v - correction.sum()
    tangent = np.zeros_like(v)
    tangent[3] = 1
    assert tangent@D@tangent-correction[0] > 0
    def energy(t):
        a = np.tile(axis(2,t),n*n)
        return a@D@a/2
    dt = 1e-3
    finite = (energy(dt)+energy(-dt)-2*energy(0))/(dt*dt)
    assert np.isclose(curvature,finite,rtol=5e-5,atol=1e-8)
    assert np.all(floor>0) and curvature<0<v@D@v
    print('gamma',gamma,'floors/gamma^2',np.round(floor/gamma**2,6),
          'curvature/(n gamma)^2', round(float(curvature/(n*gamma)**2),6))

for g in (.02,.01):
    compute(g)
