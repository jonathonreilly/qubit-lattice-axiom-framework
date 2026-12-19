# T2 (screen only, Monte Carlo, never a proof step): SU(2) Wilson, weight exp(b * sum_p tr(U_p)/2), L^4 torus.
# Estimates c(y) = E_x[exp(i y (S - <S>))] = Z(x+iy)/Z(x) up to a phase.  Z(x+iy)=0 iff c(y)=0.
# Criterion fixed before the run: FLAG at (x,y) if |c_hat| < 3*stderr while the Gaussian value exp(-y^2 Var/2) > 6*stderr.
import sys, math, random, cmath
L=int(sys.argv[1]); beta=float(sys.argv[2]); NSW=int(sys.argv[3]); seed=int(sys.argv[4])
random.seed(seed); V=L**4
def idx(x): return ((x[0]*L+x[1])*L+x[2])*L+x[3]
sites=[(a,b,c,d) for a in range(L) for b in range(L) for c in range(L) for d in range(L)]
nb=[[0]*4 for _ in range(V)]; pb=[[0]*4 for _ in range(V)]
for x in sites:
    for m in range(4):
        y=list(x); y[m]=(y[m]+1)%L; nb[idx(x)][m]=idx(y)
        y=list(x); y[m]=(y[m]-1)%L; pb[idx(x)][m]=idx(y)
U=[[(1.0,0.0,0.0,0.0)]*4 for _ in range(V)]
def mul(p,q):
    a,b,c,d=p; e,f,g,h=q
    return (a*e-b*f-c*g-d*h, a*f+b*e+c*h-d*g, a*g-b*h+c*e+d*f, a*h+b*g-c*f+d*e)
def cj(p): return (p[0],-p[1],-p[2],-p[3])
def staple(s,m):
    t=[0.0,0.0,0.0,0.0]; sm=nb[s][m]
    for n in range(4):
        if n==m: continue
        sn=nb[s][n]
        w=mul(mul(U[sm][n],cj(U[sn][m])),cj(U[s][n]))
        d=pb[s][n]
        w2=mul(mul(cj(U[nb[d][m]][n]),cj(U[d][m])),U[d][n])
        for i in range(4): t[i]+=w[i]+w2[i]
    return t
def heat(s,m):
    t=staple(s,m); k=math.sqrt(sum(v*v for v in t))
    if k<1e-12:
        while True:
            q=[random.gauss(0,1) for _ in range(4)]; r=math.sqrt(sum(v*v for v in q))
            if r>1e-9: U[s][m]=tuple(v/r for v in q); return
    bk=beta*k; lo=math.exp(-2*bk)
    while True:
        a0=1+math.log(lo+(1-lo)*random.random())/bk
        if random.random()**2 <= 1-a0*a0: break
    r=math.sqrt(max(0.0,1-a0*a0))
    while True:
        q=[random.gauss(0,1) for _ in range(3)]; n=math.sqrt(sum(v*v for v in q))
        if n>1e-9: break
    a=(a0,r*q[0]/n,r*q[1]/n,r*q[2]/n)
    vb=(t[0]/k,-t[1]/k,-t[2]/k,-t[3]/k)   # inverse of unit staple
    U[s][m]=mul(a,vb)
def action():
    S=0.0
    for s in range(V):
        for m in range(4):
            for n in range(m+1,4):
                w=mul(mul(U[s][m],U[nb[s][m]][n]),mul(cj(U[nb[s][n]][m]),cj(U[s][n])))
                S+=w[0]
    return S
Ss=[]
for sw in range(NSW):
    for s in range(V):
        for m in range(4): heat(s,m)
    Ss.append(action())
Ss=Ss[NSW//8:]; n=len(Ss); mean=sum(Ss)/n; var=sum((v-mean)**2 for v in Ss)/n
print('L',L,'beta',beta,'kept sweeps',n,'<X_p>',mean/(6*V),'Var(S)',var,'Var/plaq',var/(6*V))
B=20; bl=n//B
for y in (0.02,0.05,0.08,0.1,0.15,0.2,0.3):
    cs=[sum(cmath.exp(1j*y*(v-mean)) for v in Ss[i*bl:(i+1)*bl])/bl for i in range(B)]
    c=sum(cs)/B; err=math.sqrt(sum(abs(v-c)**2 for v in cs)/(B*(B-1)))
    g=math.exp(-y*y*var/2)
    flag='FLAG' if (abs(c)<3*err and g>6*err) else ('pass' if abs(c)>=3*err else 'no-info')
    print('  y %.2f  |c| %.4f  Re c %.4f  stderr %.4f  gauss %.4f  %s'%(y,abs(c),c.real,err,g,flag))
