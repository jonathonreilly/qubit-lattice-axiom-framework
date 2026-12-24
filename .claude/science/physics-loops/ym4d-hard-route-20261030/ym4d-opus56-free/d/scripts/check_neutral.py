# Checks for Section 5.5 (centre-neutral sector).
#  1. det L_0^g for the flat field with holonomies i, j, w_g, +-1, built from quaternions, against the product formula (5.15)
#  2. Proposition 7.4 on the exact Gaussian traces  y_g = G^g : every inequality in its proof
#  3. N_G <= X^2 e^X ; sizes of N_G and Phi_G ; two-sided bounds for the neutral gap on the base side 2M
import math, itertools
def qm(a,b):
    return (a[0]*b[0]-a[1]*b[1]-a[2]*b[2]-a[3]*b[3], a[0]*b[1]+a[1]*b[0]+a[2]*b[3]-a[3]*b[2],
            a[0]*b[2]-a[1]*b[3]+a[2]*b[0]+a[3]*b[1], a[0]*b[3]+a[1]*b[2]-a[2]*b[1]+a[3]*b[0])
def qc(a): return (a[0],-a[1],-a[2],-a[3])
ONE=(1,0,0,0); I=(0,1,0,0); J=(0,0,1,0); K=(0,0,0,1); MONE=(-1,0,0,0)
W={(0,0):ONE,(1,0):J,(0,1):I,(1,1):K}
def logdet(A):
    n=len(A); A=[r[:] for r in A]; s=0.0
    for c in range(n):
        p=max(range(c,n),key=lambda r:abs(A[r][c]))
        if p!=c: A[c],A[p]=A[p],A[c]
        s+=math.log(abs(A[c][c]))
        for r in range(c+1,n):
            f=A[r][c]/A[c][c]
            if f:
                for k in range(c,n): A[r][k]-=f*A[c][k]
    return s
def L0(dims,g,g4=ONE):
    hol=[I,J,W[g],g4]
    sites=list(itertools.product(*[range(d) for d in dims])); idx={s:i for i,s in enumerate(sites)}
    n=3*len(sites); M=[[0.0]*n for _ in range(n)]
    for s in sites:
        for mu in range(4):
            t=list(s); t[mu]=(t[mu]+1)%dims[mu]; t=tuple(t)
            V=hol[mu] if s[mu]==dims[mu]-1 else ONE
            # (tau w)(s) = V w(t) V^* ; add (tau-1)^*(tau-1)
            R=[[0]*3 for _ in range(3)]
            for c in range(3):
                e=[0,0,0,0]; e[c+1]=1
                r=qm(qm(V,tuple(e)),qc(V))
                for d in range(3): R[d][c]=r[d+1]
            a,b=idx[s],idx[t]
            for c in range(3):
                M[3*a+c][3*a+c]+=1; M[3*b+c][3*b+c]+=1
                for d in range(3):
                    M[3*a+d][3*b+c]-=R[d][c]; M[3*b+c][3*a+d]-=R[d][c]
    return M
E=((0,1),(1,0),(1,1))            # thin shifts of the colours i, j, k
def chi(c,g): return [(-1)**g[0],(-1)**g[1],(-1)**(g[0]+g[1])][c]
def modes(n1,n2,M4):
    out=[]
    for c in range(3):
        for a in range(n1):
            for b in range(n2):
                for q in range(M4):
                    k=(math.pi*(2*a+E[c][0])/n1, math.pi*(2*b+E[c][1])/n2, 2*math.pi*q/M4)
                    out.append((c,2*math.asinh(math.sqrt(sum(math.sin(x/2)**2 for x in k)))))
    return out
GG=[(0,0),(1,0),(0,1),(1,1)]
worst=0
for dims in ((2,2,2,2),(2,3,2,2),(3,2,3,2),(2,2,3,3)):
    for g in GG:
        for g4 in (ONE,MONE):
            if dims!=(2,2,2,2) and g4==MONE: continue
            d=logdet(L0(dims,g,g4))
            f=sum(dims[2]*w+2*math.log1p(-chi(c,g)*math.exp(-dims[2]*w)) for c,w in modes(dims[0],dims[1],dims[3]))
            worst=max(worst,abs(d-f))
print('1. log det L_0^g, matrix against (5.15): largest difference %.1e'%worst)
cache={}
def md(n,M4):
    if (n,M4) not in cache: cache[(n,M4)]=modes(n,n,M4)
    return cache[(n,M4)]
def v(n,M3,M4,g): return sum(-2*math.log1p(-chi(c,g)*math.exp(-M3*w)) for c,w in md(n,M4))
def NG(n,M3,M4):
    # neutral part of prod (1-chi x)^-2, by degree 0..: exact by the average over g; use expm1 of deviations from the linear term
    vs=[v(n,M3,M4,g) for g in GG]
    lin=[sum(2*chi(c,g)*math.exp(-M3*w) for c,w in md(n,M4)) for g in GG]   # averages to 0
    return sum((math.expm1(a)-a)+(a-l) for a,l in zip(vs,lin))/4
def F(n,M3,M4): return v(n,M3,M4,(0,0))-M3*sum(w for c,w in md(n,M4))
bad=0; rows=[]
for n in (1,2,3,4,6):
    om=2*math.asinh(math.sin(math.pi/(2*n)))
    for m in (3,4,5,6):
        M=m*n
        Phi=4*F(n,M,M)-F(n,2*M,2*M)
        if Phi<=0 or Phi>1/50: continue
        th=13*Phi; N0=NG(n,M,2*M); u=max(th*th,16*N0)
        X=sum(-2*math.log1p(-math.exp(-M*w)) for c,w in md(n,2*M))
        ok=[u<=0.2176, NG(n,M,2*M)<=X*X*math.exp(X)]
        Nk=N0
        for k in range(1 if n>3 else 2):
            Th=th**(2**(k+1)); a,b=2**k*M,2**(k+1)*M
            s=math.expm1(v(n,a,b,(0,0)))
            ok.append(s<=0.052*th**(2**k)*(1+1e-9))                       # N + sum K <= 0.052 theta^(2^k)
            NN=NG(n,a,2*b); ok.append(NN<=2.02*Nk+0.03*Th)
            N1=NG(n,2*a,2*b); ok.append(N1<=NN*NN*(1+1e-9)); ok.append(N1<=u**(2**(k+1))/16)
            for M4 in range(b,2*b+1,max(1,b//5)): ok.append(NG(n,a,M4)<=0.2*u**(2**k))
            # step A of the proof: Z^g(a,2b) <= Z^g(a,b)^2
            # i.e. v(a,2b) - 2 v(a,b) <= a (sum of omega at 2b - twice the sum at b); fsum, tolerance 1e-10
            dl=math.fsum([w for c,w in md(n,2*b)]+[-2*w for c,w in md(n,b)])
            for g in GG: ok.append(v(n,a,2*b,g)-2*v(n,a,b,g)<=a*dl+1e-10)
            Nk=N1
        bad+=ok.count(False)
        up=math.log(NG(n,M,2*M)/NG(n,2*M,2*M))/M
        rows.append('n %d m %d  Phi_G %.1e  N_G(M,2M) %.1e  e^(-2 om M) %.1e  lower bound/omega %.3f  upper bound/omega %.3f'%(n,m,Phi,N0,math.exp(-2*om*M),-math.log(u)/(M*om),up/om))
print('2. Proposition 7.4 on Gaussian traces: %d cases, violated inequalities: %d'%(len(rows),bad))
print('\n'.join(rows))
