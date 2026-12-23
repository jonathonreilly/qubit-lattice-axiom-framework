# Same flow with general graphs (open boundaries), as matrices.
import numpy as np, sys
def lapl(n,edges):
    Q=np.zeros((n,n))
    for a,b in edges:
        Q[a,a]+=1;Q[b,b]+=1;Q[a,b]-=1;Q[b,a]-=1
    return Q
def R(Q):
    n=len(Q); J=np.ones((n,n))/n
    P=np.linalg.inv(Q+J*np.trace(Q)/n)-J*n/np.trace(Q)   # pseudo-inverse on the complement of constants
    Rm=np.eye(n)-Q*P+0.5*Q@(P*P)@Q
    Pi=np.eye(n)-J
    return Pi@Rm@Pi
def flow(Q,h=2e-3,tmax=15,edge=(0,1),every=0.5):
    n=len(Q); t=0; out=[]
    w0=None
    while t<tmax:
        f=lambda X:-(2/np.pi)*R(X)
        a=f(Q);b=f(Q+0.5*h*a);c=f(Q+0.5*h*b);d=f(Q+h*c)
        Qn=Q+h*(a+2*b+2*c+d)/6; Qn=(Qn+Qn.T)/2
        ev=np.linalg.eigvalsh(Qn)
        if ev[1]<=1e-3 or not np.isfinite(ev).all(): break
        Q=Qn;t+=h
        if int(round(t/h))%int(round(every/h))==0: out.append((t,ev[1],ev[-1],-Q[edge]))
    return t,out,Q
def chain(n): return n,[(i,i+1) for i in range(n-1)]
def grid(L):
    e=[]
    for x in range(L):
        for y in range(L):
            if x+1<L:e.append((x*L+y,(x+1)*L+y))
            if y+1<L:e.append((x*L+y,x*L+y+1))
    return L*L,e
if __name__=="__main__":
    for n in (2,3,6):
        N,e=chain(n); t,o,Q=flow(lapl(N,e)); print("open chain",n,"blow-up",round(t,3),"(pi=3.1416)")
    N,e=chain(2); print("two sites joined by 4 links (star of one plaquette is not a chain)")
    for L in (2,3,4,5,6):
        N,e=grid(L); Q0=lapl(N,e); c=(L//2)*L+L//2
        r=R(Q0)
        ev,U=np.linalg.eigh(Q0); top=U[:,-1]
        print("open grid",L,"initial slope along the stiffest mode, R/Q0:",round((top@r@top)/ev[-1],4))
        t,o,Q=flow(Q0,edge=(c,c-1)); print("   blow-up",round(t,3)); 
        for row in o[::3]: print("   t=%.2f min ev %.4f max ev %.4f centre link %.4f"%row)
