# Referee D. Two bounds on the pressure from ONE box, tested on an exactly solvable
# reflection-positive model with two equivalent axes: the 2D Ising torus (Kaufman's formula).
# M(t;P) = Tr T_P^t / lambda_max(T_P)^t,  phi = log Z per site in the infinite lattice.
# (i)  Lemma B of the text:            P'^-1 log M(t;P') <= P^-1 [log Z(t,P) - t P phi],  P <= P'
# (ii) run 2453, Lemma 451 (967):      log M(t;P')/(P'-t) <= log M(t;P)/(P-t),            t < P <= P'
# (ii) uses the transfer operator of one spatial box only; (i) also needs phi.
import math, itertools

def lse(a):
    m=max(a); return m+math.log(sum(math.exp(x-m) for x in a))

def gammas(K,N):
    c=math.cosh(2*K)/math.tanh(2*K); g=[]
    for l in range(2*N):
        g.append(2*K+math.log(math.tanh(K)) if l==0 else math.acosh(max(1.0,c-math.cos(math.pi*l/N))))
    return g

def logZ(K,M,N):                       # M rows (time), N columns (space)
    g=gammas(K,N); odd=[g[2*r+1] for r in range(N)]; ev=[g[2*r] for r in range(N)]
    lc=lambda x: abs(x)+math.log1p(math.exp(-2*abs(x)))
    ls=lambda x: abs(x)+math.log(-math.expm1(-2*abs(x)))
    t1=sum(lc(M*x/2) for x in odd); t2=sum(ls(M*x/2) for x in odd); t3=sum(lc(M*x/2) for x in ev)
    pos=[t1,t2,t3]; sgn=1; t4=None
    if abs(ev[0])>1e-14:
        t4=sum(ls(M*x/2) for x in ev); sgn=1 if ev[0]>0 else -1
    m=max(pos+([t4] if t4 is not None else []))
    s=sum(math.exp(x-m) for x in pos)+(sgn*math.exp(t4-m) if t4 is not None else 0.0)
    return -math.log(2)+M*N/2*math.log(2*math.sinh(2*K))+m+math.log(s)

def loglam(K,N):
    g=gammas(K,N); return N/2*math.log(2*math.sinh(2*K))+0.5*sum(g[2*r+1] for r in range(N))

def phi(K,n=4000):
    c=math.cosh(2*K)/math.tanh(2*K)
    return 0.5*math.log(2*math.sinh(2*K))+0.5*sum(math.acosh(c-math.cos(math.pi*(2*r+1)/n)) for r in range(n))/n

def brute(K,M,N):
    Z=0.0
    for s in itertools.product((1,-1),repeat=M*N):
        e=sum(s[i*N+j]*(s[((i+1)%M)*N+j]+s[i*N+(j+1)%N]) for i in range(M) for j in range(N))
        Z+=math.exp(K*e)
    return math.log(Z)

print("Kaufman against direct enumeration:")
for (K,M,N) in ((0.3,3,4),(0.44,4,3),(0.6,3,5)):
    print("  K=%.2f %dx%d  %.12f  %.12f"%(K,M,N,logZ(K,M,N),brute(K,M,N)))
Kc=0.5*math.log(1+math.sqrt(2))
v1=v2=n1=n2=0; w1=w2=0.0
for K in (0.2,0.35,Kc,0.5,0.7):
    ph=phi(K)
    for t in range(1,13):
        lm={P:logZ(K,t,P)-t*loglam(K,P) for P in range(2,41)}
        for P in range(2,41):
            F=logZ(K,t,P)-t*P*ph
            for Q in range(P,41):
                a=lm[Q]/Q; b=F/P; n1+=1; v1+= a>b+1e-9
                w1=max(w1,a/b if b>1e-9 else 0.0)
                if P>t:
                    a=lm[Q]/(Q-t); b=lm[P]/(P-t); n2+=1; v2+= a>b+1e-9
                    if Q>P and b>1e-6: w2=max(w2,a/b)
print("(i)  Lemma B:      %d violations of %d, largest ratio %.6f"%(v1,n1,w1))
print("(ii) (967) bound:  %d violations of %d, largest ratio %.6f (P' > P)"%(v2,n2,w2))
print("One box against the limit, K = 0.35, t = 6: f = lim P^-1 log M(t;P)")
f=(logZ(0.35,6,400)-6*loglam(0.35,400))/400
for P in (8,12,24,40):
    print("  P=%2d  f=%.6f   Lemma B (needs phi) %.6f   (967) (one spatial box) %.6f"%(
        P,f,(logZ(0.35,6,P)-6*P*phi(0.35))/P,(logZ(0.35,6,P)-6*loglam(0.35,P))/(P-6)))
