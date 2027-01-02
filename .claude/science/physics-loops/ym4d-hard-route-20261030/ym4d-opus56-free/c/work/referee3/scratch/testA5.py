# Numerical check of Proposition A.5 (ii)-(vi) with an explicit Theta, chi on the full annulus D_N
import math,cmath,time,sys
def bump(s): return math.exp(-1.0/s) if s>0 else 0.0
def step(s): # smooth 0 for s<=0, 1 for s>=1
    a=bump(s);b=bump(1-s); return a/(a+b)
def dstep(s,h=1e-6): return (step(s+h)-step(s-h))/(2*h)
# 1D profile psi(s)=1 for |s|<=a, 0 for |s|>=b
def prof(s,a,b): return 1-step((abs(s)-a)/(b-a))
def dprof(s,a,b):
    return -(1 if s>0 else -1)*dstep((abs(s)-a)/(b-a))/(b-a)
A1,B1=1.15,1.85
def Theta(z1,z2): return prof(z1,A1,B1)*prof(z2,A1,B1)
def g(m,z1,z2):
    return dprof(z1,A1,B1)*prof(z2,A1,B1) if m==1 else prof(z1,A1,B1)*dprof(z2,A1,B1)
# chi = 1 on supp g_m: supp g subset {A1<=|z|<=B1}
def chi(z1,z2): return prof(z1,B1,1.95)*prof(z2,B1,1.95)*(1-prof(z1,1.05,A1)*prof(z2,1.05,A1))
def phi(m,s,z1,z2): return 0.5*(chi(z1,z2)+s*g(m,z1,z2))
def run(N):
    lam=0.0
    for p1 in range(1,N+1):
        for p2 in range(-N,N+1):
            r=max(p1,abs(p2)); lam+=N*r**-3*math.sin(2*math.pi*p1/(16*N))
    D=[(a,b) for a in range(-2*N,2*N+1) for b in range(-2*N,2*N+1) if N<=max(abs(a),abs(b))<=2*N]
    Ds=set(D)
    hh=0;ht=0;d1=0;dm=0
    ph={}
    for m in (1,2):
        for s in (1,-1):
            ph[(m,s)]={x:phi(m,s,x[0]/N,x[1]/N) for x in D}
    # sanity: chi=1 on the support of g
    bad=max(abs(ph[(m,1)][x]**2-ph[(m,-1)][x]**2-g(m,x[0]/N,x[1]/N)) for m in (1,2) for x in D)
    lay=max(abs(ph[(m,s)][x]) for m in (1,2) for s in (1,-1) for x in D if max(abs(x[0]),abs(x[1])) in (N,2*N))
    nE=0
    for x in D:
        for j in (1,2):
            y=(x[0]+(j==1),x[1]+(j==2))
            if y not in Ds: continue
            nE+=1
            h=Theta(y[0]/N,y[1]/N)-Theta(x[0]/N,x[1]/N)
            t=(ph[(j,1)][x]*ph[(j,1)][y]-ph[(j,-1)][x]*ph[(j,-1)][y])/N
            hh+=h*h;ht+=t*t;d1+=abs(h-t);dm=max(dm,abs(h-t))
    print("N=%d lambda/logN=%.3f (>=0.5)  phi+^2-phi-^2-g:%.1e phi on layers:%.1e |h|^2=%.3f |ht|^2=%.3f N*|h-ht|_1=%.2f N^3 max|h-ht|=%.2f"%(N,lam/math.log(N),bad,lay,hh,ht,N*d1,N**3*dm))
    return D,Ds,ph,lam
def Tnorm(N,D,Ds,ph):
    # ||T||^2 = sum_{i,j} |<u_i,u_j>|^2, u_i(x,x+e_j)=a_p e^{ik.x}(phi(y)e^{ik_j}-phi(x))
    groups=[]
    for m in (1,2):
        for s in (1,-1):
            ps=[(a,b) for a in range(-N,N+1) for b in range(-N,N+1) if (a,b)!=(0,0) and s*(a if m==1 else b)>0]
            groups.append(((m,s),ps))
    K=2*math.pi/(16*N)
    tot=0.0; cross=0.0; U2=0
    nrm=[];sup=[]
    # Fourier tables for each pair of groups, each direction j: F1=phi_a(y)phi_b(y), F2=phi_a(x)phi_b(x), F3=phi_a(y)phi_b(x),F4=phi_a(x)phi_b(y)
    rng=range(-2*N,2*N+1)
    def ft(tab):
        # tab dict x->real ; returns F[q1][q2]=sum tab e^{i K q.x}, q in [-2N,2N]^2 ; separable
        rows={}
        for (a,b),v in tab.items():
            if v!=0: rows.setdefault(a,[]).append((b,v))
        half={}
        for a,l in rows.items():
            half[a]=[sum(v*cmath.exp(1j*K*q*b) for b,v in l) for q in rng]
        return [[sum(half[a][q2]*cmath.exp(1j*K*q1*a) for a in half) for q2 in range(4*N+1)] for q1 in rng]
    mins=0.0
    allf=[]
    for gi,(ga,pa) in enumerate(groups):
        for gj,(gb,pb) in enumerate(groups):
            if gj<gi: continue
            FT={}
            for j in (1,2):
                t1={};t2={};t3={};t4={}
                for x in D:
                    y=(x[0]+(j==1),x[1]+(j==2))
                    if y not in Ds: continue
                    ax,ay,bx,by=ph[ga][x],ph[ga][y],ph[gb][x],ph[gb][y]
                    t1[x]=ay*by;t2[x]=ax*bx;t3[x]=ay*bx;t4[x]=ax*by
                FT[j]=[ft(t) for t in (t1,t2,t3,t4)]
            s=0.0
            for p in pa:
                ap=max(abs(p[0]),abs(p[1]))**-1.5
                for q in pb:
                    aq=max(abs(q[0]),abs(q[1]))**-1.5
                    d1=p[0]-q[0]+2*N; d2=p[1]-q[1]+2*N
                    v=0j
                    for j in (1,2):
                        F=FT[j]
                        ep=cmath.exp(1j*K*p[j-1]); eq=cmath.exp(-1j*K*q[j-1])
                        v+=F[0][d1][d2]*ep*eq+F[1][d1][d2]-F[2][d1][d2]*ep-F[3][d1][d2]*eq
                    v*=ap*aq
                    s+=abs(v)**2
                    if gi==gj and p==q: allf.append((max(abs(p[0]),abs(p[1])),v.real,(ap*max(abs(z) for z in ph[ga].values()))**2))
            tot+=s*(1 if gi==gj else 2)
    allf.sort()
    ms=0.0
    for (r,n1,s1) in allf:
        for (r2,n2,s2) in allf: ms+=min(s1*n2,s2*n1)
    return tot,ms,max(n1*r for r,n1,s1 in allf)
for N in (2,4,8,16,32,64):
    D,Ds,ph,lam=run(N)
    if N<=8:
        t=time.time()
        T2,ms,mx=Tnorm(N,D,Ds,ph)
        print("     |T|^2=%.2f  |T|^2/(1+logN)=%.2f  sum of minima/(1+logN)=%.2f  max |p| |df_p|^2=%.2f ; (T2)/lambda^2=%.2f mins/lambda^2=%.2f time %.1f"%(T2,T2/(1+math.log(N)),ms/(1+math.log(N)),mx,T2/lam**2,ms/lam**2,time.time()-t))
