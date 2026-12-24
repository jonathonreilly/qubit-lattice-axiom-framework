# C.6(a): |<F>_{N+}-<F>_N| <= 4 S_i(N^-), Z2 d=3, slice 2x2 (32 gauge orbits), F=f(U_0)h(U_t), t=N_i/2 with random sign functions; M arbitrary integer >= N_i
import random, math
def build(bi,ba,bb):
    A=B=2; S=lambda x,y:(x%2)+2*(y%2)
    tree=[2*S(0,0),2*S(0,0)+1,2*S(1,0)+1]; free=[l for l in range(8) if l not in tree]
    def conf(c):
        u=[0]*8
        for i,l in enumerate(free): u[l]=c>>i&1
        return u
    us=[conf(c) for c in range(32)]
    V=[]
    for u in us:
        n=sum(u[2*S(x,y)]^u[2*S(x+1,y)+1]^u[2*S(x,y+1)]^u[2*S(x,y)+1] for x in range(2) for y in range(2)); V.append(math.exp(-bi*n))
    T=[[0.0]*32 for _ in range(32)]
    for g in range(8):
        gg=[g&1,g>>1&1,g>>2&1,0]
        for j in range(32):
            r=us[j][:]
            for x in range(2):
                for y in range(2): r[2*S(x,y)]^=gg[S(x,y)]^gg[S(x+1,y)]; r[2*S(x,y)+1]^=gg[S(x,y)]^gg[S(x,y+1)]
            for i in range(32):
                e=0
                for l in range(8):
                    if us[i][l]!=r[l]: e+=2*(bb if l&1 else ba)
                T[i][j]+=math.exp(-e)
    return [[T[i][j]*V[i]*V[j]/(8*32) for j in range(32)] for i in range(32)]
def mm(a,b):
    bt=list(zip(*b)); return [[sum(x*y for x,y in zip(r,c)) for c in bt] for r in a]
random.seed(11); worst=0; wf=None; n=0
for tr in range(60):
    sc=math.exp(random.uniform(math.log(0.05),math.log(1.5))); T=build(*[sc*math.exp(random.uniform(-1,1)) for _ in range(3)])
    P=[None,T]
    for m in range(2,12): P.append(mm(P[-1],T))
    # top eigenvalue
    v=[1.0]*32
    for _ in range(4000):
        w=[sum(a*b for a,b in zip(r,v)) for r in T]; lam=max(w); v=[x/lam for x in w]
    Z=[None]+[sum(P[m][i][i] for i in range(32)) for m in range(1,12)]
    for Ni in (2,4,6):
        t=Ni//2; Sm=Z[t]/lam**t-1
        for rep in range(4):
            f=[random.choice((-1,1)) for _ in range(32)]; h=[random.choice((-1,1)) for _ in range(32)] if rep else f
            def ex(m):
                return sum(f[i]*P[t][i][j]*h[j]*P[m-t][j][i] for i in range(32) for j in range(32))/Z[m]
            e0=ex(Ni)
            for M in range(Ni,11):
                d=abs(ex(M)-e0); n+=1
                if Sm>1e-10 and d/(4*Sm)>worst: worst=d/(4*Sm); wf=(Ni,M,Sm)
print("C.6(a): checks",n,"max |diff|/(4S) = %.4f"%worst,"at (N_i,M,S)=",wf)
