# checks of (B.2) and (B.3): the profiles, the homotopy trick, and membership of Phi_{a'} Phi_a^{-1} in P
import math, random
def bump(t): return math.exp(-1/t) if t>0 else 0.0
def step(t): # smooth 0->1 on [0,1], step(1-t)=1-step(t)
    a,b=bump(t),bump(1-t); return a/(a+b)
def eta(t):
    if t<=.5: return .5*step((t-.2)/.2) if t>.2 else 0.0
    return 1-eta(1-t)
def psi(t):
    if t<=.4 or t>=.9: return 0.0
    if t<.6: return step((t-.4)/.2)
    if t<=.8: return 1.0
    return 1-step((t-.8)/.1)
def fh(t): return 4*math.pi*min(eta(t),1-eta(t))
def qm(a,b):
    return (a[0]*b[0]-a[1]*b[1]-a[2]*b[2]-a[3]*b[3], a[0]*b[1]+a[1]*b[0]+a[2]*b[3]-a[3]*b[2],
            a[0]*b[2]-a[1]*b[3]+a[2]*b[0]+a[3]*b[1], a[0]*b[3]+a[1]*b[2]-a[2]*b[1]+a[3]*b[0])
# J_k = -i sigma_k/2 <-> quaternion units/2 : -i sigma_k <-> e_k, e_1 e_2 = e_3  (since (-i s1)(-i s2) = -s1 s2 = -i s3)
def ex(k,a):
    q=[math.cos(a/2),0,0,0]; q[k]=math.sin(a/2); return tuple(q)
def dist(a,b): return max(abs(x-y) for x,y in zip(a,b))
m=0
for w in range(-2,3):
    for i in range(0,2001):
        t=i/2000
        L=qm(qm(ex(1,math.pi*psi(t)),ex(3,w*fh(t))),ex(1,-math.pi*psi(t)))
        R=ex(3,4*math.pi*w*eta(t))
        m=max(m,dist(L,R))
print("(B.2) max deviation on the edge:",m)
# (B.3)
P4=4*math.pi
def ell(a):
    a=(a+2*math.pi)%P4-2*math.pi
    return a
worst=0; mb=0; mw=0
random.seed(5)
for tr in range(20000):
    def lift(al):
        a1,a2,a3,a4=al
        b1=a1%P4; b2=b1+ell(a2-a1); b4=b1+ell(a4-a1); b3=b2+ell(a3-a2)
        w=(b3-b4-ell(a3-a4))/P4
        assert abs(w-round(w))<1e-9
        return (b1,b2,b3,b4),round(w)
    al=[random.uniform(0,P4) for _ in range(4)]; alp=[random.uniform(0,P4) for _ in range(4)]
    if tr%4==0: # nearly antipodal differences
        al=[ (random.uniform(0,P4)) ]; al+= [al[0]+random.choice([-1,1])*2*math.pi*(1-1e-6*random.random()), al[0]+4*math.pi*random.random(), al[0]+random.choice([-1,1])*2*math.pi*(1-1e-6*random.random())]
    B,w=lift(al); Bp,wp=lift(alp)
    mb=max(mb,max(abs(x-y) for x,y in zip(B,Bp))); mw=max(mw,abs(w-wp))
    def Phi(al,side,t):
        a1,a2,a3,a4=al
        X,Y={'b':(a1,a2),'l':(a1,a4),'r':(a2,a3),'t':(a4,a3)}[side]
        return X+eta(t)*ell(Y-X)
    for side in 'blrt':
        for _ in range(3):
            t=random.random()
            q=qm(ex(3,Phi(alp,side,t)),ex(3,-Phi(al,side,t)))
            d=[x-y for x,y in zip(Bp,B)]
            X,Y={'b':(0,1),'l':(0,3),'r':(1,2),'t':(3,2)}[side]
            th=d[X]+(d[Y]-d[X])*eta(t)
            if side=='t': th-=P4*(wp-w)*eta(t)
            worst=max(worst,dist(q,ex(3,th)))
print("(B.3) max deviation:",worst," max|beta'-beta|/pi =",mb/math.pi," max|w'-w| =",mw)
