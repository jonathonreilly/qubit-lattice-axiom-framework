# refJ_C3.py (referee J): random-momentum check of the kinematics of Experiment CCCXXIV: (2161)-(2167).
from math import sqrt, cos, sin, pi
import random
eta=(1,-1,-1,-1)
dot=lambda a,b: sum(e*x*y for e,x,y in zip(eta,a,b))
add=lambda *v: [sum(x) for x in zip(*v)]
mul=lambda c,a: [c*x for x in a]
n=[1,0,0,1]; nb=[1,0,0,-1]; e1=[0,1,0,0]; e2=[0,0,1,0]
def mom(s,b,w): A=(s+w[0]**2+w[1]**2)/b; return add(mul(A/2,n),mul(b/2,nb),mul(w[0],e1),mul(w[1],e2)),A
random.seed(4); err={k:0.0 for k in ('N,E frame','(2163) algebra','(2164)','h_l','n.l','(2166) out','(2166) in, as displayed (-m/t)','(2166) in, corrected (-m/h_l)','(2167)','leading 2166')}
for tr in range(400):
    so=random.uniform(.2,3); s=random.uniform(.05,3); b=random.uniform(.5,2); w=[random.gauss(0,1) for _ in range(2)]; r=[random.gauss(0,1) for _ in range(2)]
    u=random.uniform(30,300); D=s+r[0]**2+r[1]**2; a=D/u
    p,A=mom(so,b,w); pp,u1=mom(s,a,r); assert abs(u1-u)<1e-9*u
    k=add(p,mul(-1,pp)); be=b-a; t2=-dot(k,k)
    if be<=0 or t2<=0: continue
    t=sqrt(t2); N=add(mul(t/be,n),mul(1/t,k)); E=[add(e1,mul((w[0]-r[0])/be,n)),add(e2,mul((w[1]-r[1])/be,n))]
    err['N,E frame']=max(err['N,E frame'],abs(t2-(be*(u-A)+(w[0]-r[0])**2+(w[1]-r[1])**2))/t2,abs(dot(N,N)-1),abs(dot(N,k)),*[abs(dot(N,x)) for x in E],*[abs(dot(k,x)) for x in E],abs(dot(E[0],E[1])),abs(dot(E[0],E[0])+1))
    # a random symmetric conserved tensor (k.T=0): T = sum c x x^T with x orthogonal to k
    xs=[]
    for _ in range(5):
        v=[random.gauss(0,1) for _ in range(4)]; v=add(v,mul(-dot(v,k)/dot(k,k),k)); xs.append((random.gauss(0,1),v))
    T=lambda a_,b_: sum(c*dot(v,a_)*dot(v,b_) for c,v in xs); Th=sum(c*dot(v,v) for c,v in xs)
    M=12; mean=0
    for j in range(M):
        al=2*pi*j/M; l=add(N,mul(cos(al),E[0]),mul(sin(al),E[1])); mean+=T(l,l)/M
    lhs=-t2/be**2*T(n,n)+Th/3
    err['(2163) algebra']=max(err['(2163) algebra'],abs(lhs+2/3*mean)/(1+abs(lhs)+abs(mean)))
    # (2164) numerically
    f=lambda uu: (b-D/uu)*(uu-A)+(w[0]-r[0])**2+(w[1]-r[1])**2
    h=1e-4*u; err['(2164)']=max(err['(2164)'],abs((f(u+h)-f(u-h))/(2*h)-(be+a*(1-A/u))))
    avg=[0.0]*3; M=24; z2=0; mix=[0,0]
    for j in range(M):
        al=2*pi*j/M; ce,se=cos(al),sin(al); l=add(N,mul(ce,E[0]),mul(se,E[1])); ep=add(mul(-se,E[0]),mul(ce,E[1])); B1=mul(1/t,k)
        hl=dot(l,p); assert abs(hl-dot(l,pp))<1e-8*(1+abs(hl))
        Pe=((a*w[0]-b*r[0])*ce+(a*w[1]-b*r[1])*se)/be; Pp=((a*w[0]-b*r[0])*(-se)+(a*w[1]-b*r[1])*ce)/be
        err['h_l']=max(err['h_l'],abs(hl-(t*b/be+(so-s-t2)/(2*t)+Pe))/hl); err['n.l']=max(err['n.l'],abs(dot(n,l)-be/t))
        def coords(q,m,vec):   # coordinates of a rest vector in the l frame: Zl = m l/hl - q/m , Bi - (q.Bi) l/hl ; spatial metric = -dot
            Zl=add(mul(m/hl,l),mul(-1/m,q)); R1=add(B1,mul(-dot(q,B1)/hl,l)); R2=add(ep,mul(-dot(q,ep)/hl,l))
            return [-dot(vec,Zl),-dot(vec,R1),-dot(vec,R2)]
        mo=sqrt(so); m=sqrt(s)
        co=coords(p,mo,add(mul(mo/b,n),mul(-1/mo,p))); ci=coords(pp,m,add(mul(m/a,n),mul(-1/m,pp)))
        pred=[1-so*be/(b*t*hl)]+[-mo*(dot(n,B)-dot(p,B)*be/(t*hl))/b for B in (B1,ep)]
        err['(2166) out']=max(err['(2166) out'],*[abs(x-y) for x,y in zip(co,pred)])
        pin=[1-s*be/(a*t*hl),-m/t-m*be*Pe/(a*t*hl),m*be*Pp/(a*t*hl)]
        for key,first in (('(2166) in, as displayed (-m/t)',-m/t),('(2166) in, corrected (-m/h_l)',-m/hl)):
            d1=first-m*be*Pe/(a*t*hl)
            err[key]=max(err[key],abs(ci[0]-pin[0]),abs(ci[1]-d1),abs(ci[2]-pin[2]))
        pin[1]=-m/hl-m*be*Pe/(a*t*hl)
        # leading incoming coordinates and the averaged column
        rl=[1-2*s/D,2*m*(r[0]*ce+r[1]*se)/D,-2*m*(-r[0]*se+r[1]*ce)/D]
        err['leading 2166']=max(err['leading 2166'],max(abs(x-y) for x,y in zip(pin,rl))*t/ (1+abs(w[0])+abs(w[1])+abs(r[0])+abs(r[1])+mo+m)**2)
        z2+=(rl[0]**2-(rl[1]**2+rl[2]**2)/2)/M; mix[0]+=rl[0]*rl[1]/M; mix[1]+=rl[0]*rl[2]/M
    rr=r[0]**2+r[1]**2
    err['(2167)']=max(err['(2167)'],abs(z2-(1-6*s*rr/D**2)),abs(D*z2-(rr-5*s+6*s*s/D)),abs(mix[0]),abs(mix[1]))
for k_,v in err.items(): print('%-34s max deviation %.2e%s'%(k_,v,'   (bounded: error is O(1/t) as claimed)' if k_=='leading 2166' else ''))
print('numerical factor 2 pi (-4)/(3 (2pi)^3) /4 /2 = %.10f ; -1/(6 (2 pi)^2) = %.10f'%(2*pi*(-4)/(3*(2*pi)**3)/8,-1/(6*(2*pi)**2)))
