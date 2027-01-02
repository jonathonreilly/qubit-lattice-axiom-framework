# U(1) analogue of Lemma 3.5 / Cor 3.6: ring transfer operator in Fourier space, total charge 0 sector (vacuum sector).
import math, cmath, itertools
def ive(n,x,K=2000):
    n=abs(n); s=0.5*(1+math.exp(-2*x)*(-1)**n)
    for k in range(1,K):
        t=math.pi*k/K; s+=math.exp(x*(math.cos(t)-1))*math.cos(n*t)
    return s/K
class Ring:
    def __init__(self,n,beta,M):
        self.n=n; self.I=[ive(k,beta) for k in range(0,4*M+2)]
        self.conf=[m for m in itertools.product(range(-M,M+1),repeat=n) if sum(m)==0]
        self.idx={m:i for i,m in enumerate(self.conf)}
        self.kh=[math.prod(math.sqrt(self.I[abs(x)]) for x in m) for m in self.conf]
        self.M=M; self.kmax=2*M
        # one-bond shifts: bond t couples m_t -> m_t - k, m_{t+1} -> m_{t+1}+k
        self.sh=[]
        for t in range(n):
            tab=[]
            for i,m in enumerate(self.conf):
                row=[]
                for k in range(-self.kmax,self.kmax+1):
                    mm=list(m); mm[t]+=k; mm[(t+1)%n]-=k      # source index for output m
                    j=self.idx.get(tuple(mm))
                    if j is not None and self.I[abs(k)]>1e-17: row.append((j,k,self.I[abs(k)]))
                tab.append(row)
            self.sh.append(tab)
    def eV(self,v,th):
        # multiply by prod_t exp(beta(cos(phi_{t+1}-phi_t+th*delta_{t0})-1)) ; truncated Fourier space
        for t in range(self.n):
            ph=[cmath.exp(1j*k*th) for k in range(-self.kmax,self.kmax+1)] if t==0 else None
            tab=self.sh[t]
            if ph: v=[sum(I*ph[k+self.kmax]*v[j] for j,k,I in row) for row in tab]
            else: v=[sum(I*v[j] for j,k,I in row) for row in tab]
        return v
    def ground(self,th,it=400):
        v=[1.0+0j if all(x==0 for x in m) else 0j for m in self.conf]; l=0
        for _ in range(it):
            u=[a*b for a,b in zip(self.kh,v)]; u=self.eV(u,th); u=[a*b for a,b in zip(self.kh,u)]
            nr=math.sqrt(sum(abs(x)**2 for x in u)); u=[x/nr for x in u]
            d=max(abs(x-y) for x,y in zip(u,v)); v=u
            if d<1e-15: break
        # sign/phase: Fourier coefficient at m=0 is the mean of Omega; K^{1/2}Omega>0 => positive
        z=v[self.idx[(0,)*self.n]]; ph=z/abs(z); return [x/ph for x in v],nr
def ov(a,b): return sum((x.conjugate()*y) for x,y in zip(a,b))
for beta in (0.6,1.0):
    M=3
    res={}
    d=1e-3
    lam={}
    for n in (2,3,4,5):
        R=Ring(n,beta,M if n<5 else 2)
        out=[]
        for th in (0.0,1.0,2.0,math.pi):
            a,l=R.ground(th); b,_=R.ground(th+d)
            out.append(2*(1-ov(a,b).real)/d**2)
            if th==0.0: lam[n]=l; l0=l
        print("beta",beta,"ring n",n,"dim",len(R.conf),"alpha^(n)(h) for twist 0,1,2,pi:",[round(x,7) for x in out])
        if n in (4,):
            # G(v)=<Omega_*,R_I(v)Omega_*>, I=half ring: phases exp(-i v sum_{x in I} m_x)
            om,_=R.ground(0.0); I=n//2
            for v in (d*10,0.5):
                g=sum(abs(c)**2*math.cos(v*sum(m[:I])) for c,m in zip(om,R.conf))
                print("     half-ring charge:  (1-G(v))/v^2 at v=",v,":",round((1-g)/v**2,7))
