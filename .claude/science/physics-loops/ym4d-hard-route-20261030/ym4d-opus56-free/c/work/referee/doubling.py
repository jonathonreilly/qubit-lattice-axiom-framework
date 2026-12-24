# box criterion in d=2 on the Ising model with exact partition functions (Kaufman), including anisotropic couplings
import math
def logZ(M,N,Kx,Ky):
    # periodic M x N Ising, Kaufman formula; transfer along the N direction, M sites per row, coupling Kx in row, Ky between rows
    # Z = (2 sinh 2Ky)^{MN/2} * 1/2 * (prod_q odd 2cosh(N g/2) + prod_q odd 2 sinh + prod even 2cosh +- prod even 2sinh)
    Kd=-0.5*math.log(math.tanh(Ky))
    def gam(q):
        c=math.cosh(2*Kx)*math.cosh(2*Kd)-math.sinh(2*Kx)*math.sinh(2*Kd)*math.cos(math.pi*q/M)
        return math.acosh(max(c,1.0))
    odd=[gam(q) for q in range(1,2*M,2)]
    ev=[gam(q) for q in range(2,2*M,2)]
    g0=2*(Kd-Kx)          # signed gamma_0
    ev.append(g0)
    def lc(gs): return sum(abs(N*g/2)+math.log1p(math.exp(-abs(N*g))) for g in gs)
    def ls(gs):
        s=1; l=0
        for g in gs:
            x=N*g/2
            if abs(x)<1e-13: return 0,-1e300
            if x<0: s=-s
            l+=abs(x)+math.log(-math.expm1(-2*abs(x)))
        return s,l
    t=[(1,lc(odd)),ls(odd),(1,lc(ev))]
    s,l=ls(ev); t.append((-s,l))      # sign fixed by brute-force comparison below
    m=max(x[1] for x in t)
    return M*N/2*math.log(2*math.sinh(2*Ky))-math.log(2)+m+math.log(sum(s*math.exp(l-m) for s,l in t))
def brute(M,N,Kx,Ky):
    Z=0
    for c in range(1<<(M*N)):
        s=[[1-2*((c>>(i+M*j))&1) for i in range(M)] for j in range(N)]
        Z+=math.exp(sum(Kx*s[j][i]*s[j][(i+1)%M]+Ky*s[j][i]*s[(j+1)%N][i] for i in range(M) for j in range(N)))
    return math.log(Z)
for a in ((2,2,.3,.5),(3,4,.3,.2),(4,3,.5,.6),(2,4,.7,.1)): print("check Z",a,logZ(*a),brute(*a))
def eps(n,Kx,Ky):
    L=lambda a,b: logZ(a,b,Kx,Ky)
    a,b=n
    return max(2*L(a,2*b)-L(2*a,2*b), 2*L(2*a,b)-L(2*a,2*b))
def m_true(M,Kx,Ky):
    # gap of row transfer matrix with M sites: E1-E0 from both parity sectors
    Kd=-0.5*math.log(math.tanh(Ky))
    gam=lambda q: math.acosh(max(math.cosh(2*Kx)*math.cosh(2*Kd)-math.sinh(2*Kx)*math.sinh(2*Kd)*math.cos(math.pi*q/M),1.0))
    odd=sum(gam(q) for q in range(1,2*M,2))/2; ev=(sum(gam(q) for q in range(2,2*M,2))-2*(Kd-Kx))/2
    return odd-ev
print("criterion: eps(n), eps(2n), 50 eps(n)^2, claimed rate, true rate on the slice 2n")
worst=0
for (Kx,Ky) in ((.1,.1),(.2,.2),(.3,.3),(.1,.5),(.4,.4),(.42,.42),(.4406868,.4406868),(.6,.6)):
    row=[]
    for k in range(1,9):
        for sh in (1,2):
            n=(sh*2**k,2**k); e1=eps(n,Kx,Ky)
            if e1<=.01 and e1>1e-9:
                e2=eps((2*n[0],2*n[1]),Kx,Ky)
                if 50*e1*e1>1e-6: worst=max(worst,e2/(50*e1*e1)); assert math.log(1/(50*e1))/n[1]<=m_true(2*n[0],Kx,Ky)
                row.append((n,"%.2e"%e1,"%.2e"%max(e2,0),"%.2e"%(50*e1*e1),round(math.log(1/(50*e1))/n[1],4),round(m_true(2*n[0],Kx,Ky),4)))
    print((Kx,Ky),"triggers:",row[:2] if row else "never up to side 512; eps at 256: %.4f"%eps((256,256),Kx,Ky))
print("max eps(2n)/(50 eps(n)^2) seen:",worst)
# U(1) constants for Section 8
def ive(n,x,K=6000):
    s=0.5*(1+math.exp(-2*x)*(-1)**n)
    for k in range(1,K):
        t=math.pi*k/K; s+=math.exp(x*(math.cos(t)-1))*math.cos(n*t)
    return s/K
for b in (20.,200.):
    r1=ive(1,b)/ive(0,b)
    for f in (16,32):
        q=r1**(.65*f*b); print("U(1) beta_L",b,"nN/beta_L",f,"b(1-r1)",round(b*(1-r1),4),"q",q,"bracket 2*16*log((1+q)/(1-q)) =",2*16*math.log((1+q)/(1-q)))
