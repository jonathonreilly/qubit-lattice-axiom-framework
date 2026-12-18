"""Two wirings on the SU(2) square of FR62. Deterministic floating quadrature."""
import numpy as np
b = .18
n = 12
angles = np.pi*np.arange(1,n+1)/(n+1)
nodes = 2*np.cos(angles)
w = 2*np.sin(angles)**2/(n+1)
x = np.ix_(*([nodes]*4))
measure = np.prod(np.array(np.broadcast_arrays(*np.ix_(*([w]*4)))), axis=0)
def paths(t,edges):
    v, d = 0., 0.
    for mask in range(16):
        deg = [0]*4
        for k,(i,j) in enumerate(edges):
            if (mask>>k)&1:
                deg[i]+=1
                deg[j]+=1
        a = b**(sum(deg)//2)
        r, dr = np.exp(-12*t), np.exp(-32*t)
        for i in (1,2,3):
            a = a * [1.,r*x[i],1.+dr*(x[i]**2-1)][deg[i]]
        v = v+a*[1.,r*x[0],1.+dr*(x[0]**2-1)][deg[0]]
        d = d+a*[0.,r,2*dr*x[0]][deg[0]]
    return v,d
def score(t):
    u,du = paths(t,[(0,1),(1,2),(2,3),(3,0)])
    p,dp = paths(t,[(0,1),(0,1),(2,3),(2,3)])
    diff = du/u-dp/p
    u /= (1+b**4)
    p /= (1+b*b)**2
    assert max(abs((measure*z).sum()-1) for z in (u,p)) < 1e-12
    return np.sum(measure*u*np.log(u/p)),16*np.sum(measure*u*(4-x[0]**2)*diff**2)
D = 2*np.log1p(b*b)-np.log1p(b**4)
T,W = np.polynomial.legendre.leggauss(56)
I = sum(w*score(t+1)[1] for t,w in zip(T,W))
print('D, initial KL, integrated relative Fisher %.9f %.9f %.9f'%(D,score(0)[0],I))
assert max(abs(I-D),abs(score(0)[0]-D))<1e-9
for t in (.01,.05,.1):
    e=1e-6
    d=(score(t-e)[0]-score(t+e)[0])/(2*e)
    s=score(t)[1]
    print('t %.2f, negative KL slope %.8f, relative Fisher %.8f'%(t,d,s))
    assert abs(d-s)<1e-8
