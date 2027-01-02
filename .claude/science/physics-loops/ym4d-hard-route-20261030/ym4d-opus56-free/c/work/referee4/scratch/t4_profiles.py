# Test 4: (B.2), (B.3), reflection invariance of P, using explicit smooth profiles eta, psihat; quaternions for SU(2).
import math, random
random.seed(7)
pi=math.pi
def bump(t):  # smooth 0->1 step on [0,1]
    if t<=0: return 0.0
    if t>=1: return 1.0
    a=math.exp(-1/t); b=math.exp(-1/(1-t)); return a/(a+b)
def eta(t):
    if t<=.5: return 0.5*bump((t-.2)/.2)
    return 1-0.5*bump((1-t-.2)/.2)
def psih(t):
    if t<=.6: return bump((t-.4)/.2)
    return 1-bump((t-.8)/.1)
def fhat(t): return 4*pi*min(eta(t),1-eta(t))
def qmul(a,b):
    a0,a1,a2,a3=a;b0,b1,b2,b3=b
    return (a0*b0-a1*b1-a2*b2-a3*b3,a0*b1+a1*b0+a2*b3-a3*b2,a0*b2-a1*b3+a2*b0+a3*b1,a0*b3+a1*b2-a2*b1+a3*b0)
def ex(th,k): # exp(th J_k), J_k = e_k/2 as a quaternion (period 4 pi)
    q=[math.cos(th/2),0,0,0]; q[k]=math.sin(th/2); return tuple(q)
def dist(a,b): return max(abs(x-y) for x,y in zip(a,b))
one=(1,0,0,0)
# algebra: e^{2 pi J}=-1, e^{pi J1} J3 e^{-pi J1} = -J3
assert dist(ex(2*pi,3),(-1,0,0,0))<1e-12
assert dist(qmul(qmul(ex(pi,1),ex(.7,3)),ex(-pi,1)),ex(-.7,3))<1e-12
# unit square: edges as (start corner, direction)
corners=[(0,0),(1,0),(0,1),(1,1)]
E=[((0,0),0),((0,0),1),((1,0),1),((0,1),0)]
def coords(iota,z):
    (c,mu)=iota; tau=z[mu]; n=abs(z[1-mu]-c[1-mu]); return tau,n
def bpts(m):
    P=[]
    for i in range(m+1):
        t=i/m
        P+= [(t,0.0),(t,1.0),(0.0,t),(1.0,t)]
    return P
worst=0
for iota in E:
    for w in range(-3,4):
        for z in bpts(400):
            tau,n=coords(iota,z)
            f=fhat(tau)*(1-eta(n)); p=psih(tau)*(1-eta(n))
            lhs=qmul(qmul(ex(pi*p,1),ex(w*f,3)),ex(-pi*p,1))
            vt=eta(tau) if n==0 else 0.0
            worst=max(worst,dist(lhs,ex(4*pi*w*vt,3)))
print("(B.2) max defect",worst)
def theta(b,z):
    s=0
    for c in corners:
        a=1
        for m in (0,1): a*= eta(z[m]) if c[m]==1 else 1-eta(z[m])
        s+=b[c]*a
    return s
def ell(x):  # representative in [-2pi,2pi)
    return (x+2*pi)%(4*pi)-2*pi
stats={}
wmax=0;bm=0;dw=0;worst=0;worstr=0
def lift(al):
    b={}
    b[(0,0)]=al[(0,0)]%(4*pi)
    b[(1,0)]=b[(0,0)]+ell(al[(1,0)]-al[(0,0)])
    b[(0,1)]=b[(0,0)]+ell(al[(0,1)]-al[(0,0)])
    b[(1,1)]=b[(1,0)]+ell(al[(1,1)]-al[(1,0)])
    w=(b[(1,1)]-b[(0,1)]-ell(al[(1,1)]-al[(0,1)]))/(4*pi)
    return b,round(w),abs(w-round(w))
def Phi(al,z):
    # value on the boundary: choose a side containing z
    for (c,mu) in E:
        if z[1-mu]==c[1-mu]:
            c2=list(c); c2[mu]=1; c2=tuple(c2)
            return ex(al[c]+eta(z[mu])*ell(al[c2]-al[c]),3)
top=((0,1),0)
for trial in range(4000):
    kind=trial%3
    def ra():
        if kind==0: return random.uniform(0,4*pi)
        if kind==1: return random.choice([0,2*pi,2*pi-1e-9,2*pi+1e-9,pi,3*pi,4*pi-1e-9])
        return random.choice([0,pi,2*pi,3*pi])
    a={c:ra() for c in corners}; a2={c:ra() for c in corners}
    b,w,e1=lift(a); b2,w2,e2=lift(a2)
    assert e1<1e-9 and e2<1e-9
    wmax=max(wmax,abs(w),abs(w2)); dw=max(dw,abs(w-w2)); bm=max(bm,max(abs(b2[c]-b[c]) for c in corners))
    db={c:b2[c]-b[c] for c in corners}
    for z in bpts(10):
        lhs=qmul(Phi(a2,z),tuple([Phi(a,z)[0]]+[-x for x in Phi(a,z)[1:]]))
        tau,n=coords(top,z); vt=eta(tau) if (z[1]==1.0) else 0.0
        rhs=ex(theta(db,z)-4*pi*(w2-w)*vt,3)
        worst=max(worst,dist(lhs,rhs))
        # reflection: z0 -> 1-z0 gives again an element of P: theta with permuted corners, w -> -(w), same iota
        zr=(1-z[0],z[1]); dbr={(1-c[0],c[1]):db[c] for c in corners}
        taur=1-z[0]; vtr=eta(taur) if z[1]==1.0 else 0.0
        val=ex(theta(db,zr)-4*pi*(w2-w)*vtr,3)
        rhsr=ex(theta(dbr,z)+4*pi*(w2-w)*vt,3)
        worstr=max(worstr,dist(val,rhsr))
print("(B.3): max|w'|=%d  max|w'-w|=%d  max|beta'-beta|/pi=%.4f (claimed <=12)  defect %.2e  reflection defect %.2e"%(wmax,dw,bm/pi,worst,worstr))
