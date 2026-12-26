# Exact test of Lemma A.4 (and of every sign claimed in its proof) for the O(4) model on 4 sites x,y,z,w with bonds xz,xw,yz,yw,zw.
# x and y are integrated in closed form, the angle between z and w by Gauss-Legendre.
import math, random
def series(nu,v):   # I_nu(v)/(v/2)^nu
    s=0;t=1/math.gamma(nu+1);q=v*v/4;k=0
    while True:
        s+=t;k+=1;t*=q/(k*(k+nu))
        if t<1e-18*s:break
    return s
def F(v): return series(1,v)              # int e^{v.q} dq
def G(v): return 0.5*series(2,v)/series(1,v)   # mean of q = V*G(|V|)   (I2/I1)/v = (v/2)^2 s2/((v/2) s1)/v = s2/(2 s1)... 
# check: I2/I1/v = (v/2)*s2/s1/v = s2/(2 s1)
def gl(n):
    x=[];w=[]
    for i in range(n):
        z=math.cos(math.pi*(i+.75)/(n+.5))
        for _ in range(100):
            p0,p1=1.,0.
            for j in range(n): p0,p1=((2*j+1)*z*p0-j*p1)/(j+1),p0
            dp=n*(z*p0-p1)/(z*z-1);dz=p0/dp;z-=dz
            if abs(dz)<1e-15:break
        x.append(z);w.append(2/((1-z*z)*dp*dp))
    return x,w
X,Wt=gl(80)
def test(J):
    xz,xw,yz,yw,zw=J
    Z=0;acc=[0]*8
    for t,wt in zip(X,Wt):
        psi=(t+1)*math.pi/2;c=math.cos(psi)
        vx=math.sqrt(max(0,xz*xz+xw*xw+2*xz*xw*c));vy=math.sqrt(max(0,yz*yz+yw*yw+2*yz*yw*c))
        W=wt*math.sin(psi)**2*math.exp(zw*c)*F(vx)*F(vy);gx,gy=G(vx),G(vy)
        mxz=(xz+xw*c)*gx;mxw=(xw+xz*c)*gx;myz=(yz+yw*c)*gy;myw=(yw+yz*c)*gy
        mxy=(xz*yz+xw*yw+(xz*yw+xw*yz)*c)*gx*gy
        for i,v in enumerate((mxy*c,mxz*myw,mxw*myz,mxy,c,mxz,mxw,myz)): acc[i]+=W*v
        Z+=W
        acc_myw.append(W*myw)
    r=[a/Z for a in acc];Eyw=sum(acc_myw)/Z;acc_myw.clear()
    A,B,C,Exy,Ezw,Exz,Exw,Eyz=r
    s=(A+B+C)/24   # d1+d2+d3
    d1=(A-4*s)/12;d2=(B-4*s)/12;d3=(C-4*s)/12
    return d1,d2,d3,Exy/4,Ezw/4,Exz/4,Exw/4,Eyz/4,Eyw/4
acc_myw=[]
random.seed(7)
bad=0;mx=-9;mn=9;n=0;tight2=0
for trial in range(4000):
    s=10**random.uniform(-1.5,1.3)
    J=[s*random.random()*(random.random()<0.85) for _ in range(5)]
    d1,d2,d3,xy,zw,xz,xw,yz,yw=test(J)
    # three pairings: tensors d1<->(xy)(zw), d2<->(xz)(yw), d3<->(xw)(yz)
    for (e1,e2,e3,P,Qq,g) in ((d1,d2,d3,xy,zw,max(xz,xw,yz,yw)),(d2,d1,d3,xz,yw,max(xy,xw,yz,zw)),(d3,d1,d2,xw,yz,max(xy,xz,yw,zw))):
        n+=1
        same=e1+e2+e3-P*Qq;diff=e1-P*Qq;cov=4*same+12*diff
        eps=1e-12
        ok = e2>=-eps and e3>=-eps and e2<=g*g+eps and e3<=g*g+eps and same>=-eps and diff<=eps and abs(cov)<=24*g*g+eps
        if not ok: bad+=1;print("VIOLATION",J,e1,e2,e3,same,diff,g)
        if g>1e-6: mx=max(mx,cov/g/g);mn=min(mn,cov/g/g);tight2=max(tight2,-diff/g/g)
print("pairings tested",n,"violations",bad,"Cov/g^2 in [%.3f, %.3f]"%(mn,mx),"max(-C_diff/g^2)=%.3f"%tight2)
