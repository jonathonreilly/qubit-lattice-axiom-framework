# G-E: Wilson action of an explicit two-parameter lattice family (time position z, size s). Guide only.
import numpy as np
N=20
eps=np.zeros((3,3,3))
for i,j,k in((0,1,2),(1,2,0),(2,0,1)): eps[i,j,k]=1; eps[i,k,j]=-1
eta=np.zeros((3,4,4))            # index 0 = time, 1..3 = space
for a in range(3):
    eta[a,a+1,0]=1; eta[a,0,a+1]=-1
    for i in range(3):
        for j in range(3): eta[a,i+1,j+1]=eps[a,i,j]
g=np.arange(N)-(N//2-1)
def mul(p,q):
    a0,a=p; b0,b=q
    return a0*b0-(a*b).sum(-1), a0[...,None]*b+b0[...,None]*a-np.cross(a,b)
inv=lambda p:(p[0],-p[1])
def action(z,s):
    c=np.array([z,.5,.5,.5]); X=np.stack(np.meshgrid(g,g,g,g,indexing='ij'),-1)-c
    r2=(X**2).sum(-1); U=[]
    for m in range(4):
        v=np.einsum('an,...n->...a',eta[:,m,:],X); D=np.sqrt(r2-X[...,m]**2+s*s)
        th=(np.arctan((X[...,m]+1)/D)-np.arctan(X[...,m]/D))/D      # exact link integral, constant colour direction
        w=-v*th[...,None]; n=np.sqrt((w**2).sum(-1)); 
        U.append((np.cos(n),w*(np.sinc(n/np.pi))[...,None]))
    tot=0.; sl=lambda p,m:tuple(np.take(q,np.arange(1,N),axis=m) for q in p); lo=lambda p,m:tuple(np.take(q,np.arange(0,N-1),axis=m) for q in p)
    for m in range(4):
        for n in range(m+1,4):
            Um,Un=U[m],U[n]
            A=lo(lo(Um,m),n); B=lo(sl(Un,m),n); C=sl(lo(Um,m),n); E=lo(lo(Un,m),n)
            tot+=(1-mul(mul(A,B),mul(inv(C),inv(E)))[0]).sum()
    return tot
S0=2*np.pi**2; sizes=(0.05,0.1,0.2,0.3,0.4,0.5,0.6,0.7,0.8,1.0,1.25,1.5,2.0,2.5,3.0,3.5)
print('2 pi^2 = %.4f, s* = %.3f'%(S0,(6+8/3)*3*np.pi**2/11)); mx=0
print('size/a   '+' '.join('z=%.1f'%z for z in (0,.1,.2,.3,.4,.5))+'   2pi^2(1-1/(5s^2))')
for s in sizes:
    r=[action(z,s) for z in (0,.1,.2,.3,.4,.5)]; mx=max(mx,max(r))
    print('%5.2f  '%s+' '.join('%7.4f'%x for x in r)+'   %8.4f'%(S0*(1-1/(5*s*s))),flush=True)
print('maximum over the family %.4f'%mx)
