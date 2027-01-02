# SU(N) version of oneloop.py.  bhat = 4/g^2 = 2 beta/N.  One-loop shift of bhat_mu_nu (in units w_mu w_nu):
# C_N = (N/2){ 8 int[(1/3)cc-(1+c)(1+c)]/K^2 - 2(1/w_mu+1/w_nu) int 1/K } - (1/2)(N-2/N) I/(w_mu w_nu)
# 4D rate of bhat per log L: 11N/(6 pi^2).   Check: Lambda_MSbar/Lambda_L = 19.82 (N=2), 28.81 (N=3).
import numpy as np, importlib.util
spec=importlib.util.spec_from_file_location("ol","work/agents/challenge-c/oneloop.py"); ol=importlib.util.module_from_spec(spec); spec.loader.exec_module(ol)
g0,g1=ol.g0,ol.g1; pi=np.pi
y=np.linspace(-30,40,14001); t=np.exp(y); h=y[1]-y[0]
def parts(xi,mu,nu):
    w=np.array([xi,xi,1/xi,1/xi]); G0=[g0(w[s]*t) for s in range(4)]; G1=[g1(w[s]*t) for s in range(4)]
    o=[s for s in range(4) if s not in (mu,nu)]
    A=t*G0[o[0]]*G0[o[1]]*((1/3.)*G1[mu]*G1[nu]-(G0[mu]+G1[mu])*(G0[nu]+G1[nu]))
    tail=-(11/3.)/(16*pi**2)*t/(t+1.0)
    I2=8*h*(A*t-tail).sum()+(11/(6*pi**2))*np.euler_gamma
    f=G0[0]*G0[1]*G0[2]*G0[3]; I1=h*(f*t).sum()
    def D(m):
        q=[s for s in range(4) if s!=m]; return h*(G0[q[0]]*G0[q[1]]*G0[q[2]]*2*w[m]*(G0[m]-G1[m])*t).sum()
    return I2-2*(1/w[mu]+1/w[nu])*I1, (D(mu)+D(nu))/(w[mu]*w[nu])
def Cn(N,xi):
    r=[]
    for (m,n) in ((0,1),(2,3),(0,2)):
        a,b=parts(xi,m,n); r.append(N/2*a-0.5*(N-2/N)*b)
    return r
def lam(N,xi,c1):
    a,b,m=Cn(N,xi); s=(a+b+4*m)/6; return -0.5*np.log(xi)-(s-c1)*6*pi**2/(11*N), s
if __name__=="__main__":
    base={}
    for N in (2,3,4,5,8,1000):
        a,b,m=Cn(N,1.0); base[N]=(a+b+4*m)/6
        c0=base[N]+N/2/(6*pi**2)
        print("N",N,"Lambda_MS/Lambda_L =",round(float(np.exp(-c0*6*pi**2/(11*N))),4),"  asymptotic slope of log m_par per log xi:",round(-1+pi*(8-4/N**2)/22,5))
    print("lambda(xi) = log[m_par(u)/m_par(0)] at beta->infinity, fixed u")
    print("   xi      u   "+"".join(f"   SU({N})   " for N in (2,3,4,5,8)))
    for xi in [1,1.2,1.5,2,2.5,3,3.5,4,4.5,5,5.5,6,7,8,10,12,15,20,30,50,100,300,1000,1e4]:
        print(f"{xi:8.1f} {2*np.log(xi):6.3f} "+"".join(f"{lam(N,xi,base[N])[0]:11.5f} " for N in (2,3,4,5,8)))
