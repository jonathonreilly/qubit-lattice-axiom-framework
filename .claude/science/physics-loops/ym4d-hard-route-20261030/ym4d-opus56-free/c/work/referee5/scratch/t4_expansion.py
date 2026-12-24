#!/usr/bin/env python3
"""Test 4: exact test of the expansion argument of B.5 on a small discrete analogue.
 group Z_m (m=3,4) in place of the circle R/4piZ, spins sigma in Z_m x {0,1} (a 'charged' and a neutral component),
 s=2 (one midpoint per side, one interior site per cell), N=(4,2) (N_1=2 : periodic small side), alpha in Z_m^V, |V|=8.
 For fixed omega (random) all alpha and all S subset Lambda are enumerated.
 Checked: (1) sum over S reproduces sum_alpha prod u_k O O'; (2) every S without a chain L_0 - L_j gives exactly 0;
          (3) |sum| <= sum over connected S; (4) u_k depends only on the four corners."""
import math, random, itertools, cmath, sys, time
rng=random.Random(11); t0=time.time()
N0,N1,s=4,2,2; n0,n1=s*N0,s*N1
cells=[(a,b) for a in range(N0) for b in range(N1)]
V=[(a,b) for a in range(N0) for b in range(N1)]; Vi={v:i for i,v in enumerate(V)}
def r(k,z): return tuple(((s*k[m]+z[m]) if k[m]%2==0 else (s*(k[m]+1)-z[m]))%(n0,n1)[m] for m in (0,1))
Q=[(a,b) for a in range(3) for b in range(3)]; bQ=[z for z in Q if z!=(1,1)]
bedges=[((0,0),(1,0)),((1,0),(2,0)),((0,2),(1,2)),((1,2),(2,2)),((0,0),(0,1)),((0,1),(0,2)),((2,0),(2,1)),((2,1),(2,2))]
nb=[(0,1),(2,1),(1,0),(1,2)]
corners=lambda k:[((k[0]+a)%N0,(k[1]+b)%N1) for a in (0,1) for b in (0,1)]
def ell(x,m): x%=m; return x if x<m/2 else x-m
def half(l): return math.floor(l/2)
def comp(S,j):
    par=list(range(len(V)))
    def f(i):
        while par[i]!=i: i=par[i]
        return i
    for k in S:
        c=[Vi[x] for x in corners(k)]
        for y in c[1:]: par[f(y)]=f(c[0])
    A={f(Vi[(0,b)]) for b in range(N1)}; B={f(Vi[(j,b)]) for b in range(N1)}
    return bool(A&B)
def minchain(S,j): pass
for m in (3,4):
    for trial in range(4 if m==3 else 1):
        # invariant symmetric weight on spins (a,c): exp(V_{c c'}(a-a')), V even in a-a', symmetric in c,c'
        amp=rng.choice([0.3,0.8,1.5]); T={}
        for c in (0,1):
            for c2 in (0,1):
                for d in range(m):
                    if (c,c2,d) not in T:
                        x=math.exp(amp*rng.gauss(0,1)); 
                        for q in ((c,c2,d),(c2,c,d),(c,c2,-d%m),(c2,c,-d%m)): T[q]=x
        w=lambda p,q: T[(p[1],q[1],(p[0]-q[0])%m)]
        nu={0:1.0,1:rng.random()*2+0.1}
        om={}
        for x0 in range(n0):
            for x1 in range(n1):
                if x0%2==0 or x1%2==0: om[(x0,x1)]=(rng.randrange(m),rng.randrange(2))
        def Phi(al,x):
            a,b=x[0]//2,x[1]//2
            if x[0]%2==0 and x[1]%2==0: return al[Vi[(a,b)]]
            if x[0]%2==1: X=(a,b); Y=((a+1)%N0,b)
            else: X=(a,b); Y=(a,(b+1)%N1)
            return (al[Vi[X]]+half(ell(al[Vi[Y]]-al[Vi[X]],m)))%m
        def calZ(vals):
            p=1.0
            for x,y in bedges: p*=math.sqrt(w(vals[x],vals[y]))
            return p*sum(nu[c]*math.prod(w((a,c),vals[q]) for q in nb) for a in range(m) for c in (0,1))
        # u_k as a table of the four corners; check that it does not depend on the other alphas
        tab=[]
        for k in cells:
            cs=[Vi[x] for x in corners(k)]; d={}
            for c4 in itertools.product(range(m),repeat=4):
                al=[rng.randrange(m) for _ in V]
                for i,v in zip(cs,c4): al[i]=v
                vals={z:((Phi(al,r(k,z))+om[r(k,z)][0])%m,om[r(k,z)][1]) for z in bQ}
                d[c4]=calZ(vals)
                al2=[rng.randrange(m) for _ in V]
                for i,v in zip(cs,c4): al2[i]=v
                vals2={z:((Phi(al2,r(k,z))+om[r(k,z)][0])%m,om[r(k,z)][1]) for z in bQ}
                assert abs(calZ(vals2)-d[c4])<1e-12*d[c4]
            tab.append((cs,d,min(d.values())))
        j=2
        ch=cmath.exp(2j*math.pi/m)
        fO=[rng.gauss(0,1) for _ in range(2)]
        # O: charge one function on the line L_0 (uses a midpoint and a vertex and neutral comps), O': arbitrary on L_j
        g=[complex(rng.gauss(0,1),rng.gauss(0,1)) for _ in range(m*m*m*m)]
        nS=1<<len(cells); term=[0j]*nS; absr=[0.0]*nS
        conn=[comp([cells[i] for i in range(8) if S>>i&1],j) for S in range(nS)]
        tot=0j; Omax=0; Opmax=max(abs(x) for x in g)
        for al in itertools.product(range(m),repeat=len(V)):
            sp=lambda x:(Phi(al,x)+om[x][0])%m
            a0,a1=sp((0,0)),sp((0,1)); O=ch**a0*(1+0.7*math.cos(2*math.pi*(a0-a1)/m)+0.3*math.sin(2*math.pi*(a0-a1)/m))
            b=[sp((s*j,q)) for q in range(4)]; Op=g[b[0]+m*b[1]+m*m*b[2]+m**3*b[3]]
            Omax=max(Omax,abs(O)); OO=O*Op
            us=[(d[tuple(al[i] for i in cs)],mk) for cs,d,mk in tab]
            tot+=math.prod(u for u,_ in us)*OO
            # subset products by doubling
            pr=[1.0]
            for u,mk in us: pr=[p*mk for p in pr]+[p*(u-mk) for p in pr]
            for S in range(nS):
                term[S]+=pr[S]*OO; absr[S]+=pr[S]
            if m==4 and al[0]>0: break   # for m=4 only alpha_0=0.. see below
        if m==4:
            # full enumeration is 65536 alphas; do it completely but with a lighter loop
            term=[0j]*nS; absr=[0.0]*nS; tot=0j
            for al in itertools.product(range(m),repeat=len(V)):
                sp=lambda x:(Phi(al,x)+om[x][0])%m
                a0,a1=sp((0,0)),sp((0,1)); O=ch**a0*(1+0.7*math.cos(2*math.pi*(a0-a1)/m)+0.3*math.sin(2*math.pi*(a0-a1)/m))
                b=[sp((s*j,q)) for q in range(4)]; Op=g[b[0]+m*b[1]+m*m*b[2]+m**3*b[3]]; OO=O*Op; Omax=max(Omax,abs(O))
                us=[(d[tuple(al[i] for i in cs)],mk) for cs,d,mk in tab]
                tot+=math.prod(u for u,_ in us)*OO
                pr=[1.0]
                for u,mk in us: pr=[p*mk for p in pr]+[p*(u-mk) for p in pr]
                for S in range(nS):
                    x=pr[S]
                    if x: term[S]+=x*OO; absr[S]+=x
        scale=sum(absr)
        dis=max(abs(term[S])/scale for S in range(nS) if not conn[S]); nd=sum(not c for c in conn)
        rec=abs(sum(term)-tot)/scale
        bound=Omax*Opmax*sum(absr[S] for S in range(nS) if conn[S])
        print("m=%d amp=%.1f: disconnected S: %d of %d, max |term|/total mass = %.1e ; reconstruction defect %.1e ; |sum|=%.3e <= bound %.3e ; P(connected|omega)=%.3f  %.0fs"
              %(m,amp,nd,nS,dis,rec,abs(tot),bound,sum(absr[S] for S in range(nS) if conn[S])/scale,time.time()-t0)); sys.stdout.flush()
