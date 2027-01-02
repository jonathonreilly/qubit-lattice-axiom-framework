# test of two sharper forms: (C.2') d(2k)<=d(k) for T and T^tw ; (d') g(E^2 n) <= 3g(E n)-2g(n)+d_i(n)-d_i(E n) <= 3 g(E n)+d_i(n)
import subprocess,random
from math import log
random.seed(77); w1=w2=w3=0; bad=0
for r in range(24):
    hi=[.3,.6,.8,1.0,1.6,.5,.7,1.2][r%8]; b=[random.uniform(.05,hi) for _ in range(3)]
    out=subprocess.run(["./ising3"]+["%.6f"%x for x in b]+["5","1"],capture_output=True,text=True).stdout
    Z={};T={}
    for l in out.split("\n"):
        w=l.split()
        if len(w)==6: Z[tuple(map(int,w[1:4]))]=float(w[4]); T[tuple(map(int,w[1:4]))]=float(w[5])
    for (a,c,p) in Z:
        if (a,c,p+2) not in Z or T[a,c,p+2]-Z[a,c,p+2]<-20: continue  # Ztw below double precision
        z=[Z[a,c,p+i] for i in range(3)]; t=[T[a,c,p+i] for i in range(3)]; g=[z[i]-t[i] for i in range(3)]
        d0,d1=2*z[0]-z[1],2*z[1]-z[2]; e0,e1=2*t[0]-t[1],2*t[1]-t[2]
        for l,rr in ((d1,d0),(e1,e0),(g[2],3*g[1]-2*g[0]+d0-d1),(g[2],3*g[1]+d0)):
            if l>rr+1e-11: bad+=1; print("VIOL",b,(a,c,p),l,rr)
        if d0>1e-6: w1=max(w1,d1/d0); w2=max(w2,e1/e0)
        w3=max(w3,g[2]/(3*g[1]+d0+1e-12))
print("violations",bad," max d(2k)/d(k)=%.5f  max d^tw(2k)/d^tw(k)=%.5f  max g(E^2)/(3g(E)+d)=%.4f"%(w1,w2,w3))
def la(*x):
    from math import exp
    m=max(x); return m+log(sum(exp(y-m) for y in x))
from math import exp
def chain(q,kap,shape,A,B,J=8):   # g(E^2)<=A g(E)+B d ; shape(k,kap)=p
    lq=log(q);p=shape(kap,kap);d0=.025*4**(p-kap)*exp(2**kap*lq)
    if d0>.1: return -1
    G=log(2.8*.54*d0)
    for j in range(J):
        k=kap+j;p=shape(k,kap);p2=shape(k+1,kap);d=.025*4**(p-k)*exp(2**k*lq);lo=4*(G-log(2))+3*d
        if lo>log(.25): return -1
        g=log(2.8)+lo
        for pp in range(p,p2):
            if pp-1<k: return -1
            e=log(.081)+2**(pp-1)*lq; g=la(log(A)+g,log(B)+e); g=la(log(A)+g,log(B*2.03)+e)
        G=g
    return -(G-log(2))/4**(kap+J)
for q in (.5,.1,.01):
    print("q=%g sigma*n0n1:"%q,"text's shape: (4,2) %.4f, (3,1) %.4f ;"%tuple(max(chain(q,k,lambda kk,ka:ka+1+2*(kk-ka),A,B) for k in range(1,7)) for A,B in((4,2),(3,1))),
      "p=2k+c: (4,2) %.4f, (3,1) %.4f"%tuple(max(chain(q,k,lambda kk,ka,c=c:2*kk+c,A,B) for k in range(1,7) for c in range(0,4)) for A,B in((4,2),(3,1))), " printed bound %.4f"%max((2**k*log(1/q)-4.2)/4**(k+1) for k in range(1,9)))
