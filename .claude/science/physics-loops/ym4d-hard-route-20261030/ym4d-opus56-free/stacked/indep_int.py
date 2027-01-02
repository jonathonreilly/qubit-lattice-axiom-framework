import numpy as np
from indep import Q, brute
res=[]
for p in range(1,4):
  for q in range(1,9):
    for r in range(1,6):
      for s in range(1,9):
        if not (3*p*q < r*s < 12.0*p*q): continue
        al,a=(p,q),(r,-s)
        v=Q([8],al,a)
        if v[3]<0 and all(x<0 for x in v[3:]):
            M=np.outer(a,a)+12*np.outer(al,al); w=np.linalg.eigh(M)[1][:,-1]; w*=np.sign(w[1])
            amp=w[0]*(4*a[0]*np.dot(a,w)+24*al[0]*np.dot(al,w))
            res.append((p+q+r+s,al,a,[int(round(x)) for x in v[:7]],round(amp,3)))
res.sort()
for x in res[:8]: print(x)
print(len(res))
# asymptotics and larger t for the first choice
if res:
    _,al,a,_,_=res[0]
    v=Q([24],al,a); M=np.outer(a,a)+12*np.outer(al,al); lam=np.linalg.eigvalsh(M)
    print('lam',lam); print('Q_t/lam^t * (t+1)^1.5 :',[round(x/lam[-1]**t*(t+1)**1.5,3) for t,x in enumerate(v)])
    print('brute t=3:',brute(3,al,a), 'Q3',v[3])
