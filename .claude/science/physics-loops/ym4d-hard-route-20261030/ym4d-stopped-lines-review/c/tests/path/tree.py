# tree-level value of Phi along the path
import numpy as np, sys
def modes(D):
    k=2*np.pi*np.arange(D)/D
    s=4*np.sin(k/2)**2
    A=(s[:,None]+s[None,:]).ravel()
    vals,cnt=np.unique(np.round(A,12),return_counts=True)
    return vals,cnt
def S(D,u):
    v,c=modes(D)
    A=v[:,None]; B=v[None,:]; w=c[:,None]*c[None,:]
    x=np.exp(u/2)*A+np.exp(-u/2)*B
    m=x>1e-12
    val=np.sum(w[m]*np.log(x[m]))
    # derivative in u
    y=0.5*(np.exp(u/2)*A-np.exp(-u/2)*B)
    der=np.sum(w[m]*y[m]/x[m])
    return val,der
us=[0.0,0.1,0.25,0.5,1,2,3,4,6,8,10,14,20]
for D in [1,2,3,4,5,6,8,10,12,16]:
    base=None; out=[]; sl=[]
    for u in us:
        if D==1:
            a=(0.0,0.0)
        else: a=S(D,u)
        b=S(2*D,u)
        P=-3*(16*a[0]-b[0]); dP=-3*(16*a[1]-b[1])
        if base is None: base=P
        out.append(P-base); sl.append(dP)
    print("D",D,"Phi(u)-Phi(0):"," ".join("%.4g"%x for x in out))
    print("     slope        :"," ".join("%.4g"%x for x in sl))
print("u:",us)
