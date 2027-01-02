# Try to break the conclusion of Theorem 2 at n=1: MC for the true measure (k=0 twist in the thin plane only),
# base M3 x M4, zero-momentum correlator in direction 3 of the local, gauge-invariant O(x)=(1/2)tr U_1(x) (n=1: a closed loop),
# and of the flip-even neutral E(x) = 1-(1/2)tr of the (1,2)-plaquette (twisted sign).  Tree level: mass omega_1 = 1.7627 for O.
import math, random, sys, time
sys.path.insert(0, '(SSD)/Mac Storage/Work/Codex/ym4d/opus-free-d/work/refA')
from hessian import Lat, qm, qc, qexp
def main(M3,M4,beta,sweeps,seed):
    rnd=random.Random(seed); g=rnd.gauss
    L=Lat(1,M3,M4,0); nl=4*L.N
    of=[[] for _ in range(nl)]
    for p in L.pl:
        for l in set(p[:4]): of[l].append(p)
    def loc(U,l):
        t=0.0
        for a,b,c,d,s in of[l]:
            A=qm(U[a],U[b]); B=qm(U[d],U[c]); t-=s*(A[0]*B[0]+A[1]*B[1]+A[2]*B[2]+A[3]*B[3])
        return t
    U=L.vacuum(); eps=1.0/math.sqrt(beta); acc=tot=0
    C=[0.0]*(M3//2+1); CE=[0.0]*(M3//2+1); mE=0.0; nm=0; blk=[]; cur=[0.0]*(M3//2+1); nb=0; bs=max(1,sweeps//20)
    t0=time.time()
    for t in range(-sweeps//5,sweeps):
        for l in range(nl):
            old=U[l]; e0=loc(U,l)
            U[l]=qm(qexp((g(0,eps),g(0,eps),g(0,eps))),old); e1=loc(U,l); tot+=1
            if e1<=e0 or rnd.random()<math.exp(-beta*(e1-e0)): acc+=1
            else: U[l]=old
        if t<0 and t%20==0:
            r=acc/tot; eps*= 0.9 if r<0.4 else (1.1 if r>0.55 else 1); acc=tot=0
        if t%50==0: U=[tuple(x/math.sqrt(sum(y*y for y in q)) for x in q) for q in U]
        if t<0: continue
        S=[0.0]*M3; E=[0.0]*M3
        for x in L.sites:
            S[x[2]]+=U[L.l(x,0)][0]
            a,b=U[L.l(x,0)],U[L.l(x,1)]; A=qm(a,b); B=qm(b,a); E[x[2]]+=1+sum(p*q for p,q in zip(A,B))
        for d in range(M3//2+1):
            c=sum(S[i]*S[(i+d)%M3] for i in range(M3))/M3/M4; C[d]+=c; cur[d]+=c
            CE[d]+=sum(E[i]*E[(i+d)%M3] for i in range(M3))/M3/M4
        mE+=sum(E)/M3; nm+=1; nb+=1
        if nb==bs: blk.append([c/nb for c in cur]); cur=[0.0]*(M3//2+1); nb=0
    C=[c/nm for c in C]; mE/=nm; CE=[c/nm-mE*mE/M4 for c in CE]
    err=[math.sqrt(sum((b[d]-C[d])**2 for b in blk)/len(blk)/(len(blk)-1)) for d in range(len(C))]
    print("n=1 base %dx%d beta=%.1f sweeps=%d (%.0fs)  omega_1=%.4f"%(M3,M4,beta,sweeps,time.time()-t0,2*math.asinh(1)))
    for d in range(len(C)):
        print("  d=%d  C_O=%.3e +- %.1e  C_O/C_O(0)=%.4f  tree %.4f   C_E/C_E(0)=%.4f"%(d,C[d],err[d],C[d]/C[0],
            math.cosh(1.762747*(M3/2-d))/math.cosh(1.762747*M3/2),CE[d]/CE[0]))
if __name__=="__main__": main(int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]))
