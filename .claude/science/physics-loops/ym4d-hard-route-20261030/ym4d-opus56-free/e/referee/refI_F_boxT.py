# refI test F: the tensor T^(c) = T + c Box T in FREE MAXWELL theory (where T satisfies every hypothesis).
#  1. a^(c)=(1-c Lap_y) a is negative somewhere for every c != 0 : explicit one-photon states.
#  2. the detector run with the probe T^(c)_12 (exact kinematics) stays >=0 but measures int g^2 a (the ray integral of T),
#     weighted by (1+c(pz+q_T^2))^2 : it never sees a^(c).  So the argument cannot be used for T^(c), and it breaks at the
#     normalisation (909)/(1111) of the target, as it must.
# One-photon states, K fixed at K0 (all formulas are diagonal in K up to the measure), gaussian transverse packet.
# Standard library only. Run: python3 -I refI_F_boxT.py
import math, cmath
def leg(n,a,b):
    X=[];W=[]
    for i in range(n):
        x=math.cos(math.pi*(i+.75)/(n+.5))
        for _ in range(60):
            p0,p1=1.0,x
            for k in range(2,n+1): p0,p1=p1,((2*k-1)*x*p1-(k-1)*p0)/k
            dp=n*(x*p1-p0)/(x*x-1); dx=p1/dp; x-=dx
            if abs(dx)<1e-15: break
        X.append(.5*(a+b)+.5*(b-a)*x); W.append((b-a)/((1-x*x)*dp*dp))
    return X,W
def h(q):
    if q<=1 or q>=2: return 0.0
    y=2*q-3; return math.exp(-1/(1-y*y))
QX,QW=leg(48,1,2)
# transverse state psi(k_T)=exp(-k^2/2) (so a(y) ~ exp(-y^2)), g(y)=exp(-(y-y0)^2/(2 s^2)) : both real gaussians in y
s=0.5
def ga(y0,c):  # int g^2 a and int g^2 (1-c Lap) a ; a=exp(-y^2)/pi, g^2=exp(-(y-y0)^2/s^2)
    n=161; H=0.05; A=B=0
    for i in range(n):
        for j in range(n):
            x=(i-n//2)*H; y=(j-n//2)*H; r2=x*x+y*y; a=math.exp(-r2)/math.pi
            g2=math.exp(-((x-y0)**2+y*y)/s**2); A+=g2*a; B+=g2*a*(1-c*(4*r2-4))
    return A*H*H,B*H*H
# detector at finite Q, helicity average: amplitude (exact, light-front gauge) for the frame-averaged shear:
#   sum over final pol and frame average of |T_12|^2 for K'->K', computed from field strengths
def F(k,e):
    g=(-1,1,1,1); kl=[g[m]*k[m] for m in range(4)]; el=[g[m]*e[m] for m in range(4)]
    return [[kl[m]*el[n]-kl[n]*el[m] for n in range(4)] for m in range(4)]
def mom(K,x,y):
    L=(x*x+y*y)/K; return ((K+L)/2,x,y,(L-K)/2)
def pol(k,a):
    K=k[0]-k[3]; c=k[1+a]/K; return (c,1.0 if a==0 else 0.0,1.0 if a==1 else 0.0,c)
def T(k,a,kp,b,fr):
    A=F(k,pol(k,a)); B=F(kp,pol(kp,b)); g=(-1,1,1,1)
    if fr==0: return sum(g[c]*(B[1][c]*A[2][c]+B[2][c]*A[1][c]) for c in range(4))
    return sum(g[c]*(B[1][c]*A[1][c]-B[2][c]*A[2][c]) for c in range(4))
def detector(Q,K,y0,c,n=16,N2=16):
    KX,KW=leg(n,-3.6,3.6); PX,PW=leg(N2,-6.5,6.5); tot=0

    LX,LW=leg(20,0.8,2.4)
    for lam,wl in zip(LX,LW):
        Lp=lam*Q*Q/K
        for px,wx in zip(PX,PW):
            for py,wy in zip(PX,PW):
                Kp=(px*px+py*py)/Lp
                if Kp>=K: continue
                kp=mom(Kp,px,py); amp=[[0,0],[0,0]]
                for x,w1 in zip(KX,KW):
                    for y,w2 in zip(KX,KW):
                        L=(x*x+y*y)/K; z=Lp-L; p=K-Kp
                        hh=h(p*z/Q**2)
                        if hh==0: continue
                        qx,qy=px-x,py-y
                        gh=2*math.pi*s*s*math.exp(-.5*s*s*(qx*qx+qy*qy))*cmath.exp(-1j*qx*y0)
                        fac=1+c*(p*z+qx*qx+qy*qy)
                        k=mom(K,x,y); W=w1*w2*gh*hh/z*fac*math.exp(-(x*x+y*y)/2)/(2*math.pi)/math.sqrt(math.pi)
                        for b in (0,1):
                            for fr in (0,1): amp[b][fr]+=W*T(k,0,kp,b,fr)
                tot+=wl*Q*Q/K*wx*wy/(2*Lp)*sum(.5*abs(amp[b][f])**2 for b in (0,1) for f in (0,1))
    # normalise so that the c=0 limit is (1/8) int h^2 dq/q * int g^2 a (common factors dropped)
    return tot/(K*K)/( (2*math.pi)**2 )
print("F1: a=exp(-y^2)/pi (one photon in Maxwell). a^(c)(y)=(1-c Lap)a")
for c in (-1.0,-0.3,0.3,1.0):
    vals=[(1-c*(4*r*r-4))*math.exp(-r*r)/math.pi for r in [0.02*i for i in range(200)]]
    print("   c=% .1f  min over y of a^(c) = % .5f   total (unchanged) = %.6f"%(c,min(vals),2*math.pi*sum(0.02*(0.02*i)*vals[i] for i in range(200))))
I0=sum(w*h(q)**2/q for q,w in zip(QX,QW)); I1=sum(w*h(q)**2 for q,w in zip(QX,QW)); I2=sum(w*h(q)**2*q for q,w in zip(QX,QW))
print("F2: detector with probe T^(c)_12, target = one photon, K=1; columns: Q, detector, prediction (1/8)int h^2(1+cQ^2q)^2dq/q * int g^2 a, ratio")
for c,y0 in ((0.0,0.0),(-1.0,0.0),(1.0,1.8)):
    A,B=ga(y0,c)
    print("   c=% .1f y0=%.1f : int g^2 a = %.6f    int g^2 a^(c) = % .6f"%(c,y0,A,B))
    for Q in (6.0,12.0,24.0):
        D=detector(Q,1.0,y0,c); P=(I0+2*c*Q**2*I1+c*c*Q**4*I2)/8*A
        print("      Q=%5.1f  %.6e  %.6e  ratio %.4f"%(Q,D,P,D/P))
