# Referee I, test H: algebra behind (1252), (1313), (1342) and the double preparation (1264).
# Standard library only; run with python3 -I
import random, math, cmath
random.seed(20261223)

def dot(a,b): return sum(x*y for x,y in zip(a,b))

def rand_conserved():
    """k=(w,0,0,p) spacelike; symmetric real T_{mu nu} with w T_{0nu} = p T_{3nu} (1158)."""
    p=random.uniform(.5,2.0); a=random.uniform(-.95,.95); w=a*p
    T=[[0.0]*4 for _ in range(4)]
    T00=random.gauss(0,1); T01=random.gauss(0,1); T02=random.gauss(0,1)
    T11=random.gauss(0,1); T22=random.gauss(0,1); T12=random.gauss(0,1)
    T[0][0]=T00; T[0][1]=T[1][0]=T01; T[0][2]=T[2][0]=T02
    T[3][0]=T[0][3]=a*T00
    T[3][1]=T[1][3]=a*T01; T[3][2]=T[2][3]=a*T02
    T[3][3]=a*a*T00
    T[1][1]=T11; T[2][2]=T22; T[1][2]=T[2][1]=T12
    return p,a,w,T

worst=0.0
for trial in range(2000):
    p,a,w,T=rand_conserved(); g=math.sqrt(1-a*a); q=g*p; d=random.uniform(.1,3)
    n=16
    s0=0.0; s1=[0.0,0.0]; s2=[[0.0,0.0],[0.0,0.0]]
    for m in range(n):
        th=2*math.pi*m/n; v=(math.cos(th),math.sin(th))
        e=(g*v[0],g*v[1],a); N=(1.0,-e[0],-e[1],-e[2])
        val=sum(N[i]*T[i][j]*N[j] for i in range(4) for j in range(4))
        ep=e[2]*p
        xi=(-ep*e[0],-ep*e[1],p-ep*e[2])
        assert abs(math.sqrt(dot(xi,xi))-q)<1e-12          # |xi| = q on the circle
        assert abs(xi[0]+a*q*v[0])<1e-12 and abs(xi[1]+a*q*v[1])<1e-12  # projection is exactly -a q v
        r=q/d
        s0+=r**-2*val/n
        for i in range(2):
            s1[i]+=r**-4*xi[i]/d*val/n
            for j in range(2): s2[i][j]+=r**-4*xi[i]*xi[j]/d**2*val/n
    t0=d*d/p**2*(g*g*T[0][0]+(T[1][1]+T[2][2])/2)
    t1=[a*d**3/p**3*T[0][1],a*d**3/p**3*T[0][2]]
    tr=(s2[0][0]+s2[1][1])/2; trT=(T[1][1]+T[2][2])/2
    s2[0][0]-=tr; s2[1][1]-=tr
    t2=[[a*a*d*d/(4*p*p)*(T[i+1][j+1]-(trT if i==j else 0)) for j in range(2)] for i in range(2)]
    sc=1+abs(t0)+abs(t1[0])+abs(t1[1])+max(abs(t2[i][j]) for i in range(2) for j in range(2))+r**-4
    err=max([abs(s0-t0)]+[abs(s1[i]-t1[i]) for i in range(2)]+[abs(s2[i][j]-t2[i][j]) for i in range(2) for j in range(2)])/sc
    worst=max(worst,err)
print("(1342): three circle averages, 2000 random conserved tensors, worst relative error %.2e"%worst)

# the tensor (1191) k k^T-(k^T eta k) eta is annihilated by every ray contraction on its circle
worst=0.0
eta=[1,-1,-1,-1]
for trial in range(2000):
    p=[random.gauss(0,1) for _ in range(3)]; pm=math.sqrt(dot(p,p)); a=random.uniform(-.95,.95); w=a*pm
    ph=[x/pm for x in p]
    u=[random.gauss(0,1) for _ in range(3)]; c=dot(u,ph); u=[x-c*y for x,y in zip(u,ph)]; um=math.sqrt(dot(u,u)); u=[x/um for x in u]
    e=[a*x+math.sqrt(1-a*a)*y for x,y in zip(ph,u)]
    k=[w]+p; N=[1]+[-x for x in e]; k2=w*w-pm*pm
    val=dot(N,k)**2-k2*sum(eta[i]*N[i]**2 for i in range(4))
    worst=max(worst,abs(val)/pm**2)
print("(1191) on its own circle: worst contraction %.2e (must be 0)"%worst)

# (1313): lambda^2 T_nn = 4 p_i p_j T_ij - 4 kappa p_i T_{nbar i} + kappa^2 T_{nbar nbar} for arbitrary real transfer
worst=0.0
for trial in range(2000):
    k=[random.gauss(0,1) for _ in range(4)]   # (omega,p1,p2,p3)
    # build a symmetric tensor with omega T_{0nu} = sum p_i T_{i nu}: T=sum c (A)(A)^T with A in the eta-orthocomplement of k
    # A must satisfy k0 A0 - sum p_i A_i = 0
    T=[[0.0]*4 for _ in range(4)]
    for r in range(5):
        A=[0.0]+[random.gauss(0,1) for _ in range(3)]
        A[0]=sum(k[i]*A[i] for i in range(1,4))/k[0]
        c=random.choice([-1,1])
        for i in range(4):
            for j in range(4): T[i][j]+=c*A[i]*A[j]
    N=(1,0,0,-1); Nb=(1,0,0,1)
    con=lambda x,y: sum(x[i]*T[i][j]*y[j] for i in range(4) for j in range(4))
    E1=(0,1,0,0); E2=(0,0,1,0); Es=(E1,E2)
    kap=k[0]-k[3]; lam=k[0]+k[3]
    lhs=lam**2*con(N,N)
    rhs=4*sum(k[i+1]*k[j+1]*con(Es[i],Es[j]) for i in range(2) for j in range(2))-4*kap*sum(k[i+1]*con(Nb,Es[i]) for i in range(2))+kap**2*con(Nb,Nb)
    sc=1+abs(lhs)+max(abs(T[i][j]) for i in range(4) for j in range(4))*(1+dot(k,k))
    worst=max(worst,abs(lhs-rhs)/sc)
print("(1313): 2000 random conserved tensors, worst relative error %.2e"%worst)

# (1264): one-slot word on the vacuum; amplitude on a vector with null generators K,L>=0:
#  psi = int h(tau) exp(-i(s e^{tau-i pi/2} K + v e^{-tau+i pi/2} L)) dtau, s>0>v
# must equal the integral over the real edge theta=0 with h(tau+? ) shifted, and over the edge theta=pi.
def gauss(z): return cmath.exp(-z*z/2)/math.sqrt(2*math.pi)
def edge(theta,s,v,K,L,n=60001,T=14.0):
    # contour tau -> tau + i(theta - pi/2): vector W(tau-i theta) weighted by h(tau - i(theta - pi/2)...)
    h=2*T/(n-1); tot=0j
    for i in range(n):
        t=-T+i*h
        z=complex(t,-(theta-math.pi/2))           # tau - i theta' with W argument  z - i pi/2 = t - i theta
        arg=z-1j*math.pi/2
        ex=-1j*(s*cmath.exp(arg)*K+v*cmath.exp(-arg)*L)
        wt=0.5 if i in(0,n-1) else 1.0
        if ex.real<-700: continue
        tot+=wt*gauss(z)*cmath.exp(ex)
    return tot*h
worst=0.0
for (s,v,K,L) in ((.7,-.4,1.3,.6),(1.1,-.2,.3,2.5),(.3,-.9,2.0,1.0)):
    mid=edge(math.pi/2,s,v,K,L); top=edge(1e-9,s,v,K,L,n=400001,T=9.0); bot=edge(math.pi-1e-9,s,v,K,L,n=400001,T=9.0)
    print("(1264) s=%.1f v=%.1f K=%.1f L=%.1f: middle %.9f%+.2ej | plus edge %.9f%+.2ej | minus edge %.9f%+.2ej"%(s,v,K,L,mid.real,mid.imag,top.real,top.imag,bot.real,bot.imag))
    worst=max(worst,abs(mid-top),abs(mid-bot))
print("(1264): worst difference between the three expressions %.2e"%worst)
