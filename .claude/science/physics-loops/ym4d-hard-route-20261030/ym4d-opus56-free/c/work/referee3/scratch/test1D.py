# 1D chain 0..n, both ends pinned: W(a J3)=Z(t+sum a)/Z(t), so R_t(Q,Qbar)=|sum Q|^2 * (-Z''/Z)(t).
# exact Z(t)=sum_l (2l+1) (i_l(beta)/i_0(beta))^n P_l(cos t).  Try to violate (A.2).
import math,cmath,random
def ratios(beta,L):
    # i_l/i_{l-1} by downward recurrence (continued fraction)
    r=[0.0]*(L+60)
    x=0.0
    out=[0.0]*(L+1)
    for l in range(L+50,0,-1):
        x=1.0/((2*l+1)/beta+x)      # i_l/i_{l-1}
        if l<=L: out[l]=x
    return out
def Zfun(beta,n,L=400):
    r=ratios(beta,L); lam=[1.0]; 
    for l in range(1,L+1): lam.append(lam[-1]*r[l])
    c=[(2*l+1)*lam[l]**n for l in range(L+1)]
    return c
def Zeval(c,t):
    x=math.cos(t); s=0.0; p0=1.0;p1=x; s=c[0]+c[1]*x
    for l in range(2,len(c)):
        p0,p1=p1,((2*l-1)*x*p1-(l-1)*p0)/l
        if c[l]<1e-300: break
        s+=c[l]*p1
    return s
def stiff(beta,n,t):
    c=Zfun(beta,n); h=1e-3
    z0=Zeval(c,t);zp=Zeval(c,t+h);zm=Zeval(c,t-h)
    return -(zp-2*z0+zm)/(h*h)/z0
def family(n,M,power,kap):
    # f_p(x)=p^{-power} phi(x) e^{i kap p x}, phi=sin(pi x/n)
    fam=[]
    for p in range(1,M+1):
        fam.append([p**(-power)*math.sin(math.pi*x/n)*cmath.exp(1j*kap*p*x) for x in range(n+1)])
        fam[-1][0]=0;fam[-1][n]=0
    return fam
def ratio(beta,n,fam,st):
    E=n
    u=[[f[x+1]-f[x] for x in range(n)] for f in fam]
    Q=sum(sum(0.5*(f[x]*complex(f[x+1]).conjugate()-complex(f[x]).conjugate()*f[x+1]) for x in range(n)) for f in fam)
    # ||T||^2=sum_{ij}|<u_i,u_j>|^2
    T2=0.0
    for a in range(len(u)):
        for b in range(len(u)):
            T2+=abs(sum(z*w.conjugate() for z,w in zip(u[a],u[b])))**2
    nr=[sum(abs(z)**2 for z in v) for v in u]; su=[max(abs(z) for z in f)**2 for f in fam]
    mins=sum(min(su[a]*nr[b],su[b]*nr[a]) for a in range(len(u)) for b in range(len(u)))
    rhs=(6*beta**2+4*beta**1.5+beta)*T2+beta*mins
    return abs(Q)**2*st/rhs
best=(0,)
for beta in (0.5,1,2,5,10,30,100):
    row=[]
    for n in (2,4,8,16,32,64,128):
        st=max(stiff(beta,n,t) for t in (0.0,0.5,1.0))
        m=0
        for M in (1,2,4,8):
            for power in (0.5,1.0,1.5):
                for kap in (2*math.pi/n*0.25,2*math.pi/n*0.5,2*math.pi/n,2*math.pi/n*2):
                    if kap*M>math.pi/1.5: continue
                    r=ratio(beta,n,family(n,M,power,kap),st)
                    m=max(m,r)
        row.append(round(m,5))
    print("beta",beta,"max LHS/RHS for n=2,4,...,128:",row)
