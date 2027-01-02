# reads slope_c1.txt; ratio rho = c_1(N/2)/T(N/2); prediction for N/S -> infinity and S -> infinity: d rho/d(N/S) = (536/9)/(64 pi^2)
import re, numpy as np
from slope_c1 import T
d={}
for l in open('slope_c1.txt'):
    m=re.match(r'(\d+)x(\d+)x\d+x\d+ .*c1 = (\S+)',l)
    if m: d[(int(m[2]),int(m[1]))]=float(m[3])
print('predicted slope',536/9/(64*np.pi**2))
for S in sorted({k[0] for k in d}):
    Ns=sorted(n for s,n in d if s==S); r=[d[(S,n)]/T(n,S) for n in Ns]
    print('S=%d'%S,' N, c1, rho:',' '.join('%d %.4e %.5f;'%(n,d[(S,n)],x) for n,x in zip(Ns,r)))
    print('     slopes d rho/d(N/S):',' '.join('%.5f'%((r[i+1]-r[i])*S/(Ns[i+1]-Ns[i])) for i in range(len(Ns)-1)))
