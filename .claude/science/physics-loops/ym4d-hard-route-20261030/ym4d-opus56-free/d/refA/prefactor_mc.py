# Test of (2.2) for the true SU(2) measure: log Z^0(beta) = - int_0^beta <S_0> d beta', Metropolis, pure python.
# Compare  log Z^0 + (9N/2) log beta  with  log 2 - 3N log(2 pi^2) + (9N/2) log(2 pi) - log det L_0.
import math, random, sys, time
sys.path.insert(0, '(SSD)/Mac Storage/Work/Codex/ym4d/opus-free-d/work/refA')
from hessian import Lat, qm, qc, qexp
from phiG import logdetL0
def run(n,M3,M4,bmax,npts,sweeps,seed):
    rnd = random.Random(seed)
    L = Lat(n,M3,M4,0); N=L.N; nl=4*N
    # plaquettes containing each link
    of=[[] for _ in range(nl)]
    for i,p in enumerate(L.pl):
        for l in set(p[:4]): of[l].append(p)
    def loc(U,l):
        t=0.0
        for a,b,c,d,s in of[l]:
            A=qm(U[a],U[b]); B=qm(U[d],U[c])
            t-= s*(A[0]*B[0]+A[1]*B[1]+A[2]*B[2]+A[3]*B[3])
        return t
    g=rnd.gauss
    def rq():
        v=(g(0,1),g(0,1),g(0,1),g(0,1)); r=math.sqrt(sum(x*x for x in v)); return tuple(x/r for x in v)
    U=[rq() for _ in range(nl)]
    # grid in u = log(1+beta), Simpson
    umax=math.log(1+bmax); m=npts if npts%2==0 else npts+1
    vals=[]; errs=[]
    eps=2.0
    for k in range(m+1):
        b=math.exp(umax*k/m)-1
        sw = sweeps
        therm = sweeps//5
        acc=0; tot=0; sm=0.0; blocks=[]; bl=0.0; nb=0
        bsz=max(1,sw//20)
        for t in range(-therm,sw):
            for l in range(nl):
                old=U[l]; e0=loc(U,l)
                for _ in range(2):
                    U[l]=qm(qexp((g(0,eps),g(0,eps),g(0,eps))),old)
                    e1=loc(U,l); tot+=1
                    if e1<=e0 or rnd.random()<math.exp(-b*(e1-e0)):
                        old=U[l]; e0=e1; acc+=1
                    else: U[l]=old
            if t<0 and (t+therm)%10==9:
                r=acc/max(1,tot)
                if r<0.35: eps*=0.9
                elif r>0.5: eps=min(3.0,eps*1.1)
                acc=tot=0
            if t>=0:
                s=L.S(U); bl+=s; nb+=1
                if nb==bsz: blocks.append(bl/nb); bl=0.0; nb=0
            if t%200==0:
                U=[tuple(x/math.sqrt(sum(y*y for y in q)) for x in q) for q in U]
        mean=sum(blocks)/len(blocks); var=sum((x-mean)**2 for x in blocks)/(len(blocks)*(len(blocks)-1))
        vals.append((b,mean)); errs.append(math.sqrt(var))
    # Simpson for int <S> (1+beta) du
    h=umax/m; I=0.0; e2=0.0; out=[]
    for k in range(0,m,2):
        f=[vals[k+j][1]*(1+vals[k+j][0]) for j in range(3)]
        I+=h/3*(f[0]+4*f[1]+f[2])
        for j,w in ((0,1),(1,4),(2,1)): e2+=(h/3*w*errs[k+j]*(1+vals[k+j][0]))**2
        b=vals[k+2][0]
        out.append((b,-I+4.5*N*math.log(b),math.sqrt(e2),vals[k+2][1]*b/(4.5*N)))
    pred=math.log(2)-3*N*math.log(2*math.pi**2)+4.5*N*math.log(2*math.pi)-logdetL0(n,M3,M4)
    return pred,out
if __name__=="__main__":
    n,M3,M4=map(int,sys.argv[1:4]); bmax=float(sys.argv[4]); npts=int(sys.argv[5]); sw=int(sys.argv[6]); seed=int(sys.argv[7])
    t=time.time(); pred,out=run(n,M3,M4,bmax,npts,sw,seed)
    print("(n,M3,M4)=(%d,%d,%d) predicted limit of log Z^0 + 4.5 N log beta = %.4f"%(n,M3,M4,pred))
    for b,y,e,r in out[-10:]: print("  beta %7.2f  y=%.4f +- %.4f   y-pred=%.4f  beta*(y-pred)=%.3f  beta<S>/(9N/2)=%.4f"%(b,y,e,y-pred,b*(y-pred),r))
    print("  time %.0fs"%(time.time()-t))
