# (B.2), (B.3), reflection invariance of P, and |A_e| <= C K/s in step (5) of Prop. B.4
import math, random, cmath
random.seed(5)
pi=math.pi
def bump(t):               # smooth step 0->1 on [0,1]
    if t<=0: return 0.0
    if t>=1: return 1.0
    a=math.exp(-1/t); b=math.exp(-1/(1-t)); return a/(a+b)
def eta(t):
    if t<=.5: return .5*bump((t-.2)/.2)
    return 1-.5*bump(((1-t)-.2)/.2)
def psih(t):
    if t<=.6: return bump((t-.4)/.2)
    return bump((.9-t)/.1)
fh=lambda t:4*pi*min(eta(t),1-eta(t))
# SU(2) as unit quaternions; exp(phi J_k) = cos(phi/2) - i sigma_k sin(phi/2)  -> quaternion (cos, sin*e_k) with same algebra
def qexp(phi,k):
    q=[math.cos(phi/2),0,0,0]; q[k]=math.sin(phi/2); return q
def qmul(a,b):
    a0,a1,a2,a3=a;b0,b1,b2,b3=b
    return [a0*b0-a1*b1-a2*b2-a3*b3,a0*b1+a1*b0+a2*b3-a3*b2,a0*b2-a1*b3+a2*b0+a3*b1,a0*b3+a1*b2-a2*b1+a3*b0]
inv=lambda q:[q[0],-q[1],-q[2],-q[3]]
dist=lambda a,b:max(abs(x-y) for x,y in zip(a,b))
def ang(q):   # norm |A| of the shortest logarithm
    return 2*math.atan2(math.sqrt(q[1]**2+q[2]**2+q[3]**2),q[0])
# algebra check e^{pi J1} e^{phi J3} e^{-pi J1} = e^{-phi J3},  e^{2 pi J}=-1
assert dist(qmul(qmul(qexp(pi,1),qexp(.7,3)),qexp(-pi,1)),qexp(-.7,3))<1e-14
# edges of the unit square: iota=(mu,c): direction mu, other coordinate = c
def f_i(io,z):
    mu,c=io; tau=z[mu]; n=abs(z[1-mu]-c); return fh(tau)*(1-eta(n))
def psi_i(io,z):
    mu,c=io; tau=z[mu]; n=abs(z[1-mu]-c); return psih(tau)*(1-eta(n))
def varpi(io,z):
    mu,c=io
    return eta(z[mu]) if (z[1-mu]==c and z[mu]<1) else 0.0
def theta(b,z):
    r=0
    for X in ((0,0),(0,1),(1,0),(1,1)):
        r+=b[X]*(eta(z[0]) if X[0] else 1-eta(z[0]))*(eta(z[1]) if X[1] else 1-eta(z[1]))
    return r
s=60
bd=[(i,j) for i in range(s+1) for j in range(s+1) if i in(0,s) or j in (0,s)]
worst=0
for io in [(0,0),(0,1),(1,0),(1,1)]:
    for w in range(-2,3):
        for (i,j) in bd:
            z=(i/s,j/s)
            L=qmul(qmul(qexp(pi*psi_i(io,z),1),qexp(w*f_i(io,z),3)),qexp(-pi*psi_i(io,z),1))
            R=qexp(4*pi*w*varpi(io,z),3)
            worst=max(worst,dist(L,R))
print('(B.2) max deviation on the boundary, all iota,w: %.2e'%worst)
# (B.3): general alpha on the four corners of a cell in coordinates x=sk+z
def ell(x):
    y=(x+2*pi)%(4*pi)-2*pi
    if y>=2*pi: y-=4*pi
    return y
def Phi(al,z):  # al dict corner->angle, z on boundary, orientation in + directions
    if z[1] in (0,1):  # direction 0
        a=al[(0,z[1])]; b=al[(1,z[1])]; return a+eta(z[0])*ell(b-a)
    a=al[(z[0],0)]; b=al[(z[0],1)]; return a+eta(z[1])*ell(b-a)
def lift(al):
    b1=al[(0,0)]%(4*pi); b2=b1+ell(al[(1,0)]-al[(0,0)]); b4=b1+ell(al[(0,1)]-al[(0,0)]); b3=b2+ell(al[(1,1)]-al[(1,0)])
    w=(b3-b4-ell(al[(1,1)]-al[(0,1)]))/(4*pi)
    return {(0,0):b1,(1,0):b2,(0,1):b4,(1,1):b3},w
def rall():
    r=random.random()
    if r<.5: return {X:random.uniform(0,4*pi) for X in ((0,0),(0,1),(1,0),(1,1))}
    base=random.uniform(0,4*pi)   # adversarial: neighbouring differences close to +-2pi
    e=1e-6
    return {X:(base+(2*pi+random.choice([-e,0,e,-1,1,0.3])*random.random())*((X[0]+X[1])%2)+random.choice([0,e,-e,random.uniform(-3,3)]))%(4*pi) for X in ((0,0),(0,1),(1,0),(1,1))}
worst=0;mw=0;mb=0;wset=set();dw=set()
zz=[(i/s if i<s else 1,j/s if j<s else 1) for i,j in bd]
for trial in range(4000):
    a1=rall();a2=rall()
    b,w=lift(a1);bb,ww=lift(a2)
    W,WW=round(w),round(ww); assert abs(w-W)<1e-6 and abs(ww-WW)<1e-6
    wset|={W,WW}; dw.add(WW-W)
    db={X:bb[X]-b[X] for X in b}; mb=max(mb,max(abs(v) for v in db.values()))
    io=(0,1)
    for z in random.sample(zz,12):
        lhs=qexp(Phi(a2,z)-Phi(a1,z),3); rhs=qexp(theta(db,z)-4*pi*(WW-W)*varpi(io,z),3)
        worst=max(worst,dist(lhs,rhs))
print('(B.3) max deviation %.2e ; w values %s ; w-differences %s ; max|beta-diff|/pi = %.3f (claim <= 12)'%(worst,sorted(wset),sorted(dw),mb/pi))
# reflections: c(1-z0,z1), c(z0,1-z1) again in P with permuted beta and w -> -w (iota along the reflected axis)
worst=0
for trial in range(500):
    b={X:random.uniform(-12*pi,12*pi) for X in ((0,0),(0,1),(1,0),(1,1))}; w=random.randint(-2,2); io=random.choice([(0,0),(0,1),(1,0),(1,1)])
    for ax in (0,1):
        b2={X:b[tuple(1-X[m] if m==ax else X[m] for m in (0,1))] for X in b}
        io2,w2=((io[0],io[1]),-w) if io[0]==ax else ((io[0],1-io[1]),w)
        for z in random.sample(zz,10):
            zr=tuple(1-z[m] if m==ax else z[m] for m in (0,1))
            worst=max(worst,dist(qexp(theta(b,zr)+4*pi*w*varpi(io,zr),3),qexp(theta(b2,z)+4*pi*w2*varpi(io2,z),3)))
print('reflections of P: max deviation %.2e'%worst)
# step (5): c' = e^{-K F J} c^i : |A_e| s/K on all edges of Q
def build(io,w,b,i,alt,K,z):
    F=[(-pi*psi_i(io,z),1),(w*f_i(io,z),3),(pi*psi_i(io,z),1),(theta(b,z),3)]
    n=i-1 if alt==0 else i
    c=[1,0,0,0]
    for k in range(n): c=qmul(qexp(*F[k]),c)
    f,ax=F[i-1]; f=f if alt==0 else -f
    return qmul(qexp(-K*f,ax),c)
for s2 in (40,160,640):
    for K in (1,4,16):
        m=0
        for trial in range(60):
            io=random.choice([(0,0),(0,1),(1,0),(1,1)]); w=random.choice([-2,2,1]); i=random.randint(1,4); alt=random.randint(0,1)
            b={X:random.choice([-24*pi,-12*pi,0,12*pi,24*pi]) for X in ((0,0),(0,1),(1,0),(1,1))}
            for _ in range(40):
                mu=random.randint(0,1); x=[random.randint(0,s2),random.randint(0,s2)]
                if x[mu]==s2: x[mu]-=1
                y=list(x); y[mu]+=1
                cx=build(io,w,b,i,alt,K,(x[0]/s2,x[1]/s2)); cy=build(io,w,b,i,alt,K,(y[0]/s2,y[1]/s2))
                m=max(m,ang(qmul(inv(cx),cy)))
        print('  s=%4d K=%2d  max |A_e| s/K = %.1f   (|A_e| max %.3f)'%(s2,K,m*s2/K,m))
