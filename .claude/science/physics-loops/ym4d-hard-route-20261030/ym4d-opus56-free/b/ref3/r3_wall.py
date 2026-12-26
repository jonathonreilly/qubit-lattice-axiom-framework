# Referee 3: tension of the holonomy wall from the one-loop potential, stiffness K = sigma_w n1^2/pi^2 of the phase
# phi = pi X/n1, and the effective mass (K T W)^(-1/2) that a free massless wall gives on a T x W base.
import numpy as np, math
def V(theta,n2,L=48):
    # 3d integral by midpoint sums (shifted grid avoids the zero mode)
    p=2*np.pi*(np.arange(L)+.5)/L; s=4*np.sin(p/2)**2
    S=(s[:,None,None]+s[None,:,None]+s[None,None,:]).ravel()
    return 2*sum(np.log(S+4*math.sin((math.pi*k+theta)/n2)**2).mean() for k in range(n2))
def sigma(beta,n2,m=61):
    x,w=np.polynomial.legendre.leggauss(m); th=(x+1)*math.pi/2; w=w*math.pi/2
    v0=V(0.0,n2); vals=np.array([V(t,n2)-v0 for t in th])
    return (w*np.sqrt(np.maximum(0,2*beta/n2*vals))).sum()
for n2,beta in ((1,4.0),(1,8.0),(2,4.0)):
    sg=sigma(beta,n2); print('n2=%d beta=%g sigma_w=%.3f (roughening value pi/2=1.571)'%(n2,beta,sg))
    for n1 in (5,6,7,8,10,12):
        K=sg*n1*n1/math.pi**2
        print('   n1=%2d K=%6.2f  (K T W)^-1/2: 24x12 %.4f  48x6 %.4f  48x24 %.4f  48x48 %.4f'%(n1,K,*[1/math.sqrt(K*a) for a in (288,288,1152,2304)]))
