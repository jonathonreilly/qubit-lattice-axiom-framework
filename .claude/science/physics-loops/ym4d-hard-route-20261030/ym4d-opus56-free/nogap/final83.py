# final numbers for section 8.3: merges pdata.txt and pdata_extra.txt (inverse-variance means); r=6 is integrated from beta0=2.30
# with p(6;2.30) = .1 +- .1 (x = 2.19; from the r = 4 curve and the dilute gas), the others from their first point with p = 0
import sys,os; sys.path.insert(0,'scratch')
import numpy as np
from collections import defaultdict
from scipy.interpolate import PchipInterpolator
from scaling import bet
D=defaultdict(lambda: defaultdict(list))
for fn in ('scratch/pdata_pass1.txt','scratch/pdata_extra.txt'):
    if not os.path.exists(fn): continue
    for l in open(fn):
        w=l.split()
        if len(w)==7: D[(int(w[0]),int(w[1]))][float(w[2])].append(tuple(map(float,w[3:7])))
def merge(L):
    a=np.array(L); out=[]
    for u,e in ((0,1),(2,3)):
        w=1/a[:,e]**2; out+= [(a[:,u]*w).sum()/w.sum(), w.sum()**-.5]
    return out
def data(G,r,b0=None):
    T=D[(G,r)]; b=np.array(sorted(x for x in T if b0 is None or x>=b0-1e-9)); a=np.array([merge(T[x]) for x in b]); V=8*r**4
    return b,12*V*(a[:,0]-a[:,2]),12*V*np.hypot(a[:,1],a[:,3])
def boot(G,r,b0=None,p0=0.,dp0=0.,nb=400,seed=5):
    b,f,e=data(G,r,b0); g=np.linspace(b[0],b[-1],4001); rng=np.random.default_rng(seed); R=[]
    for k in range(nb+1):
        F=PchipInterpolator(b,f+(e*rng.standard_normal(len(b)) if k else 0)); P=F.antiderivative()
        R.append((p0+(dp0*rng.standard_normal() if k else 0)+P(g)-P(g[0]),F(g)))
    return b,f,e,g,np.array([x[0] for x in R]),np.array([x[1] for x in R])
if __name__=='__main__':
    lev=(1.,2.,3.,4.,5.5); xs=(1.0,1.1,1.2,1.3,1.43,1.6,1.8,2.0); keep={}
    for G,r,b0,p0,dp0 in ((1,2,None,0,0),(1,4,None,0,0),(2,2,None,0,0),(2,3,None,0,0),(2,4,None,0,0),(2,6,2.30,.1,.1)):
        b,f,e,g,P,F=boot(G,r,b0,p0,dp0); row=[]; keep[(G,r)]=(g,P,F)
        for l in lev:
            v=[]
            for k in range(len(P)):
                i=np.argmax(P[k]>=l); v.append((g[i],F[k][i]) if P[k][i]>=l else (np.nan,np.nan))
            v=np.array(v); row.append('%.4f(%.4f) %6.1f(%.1f)'%(v[0][0],np.nanstd(v[1:,0]),v[0][1],np.nanstd(v[1:,1])))
        print({1:'U(1) ',2:'SU(2)'}[G],'r=%d'%r,' beta, slope at p =',lev,'|',' | '.join(row),'| max slope %.1f(%.1f)'%(F[0].max(),F[1:].max(1).std()))
        if G==2:
            print('      p at x=r a sqrt(sigma):',' '.join('%.2f: %.2f(%.2f)'%(x,np.interp(bet(x/r),g,P[0]),np.std([np.interp(bet(x/r),g,q) for q in P[1:]])) for x in xs if x/r<=.773 and g[0]<=bet(x/r)<=g[-1]))
    def lv(k,l):
        g,P,F=keep[k]; o=[]
        for q in P:
            i=np.argmax(q>=l); o.append(g[i] if q[i]>=l else np.nan)
        return o[0],np.nanstd(o[1:])
    for G,a,c in ((1,2,4),(2,2,4),(2,3,6)):
        print({1:'U(1) ',2:'SU(2)'}[G],'shift %d -> %d:'%(a,c),' '.join('p=%.1f %.3f(%.3f)'%(l,lv((G,c),l)[0]-lv((G,a),l)[0],np.hypot(lv((G,c),l)[1],lv((G,a),l)[1])) for l in lev))
    print('extra points so far:',sum(len(v) for v in D[(2,6)].values())-11)
