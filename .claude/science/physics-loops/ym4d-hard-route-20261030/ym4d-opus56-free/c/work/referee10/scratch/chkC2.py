# d=3 Z_2: couplings that pass the test at n=(1,1,1); exact check of Theorem 1, Lemma C.2 (k=1), Prop C.3 (kappa=1,j=0,1), C.5 numbers
import subprocess,random,sys
from math import exp,log,expm1
random.seed(5); pm=5
def run(b,pm,am):
    out=subprocess.run(["./ising3"]+["%.12g"%x for x in b]+[str(pm),str(am)],capture_output=True,text=True).stdout
    Z={};T={}
    for l in out.split("\n"):
        w=l.split()
        if len(w)==6: Z[tuple(map(int,w[1:4]))]=float(w[4]); T[tuple(map(int,w[1:4]))]=float(w[5])
    return Z,T
def up(e,i,m=1):
    e=list(e); e[i]+=m; return tuple(e)
def eps(Z): 
    f=lambda i,e: 2*Z[e]-Z[up(e,i)]
    return max(f(0,(0,1,1)),f(1,(1,0,1)),f(2,(1,1,0)))
for shape in [(1,1,1),(1,1,1),(1,.05,1),(1,1,.02),(.02,1,1),(1,.3,.1),(.05,.05,1)]:
  for target in (0.01,0.0024):
    lo,hi=0.0,3.0
    for _ in range(40):
        m=(lo+hi)/2
        Z,T=run([m*s for s in shape],1,1)
        if eps(Z)<=target: lo=m
        else: hi=m
    b=[lo*s for s in shape]; Z,T=run(b,pm,2); e0=eps(Z); q=50*e0
    d=lambda i,e: 2*Z[e]-Z[up(e,i)]
    g={e:Z[e]-T[e] for e in Z}; o={e:-.5*expm1(-g[e]) for e in Z}
    e2=max(d(0,(1,2,2)),d(1,(2,1,2)),d(2,(2,2,1)))
    bad=0; wr=0
    def c(name,l,r):
        global bad,wr
        wr=max(wr,l/r)
        if l>r+1e-13: bad+=1; print("   VIOL",name,l,r)
    c("eps2",e2,50*e0**2)
    for a in (1,2):
        for bb in (1,2):
            for p in range(0,pm): c("d2(%d,%d;%d)"%(a,bb,p),d(2,(a,bb,p)),.081*q**(2**p)+0)
    for p in range(1,pm+1):
        for x in (1,2):
            c("d0(1,%d;%d)"%(x,p),d(0,(1,x,p)),.025*4**(p-1)*q*q); c("d1(%d,1;%d)"%(x,p),d(1,(x,1,p)),.025*4**(p-1)*q*q)
    s="b=%.4f %.4f %.4f eps(1,1,1)=%.5f q=%.3f eps(2,2,2)=%.3g (bound %.3g) worst value/claim %.3g, violations %d"%(b[0],b[1],b[2],e0,q,e2,50*e0**2,wr,bad)
    Q=q*q
    if 65*Q<1: s+="; G0=%.3g<=.16Q=%.3g; G1=%.3g<=%.3g %s"%(g[(1,1,2)],.16*Q,g[(2,2,4)],.25*65*Q,"ok" if g[(1,1,2)]<=.16*Q and g[(2,2,4)]<=.25*65*Q else "VIOL")
    print(s); sys.stdout.flush()
