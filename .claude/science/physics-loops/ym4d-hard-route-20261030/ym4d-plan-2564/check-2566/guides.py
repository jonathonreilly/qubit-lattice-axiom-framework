"""Independent numerical checks, never inputs to a proof.

Compare I.3 and G-C at printed precision using radial/angle separation.
At the G-E high point check the Wilson action independently and test
whether the printed 19.12 ceiling extends between sizes or on a finer z grid.
Check arithmetic of source Table 3 and of N1. No extrapolations.
"""
import os, math, resource, sys
work_only='--work-only' in sys.argv
priority=os.getpriority(os.PRIO_PROCESS,0)
assert priority > 0 and all(os.environ[key]=="1" for key in
   ['OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','VECLIB_MAXIMUM_THREADS'])
print("inherited nice",priority,flush=True)
import numpy as np

def params(a):
    if a < 0: # G-C, minus the valley weight
        mass=(-a)**(1-np.abs(np.linspace(-1.,1.,9)))
        edge=np.r_[1.,np.sqrt(mass[:-1]*mass[1:]),1.]
        return mass,edge,1.,1.
    R=1+int(np.ceil(np.log(.5/a)/np.log(1.35)))
    s=np.geomspace(a,.5,R)
    mid=np.r_[a,np.sqrt(s[1:]*s[:-1]),.5]
    mass=np.diff((2*mid)**(10/3))/4
    C=(10/3)*2**(10/3)
    rr=np.r_[1/(C*a**(4/3)),-np.diff(s**(-4/3))*3/(4*C)]
    edge=(3/8)/4/rr
    return mass,edge,16.,.25

def bottom(B,C,cost,m,circ):
    n=2*m+5
    T=4*n
    d=B.shape[0]
    L=T if circ else 4*(m+1)-1
    A=2*np.eye(L)-np.eye(L,k=1)-np.eye(L,k=-1)
    if circ: A[0,-1]=A[-1,0]=-1.
    Q=np.kron(A*cost,np.eye(d))+np.kron(np.eye(L),B)+np.tile(C/T,(L,L))
    G=np.zeros_like(Q)
    single=np.linalg.inv(Q[:7*d,:7*d])
    for j in range(n if circ else m):
        I=np.arange(4*j*d,(4*j+7)*d)%(L*d)
        G[np.ix_(I,I)]+=single
    def small(H,S):
        X=np.linalg.cholesky((S+S.T.conj())/2)
        return np.linalg.eigvalsh(X.T.conj()@H@X)[0]
    if not circ: return small(Q,G)
    # Fourier transform in cells, not individual rows
    def trans(H):
        return np.fft.fft(H[:4*d,:].reshape(4*d,n,4*d),axis=1).transpose(1,0,2)
    return min(small(q,g) for q,g in zip(trans(Q),trans(G)))

def check(a):
    mass,edge,cost,W=params(a)
    # scalar coboundary transposed at non-poles; divergence at
    # each pole adds an outer product, coupling ALL rows
    M=np.eye(len(mass),len(edge))-np.eye(len(mass),len(edge),1)
    B=M*np.sqrt(edge[None,:]/mass[:,None])
    C=np.zeros((len(edge),len(edge)))
    C[0,0]=edge[0]/W
    if a<0: C[-1,-1]=edge[-1]/W
    qr=B.T@B
    qz=B@B.T
    print(f'guide {a:g}',end=' ')
    for m in ([] if work_only else ([3,4,5] if a<0 else [3])):
        for circ in ([True,False] if m==3 else [False]):
            lo=bottom(qr,C,cost,m,circ)
            angular=bottom(qz,0*C[:len(mass),:len(mass)],cost,m,circ)
            lo=min(lo,angular)
            if circ: print(f'circle {lo:.7g}',end=' ')
            else: print(f'g{m}/threshold {lo/(1-math.cos(math.pi/(m+1))):.7g}',end=' ')
    if a>0:
        s=np.geomspace(a,.5,len(edge))
        for low in ([0,.05] if a<.05 else [0]):
            mask=(np.r_[0,s[:-1]]>=low*(1-1e-9))&(s<=.25*(1+1e-9))
            y=mask/np.sqrt(edge)
            J=4/(3/8)/(y@y)  # y.y = sum(rr)/(S_s h_z)
            y=y/(y@y)
            At=cost*(2*np.eye(7)-np.eye(7,k=1)-np.eye(7,k=-1))
            U=np.kron(At,np.eye(len(y)))+np.kron(np.eye(7),qr)+np.tile(C/44,(7,7))
            z=np.tile(y,7)
            ratio=z@np.linalg.solve(U,z)/(.65625*(3/8)*J)
            print(f'cut {low:g} ratio {ratio:.7g}',end=' ')
    print(flush=True)

# Quaternion convention: positive cross product, opposite vector sign
# to G-E. Trace defect via the distance between two open transports.
def bpst(z,s,N=20):
    x=np.indices((N,)*4,dtype=float).reshape(4,-1).T-(N//2-1)-np.array([z,.5,.5,.5])
    def link(t,mu):
        if mu==0: v=-t[:,1:]
        else:
            axis=np.eye(3)[mu-1]
            v=axis*t[:,:1]+np.cross(axis,t[:,1:])
        r=np.linalg.norm(v,axis=1)
        h=np.hypot(s,r)
        ang=(r/h)*np.arctan2(h,h*h+t[:,mu]*(t[:,mu]+1))
        return np.cos(ang)[:,None],(np.sin(ang)/r)[:,None]*v
    def path(t,i,j):
        a,u=link(t,i)
        b,v=link(t+np.eye(4)[i],j)
        return a*b-np.sum(u*v,axis=1)[:,None],a*v+b*u+np.cross(u,v)
    out=0.
    for i,j in [(0,1),(1,2)]:
        last=x.max(axis=0)
        t=x[(x[:,i]<last[i])&(x[:,j]<last[j])]
        c,u=path(t,i,j)
        d,v=path(t,j,i)
        out+=1.5*(np.sum((c-d)**2)+np.sum((u-v)**2))
    return out

if work_only:
    for a in [.1,.03,.01,.003,.001]: check(a)
    print('maximum resident bytes',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
    sys.exit(0)
for a in [-1.,-1e-1,-1e-2,-1e-3,-1e-4,-1e-5,.1,.03,.01,.003,.001]: check(a)
for z,s in [(0.,.05),(.5,2),(.5,3),(.5,3.5),(.5,3.1),(.5,3.2),(.45,3.15),(.5,3.15),(.5,3.25)]:
    print(f'G-E z {z:g} size {s:g} action {bpst(z,s):.8f}',flush=True)
for m in range(4,9):
    t=.5/math.sin(math.pi/(2*m+2))**2
    print('N1',m,(t*t-t)/(3*t-1))
data=np.array([[.2,20,1,.09,.012],[.16,56,3,.1018,.0073],[.1326,185,20,.1085,.0097],
               [.1143,561,59,.108,.0056],[.1,2350,389,.1155,.0029]])
a,t,et,d,ed=data.T
p=1/(t*d*a**2)
sig=np.hypot(et/t,ed/d)
M=np.c_[np.ones_like(a),np.log(a)]/sig[:,None]
y=np.log(p)/sig
coeff=np.linalg.lstsq(M,y,rcond=None)[0]
print('Table 3 ratios',p,'slope',coeff[1],'chi2',np.linalg.norm(M@coeff-y)**2)
print('maximum resident bytes',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
