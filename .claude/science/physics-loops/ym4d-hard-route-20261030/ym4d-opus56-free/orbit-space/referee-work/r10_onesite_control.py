import sys, math
sys.path.insert(0,'~/ym4d-runs/field-2652/referee-work')
import r6_onesite as S
from decimal import Decimal as De
dec=lambda f: De(f.numerator)/De(f.denominator)
def poly(B,x):
    R={}
    for n,P in enumerate(B):
        for k,c in P.items(): R[k]=R.get(k,De(0))+dec(c)*x[n]
    return R
def ev(P,y): return sum((c*y[0]**k[0]*y[1]**k[1]*y[2]**k[2] for k,c in P.items()),De(0))
Gd={k:{m:dec(c) for m,c in v.items()} for k,v in S.G.items()}
def g(i,j): return Gd.get((min(i,j),max(i,j)),{})
def lap(P):
    R={}
    for i in range(3):
        F={}
        for j in range(3):
            for m,c in S.pmul(g(i,j),S.der(P,j)).items(): F[m]=F.get(m,0)+c
        for m,c in S.der(F,i).items(): R[m]=R.get(m,0)+c
    return R
Be=S.basis(18,"even"); Me=S.mats(Be); Bo=S.basis(17,"odd"); Mo=S.mats(Bo); Vp={k:dec(c) for k,c in S.Vp.items()}
def gl(n):
    xs=[];ws=[]
    for i in range(n):
        x=math.cos(math.pi*(i+.75)/(n+.5))
        for _ in range(100):
            p0,p1=1.0,x
            for k in range(2,n+1): p0,p1=p1,((2*k-1)*x*p1-(k-1)*p0)/k
            dp=n*(x*p1-p0)/(x*x-1); dx=p1/dp; x-=dx
            if abs(dx)<1e-15: break
        xs.append(x); ws.append(1/((1-x*x)*dp*dp))   # weights for dz/2 on [-1,1]
    return xs,ws
zx,zw=gl(24); Na=40; al=[(i+.5)*math.pi/Na for i in range(Na)]
for g2 in (1.5,1.0,0.7):
    s=De(repr(g2)); e0,x,_=S.low(*Me,g2,0.0); e1,xo,_=S.low(*Mo,g2,0.0); O=poly(Be,x); P=poly(Bo,xo); LO=lap(O); lam=float(2*(e1-e0)/s)
    res=[]
    for th in (0.0,math.pi/2,0.75*math.pi,math.pi):
        c=De(repr(math.cos(th/2))); y=(c,De(1),c); o=ev(O,y); res.append(float((-s/2*ev(LO,y)+4/s*ev(Vp,y)*o-e0*o)/(o*e0)))
    # averages for f = psi_odd/Omega
    fl=lambda Q:{k:float(c) for k,c in Q.items() if c!=0}
    pols=[O]+[S.der(O,i) for i in range(3)]+[S.der(S.der(O,i),j) for i in range(3) for j in range(i,3)]; pols2=[P]+[S.der(P,i) for i in range(3)]+[S.der(S.der(P,i),j) for i in range(3) for j in range(i,3)]
    pols=[list(fl(p).items()) for p in pols]; pols2=[list(fl(p).items()) for p in pols2]; idx={}; n=4
    for i in range(3):
        for j in range(i,3): idx[(i,j)]=idx[(j,i)]=n; n+=1
    I=[0.0]*4
    for ia,A in enumerate(al):
        for B in al[ia:]:
            pass
    for A in al:
        for B in al:
            sa,sb=math.sin(A),math.sin(B); w0=(2/math.pi*math.pi/Na)**2*sa*sa*sb*sb
            for z,wz in zip(zx,zw):
                a,b=math.cos(A),math.cos(B); c=a*b-sa*sb*z; pw=[[1.0],[1.0],[1.0]]
                for t,v in zip(pw,(a,b,c)):
                    for _ in range(18): t.append(t[-1]*v)
                E=lambda L: sum(cc*pw[0][k[0]]*pw[1][k[1]]*pw[2][k[2]] for k,cc in L)
                o=[E(p) for p in pols]; q=[E(p) for p in pols2]; Om=o[0]; f=q[0]/Om; R=range(3)
                h1=[o[1+i]/Om for i in R]; h2=[[o[idx[(i,j)]]/Om-h1[i]*h1[j] for j in R] for i in R]
                f1=[(q[1+i]-f*o[1+i])/Om for i in R]; f2=[[(q[idx[(i,j)]]-f1[i]*o[1+j]-f1[j]*o[1+i]-f*o[idx[(i,j)]])/Om for j in R] for i in R]
                G=[[(1-a*a)/4,0,(b-a*c)/4],[0,(1-b*b)/4,(a-b*c)/4],[(b-a*c)/4,(a-b*c)/4,(1-c*c)/2]]
                dG=[[[-a/2,0,-c/4],[0,0,.25],[-c/4,.25,0]],[[0,0,.25],[0,-b/2,-c/4],[.25,-c/4,0]],[[0,0,-a/4],[0,0,-b/4],[-a/4,-b/4,-c]]]
                Gf=[sum(G[i][j]*f1[j] for j in R) for i in R]; Gh=[sum(G[i][j]*h1[j] for j in R) for i in R]; ff=sum(Gf[i]*f1[i] for i in R)
                dfh=[sum(dG[k][i][j]*f1[i]*h1[j] for i in R for j in R)+sum(f2[i][k]*Gh[i]+h2[i][k]*Gf[i] for i in R) for k in R]
                dff=[sum(dG[k][i][j]*f1[i]*f1[j] for i in R for j in R)+2*sum(f2[i][k]*Gf[i] for i in R) for k in R]
                H=sum(Gf[k]*dfh[k]-.5*Gh[k]*dff[k] for k in R); w=w0*wz*Om*Om; I[0]+=w; I[1]+=w*f*f; I[2]+=w*ff; I[3]+=w*2*H
    print("g0^2=%.1f relative residual of H Om=E0 Om on the flat circle:"%g2,["%.1e"%r for r in res]," lambda=%.5f, E|grad f|^2/E f^2=%.5f, 2E Hess log Om(grad f,grad f)/E|grad f|^2=%.4f => E[|Hess f|^2+|grad f|^2/2]/E|grad f|^2=%.4f (k_2=0.625)"%(lam,I[2]/I[1],I[3]/I[2],lam+I[3]/I[2]),flush=True)
