#!/usr/bin/env python3
"""Test 5: Monte Carlo of R(h,h) = -(d^2/dt^2) Z_Q(e^{t f J3} omega)/Z_Q = -<H2(hJ3,hJ3)> - <X(hJ3)^2>
 for the cell Q={0..s}^2 with prescribed boundary values omega.
 O(3): log w = beta s.s' ; RP2: log w = beta (s.s')^2 (exact Gibbs sampling with a Gaussian auxiliary field per edge).
 f(z) = smooth step in z_0 with values 0..1, constant for z_0<1/10, >9/10.
 usage: t5_mc.py model beta s sweeps"""
import math, random, sys, time
model=sys.argv[1]; beta=float(sys.argv[2]); s=int(sys.argv[3]); sweeps=int(sys.argv[4]); seed=int(sys.argv[5]) if len(sys.argv)>5 else 1
types=sys.argv[6].split(",") if len(sys.argv)>6 else ["const","iid","spiral0","spiral1","mix"]
rng=random.Random(seed); rnd=rng.random; gs=rng.gauss
def st(x):
    if x<=0: return 0.0
    if x>=1: return 1.0
    return x*x*x*(10-15*x+6*x*x)
f=lambda z0: st((z0-0.1)/0.8)
h0=[f((a+1)/s)-f(a/s) for a in range(s)]          # h on the edge (a,b)->(a+1,b); h=0 on direction-1 edges
nh=sum(h0[a]**2 for a in range(s))*(s-1)           # |h|^2 over E_Q (b=1..s-1)
def runit():
    z=2*rnd()-1; p=2*math.pi*rnd(); r=math.sqrt(1-z*z); return [r*math.cos(p),r*math.sin(p),z]
def boundary(tp):
    om={}
    for a in range(s+1):
        for b in range(s+1):
            if a in (0,s) or b in (0,s):
                if tp=="const": v=[1.0,0.0,0.0]
                elif tp=="iid": v=runit()
                elif tp=="spiral0": t=2*math.pi*a/s; v=[math.cos(t),math.sin(t),0.0]
                elif tp=="spiral1": t=2*math.pi*b/s; v=[math.cos(t),0.0,math.sin(t)]
                elif tp=="mix": v=[1.0,0.0,0.0] if a in(0,s) else runit()
                om[(a,b)]=v
    return om
W=s+1
def simulate(tp):
    om=boundary(tp)
    S=[None]*(W*W)
    for a in range(W):
        for b in range(W):
            S[a*W+b]=list(om[(a,b)]) if (a,b) in om else runit()
    ints=[a*W+b for a in range(1,s) for b in range(1,s)]
    # edges of E_Q by index of lower end : dir0 (i,i+W) for b=1..s-1,a=0..s-1 ; dir1 (i,i+1) a=1..s-1,b=0..s-1
    K0=[beta]*(W*W); K1=[beta]*(W*W)
    e0=[a*W+b for a in range(0,s) for b in range(1,s)]; e1=[a*W+b for a in range(1,s) for b in range(0,s)]
    hh=[h0[i//W] for i in e0]
    rp=(model=="RP2"); sq=math.sqrt(2*beta) if rp else 0
    exp,log,sqrt,cos,sin,pi2=math.exp,math.log,math.sqrt,math.cos,math.sin,2*math.pi
    X1=[];X2=[]
    therm=sweeps//10
    for sw in range(sweeps+therm):
        if rp:
            for i in e0:
                u=S[i];v=S[i+W]; K0[i]=sq*(sq*(u[0]*v[0]+u[1]*v[1]+u[2]*v[2])+gs(0,1))
            for i in e1:
                u=S[i];v=S[i+1]; K1[i]=sq*(sq*(u[0]*v[0]+u[1]*v[1]+u[2]*v[2])+gs(0,1))
        for i in ints:
            k1,k2,k3,k4=K0[i-W],K0[i],K1[i-1],K1[i]; p,q,r,t=S[i-W],S[i+W],S[i-1],S[i+1]
            bx=k1*p[0]+k2*q[0]+k3*r[0]+k4*t[0]; by=k1*p[1]+k2*q[1]+k3*r[1]+k4*t[1]; bz=k1*p[2]+k2*q[2]+k3*r[2]+k4*t[2]
            B=sqrt(bx*bx+by*by+bz*bz)
            if B<1e-9: S[i]=runit(); continue
            u=rnd(); c=1+log(u+(1-u)*exp(-2*B))/B
            if c<-1: c=-1.0
            nx,ny,nz=bx/B,by/B,bz/B; sn=sqrt(max(0.0,1-c*c)); ph=pi2*rnd(); cp=sn*cos(ph); sp=sn*sin(ph)
            # orthonormal frame
            if abs(nz)<0.9: d=sqrt(nx*nx+ny*ny); ax,ay,az=-ny/d,nx/d,0.0
            else: d=sqrt(ny*ny+nz*nz); ax,ay,az=0.0,-nz/d,ny/d
            wx=ny*az-nz*ay; wy=nz*ax-nx*az; wz=nx*ay-ny*ax
            S[i]=[c*nx+cp*ax+sp*wx,c*ny+cp*ay+sp*wy,c*nz+cp*az+sp*wz]
        if sw>=therm:
            X=0.0;H2=0.0
            for i,h in zip(e0,hh):
                if h:
                    u=S[i];v=S[i+W]
                    g1=u[1]*v[0]-u[0]*v[1]; g2=-(u[0]*v[0]+u[1]*v[1])
                    if rp:
                        F1=2*beta*(u[0]*v[0]+u[1]*v[1]+u[2]*v[2]); X+=h*F1*g1; H2+=h*h*(F1*g2+2*beta*g1*g1)
                    else: X+=h*beta*g1; H2+=h*h*beta*g2
            X1.append(X); X2.append(-H2-X*X)
    n=len(X1); nbk=20; L=n//nbk
    def st_(a):
        m=sum(a)/n; bl=[sum(a[k*L:(k+1)*L])/L for k in range(nbk)]; mb=sum(bl)/nbk
        return m,math.sqrt(sum((x-mb)**2 for x in bl)/nbk/(nbk-1))
    return st_(X1),st_(X2)
t0=time.time()
b=beta if model=="O3" else 2*beta
for tp in types:
    (v,dv),(R,dR)=simulate(tp)
    print("%s beta=%.2f s=%2d %-8s drift v=%+.4f(%.4f)  R(h,h)=%+.4f(%.4f)  R/(beta_eff|h|^2)=%+.4f(%.4f)   %.0fs"%(model,beta,s,tp,v,dv,R,dR,R/(b*nh),dR/(b*nh),time.time()-t0)); sys.stdout.flush()
