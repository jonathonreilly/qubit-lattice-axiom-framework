# class functions on SU(2) (one link, gauge = Ad). metric d theta^2 + ..., U ~ exp(theta T_3), theta in (0,2 pi), Haar = (1/pi) sin^2(theta/2) d theta
# |Hess f|^2 = f''^2 + 2 (1/2 cot(theta/2) f')^2 ,  Ric = 1/2 ,  Hess(u)(grad f,grad f)=u'' f'^2
import math
NM=34; M=400
th=[(i+.5)*2*math.pi/M for i in range(M)]; w=[(1/math.pi)*math.sin(t/2)**2*2*math.pi/M for t in th]
chi=[[math.sin(n*t/2)/math.sin(t/2) for t in th] for n in range(1,NM+1)]; cas=[((n*n-1)/4.0) for n in range(1,NM+1)]
def mult(F): return [[sum(w[i]*F[i]*chi[a][i]*chi[b][i] for i in range(M)) for b in range(NM)] for a in range(NM)]
def jac(A):
    n=len(A); A=[r[:] for r in A]; V=[[1.0*(i==j) for j in range(n)] for i in range(n)]
    for sweep in range(60):
        off=sum(A[i][j]**2 for i in range(n) for j in range(i))
        if off<1e-26: break
        for p in range(n):
            for q in range(p+1,n):
                if abs(A[p][q])<1e-300: continue
                z=(A[q][q]-A[p][p])/(2*A[p][q]); t=(1 if z>=0 else -1)/(abs(z)+math.sqrt(z*z+1)); c=1/math.sqrt(t*t+1); s=t*c
                for k in range(n): a,b=A[k][p],A[k][q]; A[k][p],A[k][q]=c*a-s*b,s*a+c*b
                for k in range(n): a,b=A[p][k],A[q][k]; A[p][k],A[q][k]=c*a-s*b,s*a+c*b
                for k in range(n): a,b=V[k][p],V[k][q]; V[k][p],V[k][q]=c*a-s*b,s*a+c*b
    return [A[i][i] for i in range(n)],V
def ev(co): # F, F', F'' on the grid from character coefficients
    out=([],[],[])
    for t in th:
        s=math.sin(t/2); c=math.cos(t/2); u=du=ddu=0.0
        for n,a in enumerate(co,1):
            if a==0: continue
            sn,cn=math.sin(n*t/2),math.cos(n*t/2); u+=a*sn; du+=a*cn*n/2; ddu-=a*sn*n*n/4
        # F=u/s : F' = (u' - F s')/s ; F''=(u''-2F's'-F s'')/s
        F=u/s; F1=(du-F*c/2)/s; F2=(ddu-2*F1*c/2+F*s/4)/s
        out[0].append(F); out[1].append(F1); out[2].append(F2)
    return out
def quot(A,B): # f=A/B with derivatives
    f=[a/b for a,b in zip(A[0],B[0])]; f1=[(a1-x*b1)/b for a1,x,b1,b in zip(A[1],f,B[1],B[0])]; f2=[(a2-2*y*b1-x*b2)/b for a2,y,b1,x,b2,b in zip(A[2],f1,B[1],f,B[2],B[0])]
    return f,f1,f2
def loghess(B): return [b2/b-(b1/b)**2 for b,b1,b2 in zip(*B)]
def gl(n):
    xs=[];ws=[]
    for i in range(n):
        x=math.cos(math.pi*(i+.75)/(n+.5))
        for _ in range(100):
            p0,p1=1.0,x
            for k in range(2,n+1): p0,p1=p1,((2*k-1)*x*p1-(k-1)*p0)/k
            dp=n*(x*p1-p0)/(x*x-1); dx=p1/dp; x-=dx
            if abs(dx)<1e-15: break
        xs.append((1-x)/2); ws.append(1/((1-x*x)*dp*dp))
    return xs,ws
print("Theorem 1, identity (1), H=(s/2)(-Lap)+tV, V=1-cos(theta/2)+0.3(1-chi_1/3)")
for g2 in (4.0,1.5,0.6):
    s_,t_=g2,4/g2; V=[1-math.cos(x/2)+0.3*(1-(1+2*math.cos(x))/3) for x in th]; A=mult([t_*v for v in V])
    for i in range(NM): A[i][i]+=s_/2*cas[i]
    e,Q=jac(A); o=sorted(range(NM),key=lambda i:e[i]); k=o[0]; c0=[Q[a][k] for a in range(NM)]; sg=1 if c0[0]>0 else -1; Om=ev([sg*x for x in c0])
    for lev in (1,2):
        k=o[lev]; f,f1,f2=quot(ev([Q[a][k] for a in range(NM)]),Om); lam=2/s_*(e[o[lev]]-e[o[0]]); lh=loghess(Om); mu=[a*a*b for a,b in zip(Om[0],w)]
        L1=sum(2*h*y*y*m for h,y,m in zip(lh,f1,mu)); He=sum((z*z+.5*(y/math.tan(x/2))**2+.5*y*y)*m for z,y,x,m in zip(f2,f1,th,mu)); F=sum(y*y*m for y,m in zip(f1,mu)); GG=sum(x*x*m for x,m in zip(f,mu))
        print("  g0^2=%.1f level %d lambda=%.6f  LHS %.9f RHS %.9f  | F/G=%.6f"%(g2,lev,lam,L1,He-lam*F,F/GG))
print("Theorem 2T")
xs,wsg=gl(24)
for g2,kap in ((0.5,2.0),(1.0,4.0),(2.0,1.0),(0.2,6.0)):
    tau=g2/2; W=[kap*(1-math.cos(x/2))+0.4*math.cos(x) for x in th]; E=mult([math.exp(-x/2) for x in W]); K=[math.exp(-tau*c) for c in cas]
    T=[[sum(E[a][n]*K[n]*E[n][b] for n in range(NM)) for b in range(NM)] for a in range(NM)]
    e,Q=jac(T); o=sorted(range(NM),key=lambda i:-e[i]); Lam=e[o[0]]; phi=[Q[a][o[0]] for a in range(NM)]; sg=1 if phi[0]>0 else -1; phi=[sg*x for x in phi]
    ex1=[Q[a][o[1]] for a in range(NM)]; aE=-math.log(e[o[1]]/Lam)
    Psi=[sum(E[a][b]*phi[b] for b in range(NM)) for a in range(NM)]; Pf=[sum(E[a][b]*ex1[b] for b in range(NM)) for a in range(NM)]
    Ph=ev(phi); f0=quot(ev(ex1),Ph); F0=sum(y*y*p*p*m for y,p,m in zip(f0[1],Ph[0],w)); G0=sum(y*y*p*p*m for y,p,m in zip(f0[0],Ph[0],w))
    def at(sig):
        Ps=ev([a*math.exp(-sig*c) for a,c in zip(Psi,cas)]); Pt=ev([a*math.exp(-(tau-sig)*c) for a,c in zip(Psi,cas)]); fs=quot(ev([a*math.exp(-sig*c) for a,c in zip(Pf,cas)]),Ps)
        nu=[a*b*m/Lam for a,b,m in zip(Ps[0],Pt[0],w)]; lh=loghess(Ps)
        A=sum(2*h*y*y*n for h,y,n in zip(lh,fs[1],nu)); B=sum((z*z+.5*(y/math.tan(x/2))**2+.5*y*y)*n for z,y,x,n in zip(fs[2],fs[1],th,nu))
        F=sum(y*y*n for y,n in zip(fs[1],nu)); G=sum(y*y*n for y,n in zip(fs[0],nu)); return A,B,F,G,sum(nu),fs
    I=[0,0,0]
    for x,wt in zip(xs,wsg):
        A,B,F,G,mass,_=at(x*tau); I[0]+=wt*tau*A; I[1]+=wt*tau*B; I[2]+=wt*tau*F/G
    a0,a1=at(0.0),at(tau)
    end=max(abs(p-math.exp(-aE)*q) for p,q,x in zip(a1[5][0],f0[0],th))
    print("  g0^2=%.1f aE=%.6f  LHS %.9f  RHS %.9f | mass(0,mid,tau)=%.9f %.9f %.9f | max|f_tau-e^{-aE}f|=%.1e"%(g2,aE,I[0],I[1]-.5*(1-math.exp(-2*aE))*F0,a0[4],at(tau/2)[4],a1[4],end))
    print("       F(tau)/F(0)=%.9f e^{-2aE}=%.9f |  int F/G dsig = %.9f = aE?  | F/G at 0, tau/2, tau: %.5f %.5f %.5f ; 2aE/g0^2=%.5f"%(a1[2]/a0[2],math.exp(-2*aE),I[2],a0[2]/a0[3],at(tau/2)[2]/at(tau/2)[3],a1[2]/a1[3],2*aE/g2))
