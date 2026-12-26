# Attempt to violate Theorem 1 on explicit families that satisfy (T) in all directions:
#  (A) free massive field on the D-torus with random anisotropic stiffnesses (Mehler kernels, T_i>=0),
#  (B) sums of trivial phases  Z(b)=sum_j m_j exp(f_j |b|)  (T_i diagonal), including mixtures with (A) (tensor products/direct sums).
import math, random, itertools
def psi(D,x):
    Q=x; tot=0.0
    for k in range(1,D+1):
        tot+=2**(D-k+1)*math.expm1(Q)**2
        Q=2*Q+2*math.expm1(Q)**2
    return tot
KD={2:13.,3:57.,4:244.}; EPS={2:1/50.,3:1e-3,4:1e-3}
class Free:
    # log Z(b) - f|b|  computed stably through transfer direction 0:
    # log Z = -1/2 sum_{k_perp} log(prod_{k_0}) = -sum_{k_perp}[ b0 w/2 + log(1-e^{-b0 w}) ] - 1/2 |b| log c_0
    def __init__(s,D,rnd):
        s.D=D; s.c=[math.exp(rnd.uniform(-1.5,1.5)) for _ in range(D)]; s.m2=math.exp(rnd.uniform(-1,3)); s.mu=rnd.choice([1,1,2,3])
    def om(s,i,ks,b):  # frequency for transfer in direction i
        t=s.m2
        for j,kj in ks: t+=s.c[j]*(2-2*math.cos(2*math.pi*kj/b[j]))
        return 2*math.asinh(math.sqrt(t/s.c[i])/2)
    def F(s,b):
        D=s.D; r=0.0
        for ks in itertools.product(*[range(b[j]) for j in range(1,D)]):
            w=s.om(0,list(zip(range(1,D),ks)),b); r-= b[0]*w/2+math.log1p(-math.exp(-b[0]*w))
        n=1
        for x in b: n*=x
        return s.mu*(r-0.5*n*math.log(s.c[0]))
    def lam1(s,i,b):
        D=s.D; r=0.0; oth=[j for j in range(D) if j!=i]; n=1
        for ks in itertools.product(*[range(b[j]) for j in oth]):
            r-=s.om(i,list(zip(oth,ks)),b)/2
        for j in oth: n*=b[j]
        return s.mu*(r-0.5*n*math.log(s.c[i]))
class Mix:
    # Z = e^{F_free} * (1 + sum_j m_j e^{-g_j |b|})
    def __init__(s,D,rnd):
        s.D=D; s.A=Free(D,rnd); s.p=[(rnd.choice([1,2,5]),math.exp(rnd.uniform(-2,2))) for _ in range(rnd.randint(1,3))]; s.useA=rnd.random()<0.7
    def ex(s,b):
        n=1
        for x in b:n*=x
        return math.log1p(sum(m*math.exp(-g*n) for m,g in s.p))
    def F(s,b): return (s.A.F(b) if s.useA else 0.0)+s.ex(b)
    def lam1(s,i,b): return s.A.lam1(i,b) if s.useA else 0.0
def dbl(b,J): return tuple(2*x if j in J else x for j,x in enumerate(b))
def main():
    rnd=random.Random(5)
    worst={}
    def rec(name,val,info):
        if name not in worst or val>worst[name][0]: worst[name]=(val,info)
    cnt={2:0,3:0,4:0}
    maxV={2:3000,3:3000,4:2600}
    for trial in range(6000):
        D=rnd.choice([2,2,3,3,4]); full=set(range(D))
        M=rnd.choice([Free,Mix])(D,rnd)
        a=tuple(rnd.randint(1,{2:7,3:4,4:2}[D]) for _ in range(D))
        vol=1
        for x in a: vol*=x
        if vol*4**D>maxV[D]*(4 if D==4 else 3): continue
        F0=M.F(a); F1=M.F(dbl(a,full)); x=2**D*F0-F1
        rec('-Phi',-x,(D,a))
        if not (0<x<=EPS[D]): continue
        cnt[D]+=1
        F2=M.F(tuple(4*t for t in a))
        x1=2**D*F1-F2
        tol=1e-10*(1+abs(F2))
        rec('Phi(2a)/Psi(Phi(a)) %d'%D,(x1-tol)/psi(D,x),(a,x,x1))
        th=KD[D]*x
        # exact f for these families: bulk free energy by large box is expensive, so use lambda_1 instead for (c) and
        # an upper estimate of f: f<=F(b)/|b| for all b must hold -> compare with best available box
        va=1
        for t in a: va*=t
        fup=min(F0/va,F1/(va*2**D),F2/(va*4**D))      # f <= fup and f >= fup - tiny
        flow=F2/(va*4**D)-2*max(x1,0)**1/(va*4**D)-1e-12
        # (b) E>=0 on random b incl. extreme shapes
        for _ in range(6):
            b=tuple(rnd.choice([1,1,2,3,rnd.randint(1,8)]) for _ in range(D))
            v=1
            for t in b:v*=t
            if v>600: continue
            E=M.F(b)-flow*v
            rec('-E(b) %d'%D,-(E+1e-9*(1+abs(M.F(b)))),(a,b))
        # (b) upper bound and (c) for b in the first shell k=0 and k=1
        for k in (0,1):
            b=tuple(rnd.randint(2**k*t,2**(k+1)*t) for t in a); v=1
            for t in b:v*=t
            if v>{2:4000,3:3000,4:1500}[D]: continue
            Fb=M.F(b)
            Eb=Fb-fup*v   # lower estimate of E
            rec('E(b)/(4/3 K^-1 th^(2^k)) %d'%D,(Eb-1e-9*(1+abs(Fb)))/(4/3./KD[D]*th**(2**k)),(a,b,k))
            for i in range(D):
                si=math.expm1(Fb-b[i]*M.lam1(i,b))
                rec('s_i/theta^(2^k) %d'%D,(si-1e-9*(1+abs(Fb)))/th**(2**k),(a,b,k,i))
    print("number of accepted boxes:",cnt)
    for k in sorted(worst): print("%-34s max = %.6g   at %s"%(k,worst[k][0],worst[k][1]))
main()
