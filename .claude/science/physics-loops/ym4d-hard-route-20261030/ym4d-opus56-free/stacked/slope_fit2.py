# asymptotic slope of c_1(N/2)/T_low(N/2) in N/S:  A + B N/S + (C + D N/S) exp(-(w2-w1) N/2) + (E) exp(-(w2-w1) N)  with exact lattice energies w1, w2 of the two lowest shells
import re, numpy as np
from slope_c1 import T
import itertools
def shells(S):
    n=np.arange(S); w=set()
    for a in range(3):
        for m in itertools.product(range(S),repeat=3):
            k=[2*np.pi/S*(m[j]+(0 if j==a else .5)) for j in range(3)]
            w.add(round(2*np.arcsinh(np.sqrt(sum((2*np.sin(x/2))**2 for x in k))/2),10))
    return sorted(w)
d={}
for f in ('slope_c1.txt','slope_c1b.txt'):
    try: L=open(f)
    except OSError: continue
    for l in L:
        m=re.match(r'(\d+)x(\d+)x\d+x\d+ .*c1 = (\S+)',l)
        if m: d[(int(m[2]),int(m[1]))]=float(m[3])
def Tlow(N,S):   # limit form of T: value at large N0, scaled with exp(-w1 (N-N0)) and the volume factor
    w1=shells(S)[0]; N0=60*S+1
    return T(N0,S)/N0**2*N**2*np.exp(-w1*(N-N0))
print('continuum prediction',536/9/(64*np.pi**2))
for S in sorted({k[0] for k in d}):
    w=shells(S); Ns=np.array(sorted(n for s,n in d if s==S)); y=np.array([d[(S,n)]/Tlow(n,S) for n in Ns]); x=Ns/S; q=np.exp(-(w[1]-w[0])*Ns/2) if len(w)>1 else 0*Ns
    print('S=%d w1=%.5f w2=%.5f'%(S,w[0],w[1] if len(w)>1 else 0),' y:',' '.join('%d:%.5f'%(n,v) for n,v in zip(Ns,y)))
    for cols,name in (([x**0,x],'A+B'),([x**0,x,q],'+C'),([x**0,x,q,x*q],'+C+D'),([x**0,x,q,x*q,q*q],'+C+D+E')):
        M=np.array(cols).T
        if S==1 and len(cols)>2: continue
        if M.shape[0]<M.shape[1]: continue
        use=slice(-max(M.shape[1],min(len(Ns),M.shape[1]+1)),None)
        c,res,rk,_=np.linalg.lstsq(M[use],y[use],rcond=None); print('   fit %-8s B=%.5f   max residual %.1e'%(name,c[1],abs(M[use]@c-y[use]).max()))
