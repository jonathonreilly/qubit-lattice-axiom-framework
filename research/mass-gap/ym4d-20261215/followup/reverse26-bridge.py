import numpy as np
from scipy.special import logsumexp
# Two independent true Gaussian circles glued through a conditional harmonic transport.
for s in (2,4,8,16):
  u=2*s
  for q in (.01,.5,2.,8.):
    E=np.arccosh(1+q/2)
    H=(q+2)*np.eye(u)-np.roll(np.eye(u),1,axis=1)-np.roll(np.eye(u),-1,axis=1)
    H=np.kron(np.eye(2),H)
    # Forward coordinate surgery matrix S: swap y; update every other site
    # in each arc except x by the normalized harmonic interpolation coefficient.
    S=np.eye(2*u)
    S[[s,u+s]]=S[[u+s,s]]
    for r in (0,1):
      for i in range(1,u):
        if i==s: continue
        t=min(i,u-i)
        a=np.sinh(t*E)/np.sinh(s*E)
        S[r*u+i,(1-r)*u+s]+=a
        S[r*u+i,r*u+s]-=a
    sign,logdet=np.linalg.slogdet(S)
    assert abs(logdet)<1e-8 and np.allclose(S@S,np.eye(2*u))
    C=np.linalg.inv(H)
    D=.5*(np.trace(S.T@H@S@C)-2*u)-logdet
    # For swap involution, D is exactly KL(P||S_*P).
    z=np.exp(-2*s*E)
    target=8*z/(1-z)**2
    assert abs(D-target)<1e-9, (s,q,D,target)
print('Exact harmonic Gaussian bridge transport: 16 independent matrix comparisons PASS')
# Rare two-state transfer, stationary rare rho=e^{-1/a²}, lambda=e^{-a²}
# and a fixed physical period approximately t/a with t=1.
for a in (.1,.05,.025,.0125):
  s=int(np.ceil(1/a/2)); rho_log=-1/a**2; rl=np.log1p(-np.exp(rho_log))
  ls=-a*a*s; one_minus=np.log(-np.expm1(ls)); norm=np.logaddexp(0,2*ls)
  j=np.array([[2*np.logaddexp(rho_log,rl+ls)-norm,
      rho_log+rl+2*one_minus-norm],
      [rho_log+rl+2*one_minus-norm,
      2*np.logaddexp(rl,rho_log+ls)-norm]])
  m=logsumexp(j,axis=1); uu=m[:,None]+m[None,:]
  fm=(np.exp(j)*(j-uu)).sum(); rm=(np.exp(uu)*(uu-j)).sum()
  assert fm<np.log(2)+1e-10 and rm>10
  print(f'a={a:.4g} rare forward={fm:.8g}, reverse={rm:.8g}')
# Check the common-root chord inequality directly on random quaternions,
# including near-cancellation and near identity. Quaternion multiplication
# norm is exactly multiplicative analytically.
from reverse26 import qmul,unit # reruns diagnostics on import
rng=np.random.default_rng(26)
for beta in (2,10,100,1e4):
  r=beta**-.5
  for _ in range(100):
    a=unit(rng.normal(size=4))
    b=[]
    for j in range(2):
      theta=rng.uniform(0,r); direction=unit(rng.normal(size=3))
      b.append(qmul(a,np.r_[np.cos(theta),np.sin(theta)*direction]))
    x,y=unit(np.r_[1.,0,0,0]+rng.normal(size=(2,4))*r)
    inv=lambda u:u*np.array([1,-1,-1,-1])
    cross=qmul(qmul(qmul(inv(x),b[0]),y),inv(b[1]))
    one=np.array([1.,0,0,0])
    assert np.linalg.norm(one-cross)<=np.linalg.norm(one-x)+np.linalg.norm(one-y)+2*r+1e-12
print('common-root chord inequality PASS')
