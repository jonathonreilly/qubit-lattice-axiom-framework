import numpy as np
from indep import Q, brute
res=[]
for p in range(1,4):
  for q in range(1,9):
    for r in range(1,6):
      for s in range(1,13):
        if not (5*p*q < r*s < 12.0*p*q): continue
        al,a=(p,q),(r,-s)
        M=np.outer(a,a)+12*np.outer(al,al); ev,W=np.linalg.eigh(M); w=W[:,-1]*np.sign(W[1,-1])
        amp=w[0]*(4*a[0]*np.dot(a,w)+24*al[0]*np.dot(al,w))
        if amp>=0: continue
        v=Q([16],al,a); t0=max([t for t,x in enumerate(v) if x>=0])+1
        res.append((t0,p+q+r+s,al,a,round(amp,3),[round(x/ev[-1]**t*(t+1)**1.5,2) for t,x in enumerate(v)]))
res.sort(key=lambda x:(x[0],x[1]))
for x in res[:6]: print(x[:5]); print('   ',[float(y) for y in x[5]])
print(len(res),'choices with negative asymptotic amplitude; first wrong distances',sorted(set(x[0] for x in res)))
