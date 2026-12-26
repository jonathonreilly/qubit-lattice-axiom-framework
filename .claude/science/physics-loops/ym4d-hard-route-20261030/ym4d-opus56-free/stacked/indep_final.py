import numpy as np
from indep import Q, brute
al,a=(1,8),(5,-11)
v=Q([40],al,a)
M=np.outer(a,a)+12*np.outer(al,al); lam=np.linalg.eigvalsh(M)[-1]
print('Q_0..Q_6:',[int(round(x)) for x in v[:7]])
print('brute   :',[int(round(brute(t,al,a))) for t in range(4)])
print('signs t=3..40 all negative:',all(x<0 for x in v[3:]))
print('t^1.5 Q_t/lam^t at 10,20,30,40:',[round(v[t]/lam**t*t**1.5,3) for t in (10,20,30,40)],' lam',lam)
