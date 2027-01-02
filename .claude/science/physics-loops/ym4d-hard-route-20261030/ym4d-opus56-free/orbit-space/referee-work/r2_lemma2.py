import sys, math, random
sys.path.insert(0,'~/ym4d-runs/field-2652/referee-work')
from lat import *
random.seed(5)
q=[ex([math.pi*(i==j) for j in range(3)]) for i in range(3)]
print("A. torus, smallest and largest eigenvalue of Q_U on the horizontal space (power iteration), 1/(4D)")
def rng(U,links,nV,it=80):
    g=Geo(U,links,nV).finish(); n=3*len(links)
    top=power(g.Qop,g.PH,n,it); low=-power(lambda x:[-t for t in g.Qop(x)],g.PH,n,it,shift=top+0.1)
    return low,top,g
for D,L in ((2,1),(3,1),(2,2),(3,2)):
    S,links,pl=torus(L,D)
    for name in ("Haar","T") if D==3 and L==1 else ("Haar","small0.5"):
        U=[rnd() for _ in links] if name=="Haar" else ([q[i] for (_,_,i) in links] if name=="T" else [ex([0.5*random.gauss(0,1) for _ in range(3)]) for _ in links])
        lo_,hi,g=rng(U,links,len(S))
        print("  D=%d L=%d %-9s  min Q/|x|^2 = %.6f   max = %.4f    1/(4D)=%.4f   %s"%(D,L,name,lo_,hi,1/(4*D),"ok" if lo_>=1/(4*D)-1e-9 else "<-- BELOW 1/(4D)"))
S,links,pl=torus(1,3); g=Geo([q[0],q[1],q[2]],links,1).finish(); x=[1,0,0, 0,1,0, 0,0,1.]
print("  L=1, D=3, field T, x=(T1,T2,T3): horizontal? |P_V x|=%.1e  Q=%.3e  |x|^2=%.1f  regular: N="%(math.sqrt(dot(g.PV(x),g.PV(x))),g.Q(x),dot(x,x)),[round(g.N[i][i],3) for i in range(3)])
print("B. torus D=3 L=2, field exp(eps*gauss): largest eigenvalue of Q_U on horizontal vectors (Lemma 2(b) constant is 0.6776)")
S,links,pl=torus(2,3); base=[[random.gauss(0,1) for _ in range(3)] for _ in links]
for eps in (1.0,0.3,0.1,0.03,0.01):
    U=[ex([eps*t for t in b]) for b in base]; g=Geo(U,links,len(S)).finish(); hi=power(g.Qop,g.PH,3*len(links),60)
    print("  eps=%.2f  max Q/|x|^2 = %.4g   eps^2*max = %.4f"%(eps,hi,eps*eps*hi))
