# refJ_B.py (referee J): direct free-field test of (1576), second line.
# Frame of (1575): Psi_Z = Z^{-3/2} e^{-aK - bL/Z} Ghat(p) T_ij(0) Omega.  Two massless partons, l_i = L-momenta,
# K = sum k_i^2/l_i.  Position amplitude: G Gaussian of width w (tail at the exterior test < e^{-100}).
# <Psi, A'(g) Psi> = sum_i  l_i g(y_i)   (A' = charge along v, total L).  g = smooth radial test on 1<|y|<2.
import math
a=1.0; b=1.0; w=0.05; gam=1/(2*w*w)
def g(r):
    if r<=1 or r>=2: return 0.0
    u=(r-1.0)
    return math.exp(4-1/(u*(1-u)))
def gl(n):
    xs=[];ws=[]
    for i in range(1,n+1):
        x=math.cos(math.pi*(i-0.25)/(n+0.5))
        for _ in range(100):
            p0,p1=1.0,x
            for k in range(2,n+1): p0,p1=p1,((2*k-1)*x*p1-(k-1)*p0)/k
            dp=n*(x*p1-p0)/(x*x-1); dx=p1/dp; x-=dx
            if abs(dx)<1e-15: break
        xs.append(x); ws.append(2/((1-x*x)*dp*dp))
    return xs,ws
X,W=gl(40)
def dens(kind,l1,l2,r2):
    """int d^2y2 |psi(y1,y2)|^2 at |y1|^2=r2 (parton 1 at y1)"""
    a1=l1/(4*a); a2=l2/(4*a); S=a1+a2+gam
    A=2*a2*(S-a2)/S; Cp=2*a1*gam/(a1+gam); sig2=1/(2*A)
    cu=gam/(a1+gam); dv=(a1+gam)/S; tu2=(a2/S)**2*sig2
    pref=(a1*a2/(math.pi*S))**2*(math.pi/A)*math.exp(-Cp*r2) if Cp*r2<700 else 0.0
    if pref==0.0: return 0.0
    m2=cu*cu*r2
    if kind=='T12':      # scalar field, k1_1 k2_2 + k1_2 k2_1
        poly=16*a1*a1*a2*a2*dv*dv*(m2*sig2+4*(a2/S)**2*sig2*sig2)
    elif kind=='trace':  # amplitude proportional to s
        A1=l1*l2/(4*a*a); A2=(l1+l2)/a
        E2=m2+2*sig2; E4=m2*m2+8*sig2*m2+8*sig2*sig2
        poly=A1*A1*E4-2*A1*A2*E2+A2*A2
    elif kind=='maxwell': # helicity (+,-) and (-,+): (l1/l2)k2+^2 , (l2/l1)k1+^2
        E4u=m2*m2+8*tu2*m2+8*tu2*tu2; E4v=dv**4*8*sig2*sig2
        poly=(l2/l1)**2*16*a1**4*E4u+(l1/l2)**2*16*a2**4*E4v
    elif kind=='dirac':  # endpoint power 1 : amplitude ~ sqrt(l1 l2) * (q_i q_j)/(l1 l2) type, |amp|^2 = x(1-x) weight times s^2 -> use s*sqrt(4x(1-x))
        A1=l1*l2/(4*a*a); A2=(l1+l2)/a
        E2=m2+2*sig2; E4=m2*m2+8*sig2*m2+8*sig2*sig2
        poly=(A1*A1*E4-2*A1*A2*E2+A2*A2)*4*l1*l2/(l1+l2)**2
    return pref*poly
def run(kind,Z):
    # integrate in t_i=log l_i ; soft parton 1 down to l1 ~ 1e-6
    lo1,hi1=math.log(1e-5),math.log(40*Z)
    lo2,hi2=math.log(1e-5),math.log(40*Z)
    n=260
    h1=(hi1-lo1)/n; h2=(hi2-lo2)/n
    ext=0.0; tot=0.0
    rs=[1.5+0.5*x for x in X]; wr=[0.5*q for q in W]; gr=[g(r)*2*math.pi*r*q for r,q in zip(rs,wr)]
    for i in range(n+1):
        l1=math.exp(lo1+i*h1)
        for j in range(n+1):
            l2=math.exp(lo2+j*h2)
            ex=2*b*(l1+l2)/Z
            if ex>80: continue
            wt=h1*h2*math.exp(-ex)
            # exterior
            a1=l1/(4*a); Cp=2*a1*gam/(a1+gam)
            if Cp<700:
                s=0.0
                for r,q in zip(rs,gr): s+=q*dens(kind,l1,l2,r*r)
                ext+=2*wt*l1*s      # both partons (symmetrised)
            # total norm: radial integral over y1 in scaled variable
            s=0.0; R=6/math.sqrt(Cp)
            for x,q in zip(X[::1],W[::1]):
                r=R*(x+1)/2; s+=q*R/2*2*math.pi*r*dens(kind,l1,l2,r*r)
            tot+=wt*s
    return ext/tot
if __name__=='__main__':
    for kind in ['T12','trace','dirac','maxwell']:
        prev=None
        for Z in [1e2,1e3,1e4,1e5]:
            v=run(kind,Z)
            sl='' if prev is None else ' local exponent %.4f'%(-math.log(v/prev)/math.log(10))
            print(kind,'Z=%.0e'%Z,'<A\'(g)>/norm = %.6e'%v,sl,flush=True)
            prev=v
