# gapped world, dilute gas of glueballs and winding flux tubes in the box x * (2x)^3 (units 1/sqrt(sigma)):
# p(x) = 2 S(x) - ..., S = sum over one-particle states exp(-x E); (I) asks kappa >= c0 * x|p'(x)| / (p log 1/p), c0 = -d log(a)/d beta
import numpy as np
M=[(3.781,1),(5.349,5),(5.7,1),(7.22,5)]           # 0++, 2++, 0-+ (rough), next 2++ ; units sqrt(sigma)
n=np.arange(-40,41)
def S(x):
    s=0.0; L=2*x; k1=(2*np.pi*n/L)**2
    k3=(k1[:,None,None]+k1[None,:,None]+k1[None,None,:])
    for m,g in M: s+=g*np.exp(-x*np.sqrt(m*m+k3)).sum()
    e2=L*L-2*np.pi/3                               # Nambu-Goto ground state of a tube winding once, sigma=1
    if e2>0:
        k2=(k1[:,None]+k1[None,:]); s+=3*np.exp(-x*np.sqrt(e2+k2)).sum()   # 3 directions; momentum transverse to the tube
    return s
def p(x):
    a=S(x)
    # box (2r)^4: same spectrum at time 2x
    L=2*x; k1=(2*np.pi*n/L)**2; k3=(k1[:,None,None]+k1[None,:,None]+k1[None,None,:]); b=0.0
    for m,g in M: b+=g*np.exp(-2*x*np.sqrt(m*m+k3)).sum()
    e2=L*L-2*np.pi/3
    if e2>0: b+=3*np.exp(-2*x*np.sqrt(e2+k1[:,None]+k1[None,:])).sum()
    return 2*a-b        # exponentiated free gas: log Z = sum of one-particle terms
print('   x      p       log(1/p)   R = x|p\'|/(p log 1/p)   kappa at c0=2.69   at c0=3.0   at c0=3.49')
for x in (1.43,1.6,1.8,2.0,2.2,2.4,2.6,2.8,3.0,3.5,4.0,5.0,6.0,7.0,8.0,10.0):
    h=1e-3*x; q=p(x); d=(p(x+h)-p(x-h))/(2*h); R=x*abs(d)/(q*np.log(1/q)) if q<1 else float('nan')
    print('%5.2f  %.3e  %7.2f   %6.3f   %21.2f %14.2f %12.2f'%(x,q,np.log(1/q),R,2.6917*R,3.0*R,3.49*R))
