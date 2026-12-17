"""Finite deterministic diagnostics for odd39. Python 3 standard library."""
from fractions import Fraction as Q
from math import sqrt
def qmul(a,b):
    s,x,y,z=a
    t,u,v,w=b
    return (s*t-x*u-y*v-z*w,s*u+x*t+y*w-z*v,s*v+y*t+z*u-x*w,s*w+z*t+x*v-y*u)
def inv(q): return (q[0],-q[1],-q[2],-q[3])
def adj(q,a): return qmul(qmul(q,a),inv(q))
def add(*xs): return tuple(map(sum,zip(*xs)))
def scale(c,x): return tuple(c*t for t in x)
def unit(q): return scale(1/sqrt(sum(x*x for x in q)),q)
I=(1.,0.,0.,0.)
basis=[(0.,1.,0.,0.),(0.,0.,1.,0.),(0.,0.,0.,1.)]
g=list(map(unit,[(1,1,0,1),(1,-1,1,0),(2,1,1,-1),(1,1,1,3)]))
h=(2.,-3.,.25,1.5)
def paths(root,u):
    p={root:I}
    for i in range(root,root+3):
        p[(i+1)%4]=qmul(p[i%4],u[i%4])
    return p
def err(epsilon,omit=False):
    u=[qmul(qmul(g[i],unit((1,epsilon*i,epsilon,epsilon*(1-i)))),inv(g[(i+1)%4])) for i in range(4)]
    G,P=paths(3,u),paths(1,u)
    C=I if omit else qmul(G[2],inv(P[2]))
    # Plaquette based at 0 transported via 3 -> 0 reduces to the cycle 3,0,1,2.
    grads=[]
    for v in basis:
        val,der=I,(0.,)*4
        for i in [3,0,1,2]:
            dv=scale(h[i],qmul(adj(inv(P[i]),v),u[i]))
            val,der=qmul(val,u[i]),add(qmul(der,u[i]),qmul(val,dv))
        grads.append(der)
    return max(abs(sum(adj(C,v)[a]*z[b] for v,z in zip(basis,grads))-
                   (sum(h) if a==b else 0)) for a in range(1,4) for b in range(1,4))
assert err(0)<1e-13 and err(0,True)>.05
assert err(1e-5)<err(1e-4)/8 and err(1e-4)<.01
T,d,eta,lam=Q(3,5),Q(2,100),Q(2,100),Q(1499,1000)
res=-3*T/2
div=T+2*d-2
chord=2*(1+eta)-lam-Q(3,2)*Q(748,1000)
assert div<res==-Q(9,10) and res<chord<-Q(1,2)
assert 2*(1+eta)-lam>0 # no tiling gain
print('frame residual %.4g, omitted rotation %.4g, perturbations %.4g %.4g' %
    (err(0),err(0,True),err(1e-4),err(1e-5)))
print('residual, divergence, loop powers',res,div,chord)
