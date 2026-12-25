# writes section 8.3 and the Delta bullet of section 9 from the data; can be rerun when more points are in
import sys,datetime; sys.path.insert(0,'scratch')
import numpy as np
from final83 import boot,bet,D
from delta_bound import bound
lev=(1.,3.,5.5); xs=(1.0,1.2,1.43,1.6,1.8); K={}
for G,r,b0,p0,dp0 in ((1,2,None,0,0),(1,4,None,0,0),(2,2,None,0,0),(2,3,None,0,0),(2,4,None,0,0),(2,6,2.30,.1,.1)):
    b,f,e,g,P,F=boot(G,r,b0,p0,dp0); K[(G,r)]=(g,P,F)
def at(k,l):
    g,P,F=K[k]; o=[]
    for p,f in zip(P,F):
        i=np.argmax(p>=l); o.append((g[i],f[i]) if p[i]>=l else (np.nan,np.nan))
    o=np.array(o); return o[0,0],np.nanstd(o[1:,0]),o[0,1],np.nanstd(o[1:,1])
def px(r,x):
    g,P,F=K[(2,r)]; b=bet(x/r); return np.interp(b,g,P[0]),np.std([np.interp(b,g,q) for q in P[1:]]),b
def dg(v,e,n): return ('%.*f(%.*f)'%(n,v,n,e))
rows=[]
for (G,r),nm in (((1,2),'U(1), r = 2'),((1,4),'U(1), r = 4'),((2,2),'SU(2), r = 2'),((2,3),'SU(2), r = 3'),((2,4),'SU(2), r = 4'),((2,6),'SU(2), r = 6')):
    c=[]
    for l in lev:
        b,eb,s,es=at((G,r),l); c.append('%s; **%.0f(%.0f)**'%(dg(b,eb,3),s,max(es,1)))
    rows.append('| %s | %s |'%(nm,' | '.join(c)))
def shift(G,a,c,l):
    A=at((G,a),l); C=at((G,c),l); return C[0]-A[0],float(np.hypot(A[1],C[1]))
t2=[]
for r in (2,3,4,6):
    c=[]
    for x in xs:
        if x/r>.773: c.append('-'); continue
        v,e,b=px(r,x); c.append(dg(v,e,1 if e>.1 else 2))
    t2.append('| %d | %s |'%(r,' | '.join(c)))
s36=[shift(2,3,6,l) for l in (2.,3.,4.)]; w=[1/e**2 for v,e in s36]
s24=shift(2,2,4,3.); u24=shift(1,2,4,3.)
mx=[K[(2,r)][2][0].max() for r in (2,3,4,6)]; mxe=[K[(2,r)][2][1:].max(1).std() for r in (2,3,4,6)]
gU,PU,FU=K[(1,2)]; gV,PV,FV=K[(1,4)]
pl=lambda g,P: (np.interp(1.3,g,P[0]),np.std([np.interp(1.3,g,q) for q in P[1:]]))
v6,e6,b6=px(6,1.43); v62,e62,_=px(6,1.2); v41,e41,_=px(4,1.43)
nex=sum(len(v) for v in D[(2,6)].values())-11
txt='''(Monte Carlo of scratch/mc.c: heat bath with over-relaxation; p is the integral of dp/dbeta = 96 r^4 (u_A - u_B) from strong coupling; statistical errors in brackets; analysis scratch/final83.py. The largest box is 12^4. For r = 6 the integral starts at beta = 2.30 with p = .1(1).)

*Control.* For U(1) p jumps near beta = 1 and then stays on a plateau: %s for r = 2 and %s for r = 4 at beta = 1.3. A free photon with the bare coupling has 10.8 and 8.5 on the same lattices and 7.3 for large r (exact Gaussian sums, scratch/lat_photon.py); the renormalised coupling lowers this by about .5. So the method sees a photon when there is one.

*Coupling and slope dp/dbeta (bold) where p has a given value:*

| | p = 1 | p = 3 | p = 5.5 |
|---|---|---|---|
%s

Shift of beta per doubling at p = 3: U(1) %s for r = 2 -> 4, on its way to 0. SU(2) %s for 2 -> 4 and %s for 3 -> 6. (A length fixed by the string tension would give .21 at these couplings and .2575 in the limit; the rest is a lattice artefact of the small boxes.)
The slope of U(1) grows about tenfold per doubling, as at a phase transition. The largest slope of SU(2) is %s for r = 2, 3, 4, 6: it has stopped growing. This is the behaviour that Theorems 4 and 5 ask for, seen at p = 1 to 5.5 and not at the small p of the hypotheses.

*p for SU(2) at a fixed physical size x = r a sqrt(sigma):*

| r | x = 1.0 | 1.2 | 1.43 | 1.6 | 1.8 |
|---|---|---|---|---|---|
%s

At fixed x p falls when the lattice gets finer. At x = 1.2 on r = 6 it is %s, below the floor 5.53 of a photon. So at these couplings (up to beta = 2.6) there is no photon, neither one that carries the centre nor a hidden one: p counts every state. As far as I know these are the only numbers for SU(2) that test the hidden photon apart from the pressure.

*Cold and hot starts on 12^4 (scratch/hotcold.txt), as a test for a second vacuum:* the mean plaquettes agree for SU(2): .602263(45) and .602282(54) at beta = 2.30, .641618(36) and .641639(40) at 2.45, .670074(27) and .670113(24) at 2.60. For U(1) at beta = 1.0115 they do not: .65689(29) and .65414(69). So U(1) shows its two phases at the transition, and SU(2) shows no second vacuum on this box. (A vacuum that is separated by a high barrier could still be missed.)
'''%(dg(*pl(gU,PU),1) if pl(gU,PU)[1]>.1 else dg(*pl(gU,PU),2),dg(*pl(gV,PV),1),'\n'.join(rows),dg(*u24,3),dg(*s24,3),dg(*s36[1],3),', '.join('%.0f(%.0f)'%(a,max(b,1)) for a,b in zip(mx,mxe)),'\n'.join(t2),dg(v62,e62,1))
dl='''On r = 6 at x = 1.43 I find p = %s (8.3), at a^2 sigma = .057. With p plus two standard errors this gives Delta >= %.2f sigma^2.'''%(dg(v6,e6,1),np.floor(100*bound(v6+2*e6,1.43))/100)
need=np.floor(100*bound(v6+2*e6,1.43))/100/.0568
print(txt); print(dl); print('coefficient needed %.2f'%need,'shift 3->6',s36,'mean',sum(v*x for (v,e),x in zip(s36,w))/sum(w),'extra',nex)
if len(sys.argv)>1 and sys.argv[1]=='write':
    s=open('attack.md').read()
    i=s.index('### 8.3 Own box numbers, with U(1) as positive control'); j=s.index('### 8.4 Other evidence at simulated couplings')
    s=s[:i]+'### 8.3 Own box numbers, with U(1) as positive control\n\n'+txt+'\n'+s[j:]
    i=s.index(' - If Delta <= 0, then p >= 5.0 in every such box.'); i=s.index('\n',i)+1; j=s.index('\n',i)
    s=s[:i]+' - '+dl+s[j:]
    i=s.index('So a cutoff effect of at least '); j=s.index(' (a^2 sigma) sigma^2 is needed',i)
    s=s[:i]+'So a cutoff effect of at least %.1f'%need+s[j:]
    open('attack.md','w').write(s); print('written')
