"""Row 2595 guide B (floating point, never a proof step): NOTE Proposition III.1.
Integrates (4.4) in the variable y = exp(-z) = N exp(-x_2), which does not overflow.
Compares the crossing width with NOTE (4.3) and with the sharper bound of the check."""
import os
os.environ["OPENBLAS_NUM_THREADS"]=os.environ["VECLIB_MAXIMUM_THREADS"]="1"
import numpy as np
from scipy.integrate import solve_ivp
L=np.log(5041)
def ambush(u,gam,M,d0=1e-3,K=1.0):
    W0=2*u-L+d0; A=-np.log(min(35.5*(1-np.exp(-d0/2)),0.25)); z0=M+2*u+2*A
    zz=lambda y: -np.log(y) if y>1e-300 else z0
    def rhs(b,v):
        x1,y=v; z=zz(y); x2=z+M; q=(x2-x1)**2; th=q/(1+q)
        return [-K*x1*(1-th), K*x2*y+K*th*x1*np.exp(-x1)]
    S=lambda v: np.exp(-v[0])+v[1]
    e1=lambda b,v: -np.log(S(v))-u
    e0=lambda b,v: -np.log(S(v))-gam*u
    e1.terminal=True
    s=solve_ivp(rhs,(0,5/K),[W0,np.exp(-z0) if z0<690 else 0.0],events=[e0,e1],rtol=1e-9,atol=1e-30,max_step=0.2/M)
    b0,b1=s.t_events[0][0],s.t_events[1][0]
    DM=M-(u-L+d0); cM=DM**2/(1+DM**2); Wm=W0*np.exp(-(M+u+2*A)/(M*(1+DM**2)))
    note=1/(K*cM*Wm)+(u-L+d0)/(K*M)
    mine=(W0-u+np.log(M/(cM*Wm)+np.exp(u-W0)))/(K*M)
    # equality (4.2) along the path
    err=0
    for x1,y in s.y.T[::50]:
        x2=zz(y)+M; r=rhs(0,(x1,y)); lhs=-r[0]*np.exp(-x1)+r[1]; rh=K*(x1*np.exp(-x1)+x2*y); err=max(err,abs(lhs-rh)/rh)
    return b1-b0,b1,note,mine,np.log(gam)/K,err
for u,gam in ((18.,1.5),(100.,1.9)):
    for M in (200.,1000.,5000.):
        w,b1,note,mine,need,err=ambush(u,gam,M)
        print("u=%g gamma=%g M=%g: width %.3e  beta_1 %.3e  NOTE bound (4.3) %.3e  sharper bound %.3e  needed %.3e  err(4.2) %.0e"%(u,gam,M,w,b1,note,mine,need,err))
