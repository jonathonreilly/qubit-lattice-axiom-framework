# (A) even L, D=3: T'_(x,i) = z_(x,i) * (q_i if x_i=0 else 1), z = staggered Z_2 field with all plaquettes -1.
# (B) D=2, L odd: T = (q_1,q_2) uniform.   Claim: same proof as Theorem 4.
import sys, math
sys.path.insert(0,'~/ym4d-runs/field-2652/referee-work')
from lat import *
q=[ex([math.pi*(i==j) for j in range(3)]) for i in range(3)]
def GG(L,anti):
    c=[[2-2*math.cos(2*math.pi*(n+0.5*a)/L) for n in range(L)] for a in anti]
    def rec(i,s): return 1/s if i==len(c) else sum(rec(i+1,s+x) for x in c[i])
    return rec(0,0.0)/L**len(anti)
def plaqs(U,pl): return [qm(qm(U[a],U[b]),qm(qi(U[d]),qi(U[e])))[0] for a,b,d,e in pl]
def sym_ok(U,links,S,flip): # conj by q_k and centre flips restore U
    ok=True
    for k in range(3):
        for l,(v,w,i) in enumerate(links):
            u=qm(qm(q[k],U[l]),qi(q[k])); s=flip(k,S[v],i); ok&=max(abs(s*a-b) for a,b in zip(u,U[l]))<1e-12
    return ok
for L in (2,4):
    S,links,pl=torus(L,3); U=[]
    for (v,w,i) in links:
        x=S[v]; z=1 if i==0 else ((-1)**x[0] if i==1 else (-1)**(x[0]+x[1])); u=q[i] if x[i]==0 else [1.0,0,0,0]; U.append([z*t for t in u])
    p=plaqs(U,pl); g=Geo(U,links,len(S)); Ni=inv(g.N); t=sum(Ni[i][i] for i in range(len(Ni))); V=sum(1-a for a in p)
    ok=sym_ok(U,links,S,lambda k,x,i: -1 if (i!=k and x[i]==0) else 1)
    print("D=3 L=%d: V(T')=%.1f = 6L^3-6L=%d ; #plaquettes +1: %d ; tr N^-1=%.5f = 3L^3 G_L=%.5f (N invertible -> regular) ; symmetry fixes T': %s"%(L,V,6*L**3-6*L,sum(a>0 for a in p),t,3*L**3*GG(L,(0,1,1)),ok))
    c=1-2/L**2; print("      average eigenvalue of Ric_(B,mu) at [T'] <= 6G_L - (8/g0^4)(1-2/L^2) = %.4f - %.2f/g0^4, negative for g0^2 < %.3f"%(6*GG(L,(0,1,1)),8*c,math.sqrt(8*c/(6*GG(L,(0,1,1))))))
print("all even L up to 40: min over L of the threshold g0^2 =",round(min(math.sqrt(8*(1-2/L**2)/(6*GG(L,(0,1,1)))) for L in range(2,41,2)),3))
for L in (3,5):
    S,links,pl=torus(L,2); U=[q[i] for (_,_,i) in links]; p=plaqs(U,pl); g=Geo(U,links,len(S)); Ni=inv(g.N); t=sum(Ni[i][i] for i in range(len(Ni))); ok=sym_ok(U,links,S,lambda k,x,i: -1 if i!=k else 1)
    s=2*GG(L,(0,1))+GG(L,(1,1)); print("D=2 L=%d: all plaquettes -1: %s ; tr N^-1=%.5f = L^2(2G_pa+G_aa)=%.5f ; symmetry: %s ; average eigenvalue <= %.4f - 5.333/g0^4"%(L,all(a<-1+1e-12 for a in p),t,L*L*s,ok,8/3*s-.5))
print("D=2, growth of (8/3)(2G_pa+G_aa)-1/2 with L:",{L:round(8/3*(2*GG(L,(0,1))+GG(L,(1,1)))-.5,3) for L in (3,9,27,81,243)})
# one-site D=2: exact ground state control of the sign at T=(q1,q2) <-> (a,b,c)=(0,0,0)
