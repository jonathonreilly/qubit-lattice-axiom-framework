# Point 2: test (FO.1) and the endpoint bound rho_2(0,s] <= C s on theories with known rho_2.
# Units: a free real massless scalar has d rho_2 = 1 ds (then Dirac 6, massless vector 12).
# Densities (z = 4 m^2/s), derived by hand from the two-particle amplitudes of the traceless rest-frame T_ij:
#   scalar  (1-z)^(5/2)
#   Dirac   (1-z)^(3/2) (6 + 4 z)
#   Proca   (1-z)^(1/2) (13 + 14 z + 3 z^2)      (UV value 13 = Maxwell 12 + scalar 1)
# Plain Python, no libraries. Integrals by the substitution s = 4 m^2 (1 + x^2), Simpson rule in log-type variable.
import math

def dens(kind, z):
    if z >= 1.0: return 0.0
    w = 1.0 - z
    if kind == 'scalar': return w**2.5
    if kind == 'dirac':  return w**1.5*(6+4*z)
    if kind == 'proca':  return w**0.5*(13+14*z+3*z*z)
    raise ValueError

UV = {'scalar':1.0,'dirac':6.0,'proca':13.0}

def simpson(f,a,b,n):
    if b<=a: return 0.0
    if n%2: n+=1
    h=(b-a)/n
    t=f(a)+f(b)
    for i in range(1,n):
        t+= (4 if i%2 else 2)*f(a+i*h)
    return t*h/3

# a "theory" is a list of (kind, m, multiplicity) plus a list of atoms (s0, weight); m=0 allowed: constant density
def lhs(theory,u2,alpha,n=600):
    tot=0.0
    for kind,m,N in theory['fields']:
        if m==0:
            tot+=N*UV0(kind)*u2/(1-alpha); continue
        s0=4*m*m
        if u2<=s0: continue
        # s = s0*exp(v^2)  -> removes the threshold root
        V=math.sqrt(math.log(u2/s0))
        def f(v):
            s=s0*math.exp(v*v); return dens(kind,s0/s)*(s/u2)**(-alpha)*s*2*v
        tot+=N*simpson(f,0.0,V,n)
    for s0,w in theory.get('atoms',[]):
        if s0<=u2: tot+=w*(s0/u2)**(-alpha)
    return tot

def UV0(kind):  # massless members
    return {'scalar':1.0,'dirac':6.0,'maxwell':12.0}[kind]

def rhs(theory,u2,Nw,n=900):
    tot=0.0
    for kind,m,N in theory['fields']:
        if m==0:
            tot+=N*UV0(kind)*u2/(Nw-1); continue
        s0=4*m*m
        top=max(u2,s0)*1e9
        V=math.sqrt(math.log(top/s0))
        def f(v):
            s=s0*math.exp(v*v); return dens(kind,s0/s)*(1+s/u2)**(-Nw)*s*2*v
        tot+=N*simpson(f,0.0,V,n)
        # tail above top: density UV value
        tot+=N*UV[kind]*u2/(Nw-1)*(1+top/u2)**(1-Nw)
    for s0,w in theory.get('atoms',[]):
        tot+=w*(1+s0/u2)**(-Nw)
    return tot

def cumulative(theory,s):
    return lhs(theory,s,0.0)

def uvc(theory):
    return sum(N*(UV0(k) if m==0 else UV[k]) for k,m,N in theory['fields'])

def sup_ratio(theory,alpha,Nw,lo,hi,steps):
    best=(0,None)
    for i in range(steps+1):
        u2=lo*(hi/lo)**(i/steps)
        r=rhs(theory,u2,Nw)
        if r<=0: continue
        q=lhs(theory,u2,alpha)/r
        if q>best[0]: best=(q,u2)
    return best

def sup_end(theory,lo,hi,steps):
    c=uvc(theory); best=(0,None)
    for i in range(steps+1):
        s=lo*(hi/lo)**(i/steps)
        q=cumulative(theory,s)/s/c if c>0 else float('nan')
        if q>best[0]: best=(q,s)
    return best

T={}
T['scalar m=1']={'fields':[('scalar',1.0,1)]}
T['Dirac m=1']={'fields':[('dirac',1.0,1)]}
T['Proca m=1']={'fields':[('proca',1.0,1)]}
T['Maxwell + 1e6 Dirac m=1']={'fields':[('maxwell',0,1),('dirac',1.0,1e6)]}
T['Maxwell + 1e6 scalars m=1']={'fields':[('maxwell',0,1),('scalar',1.0,1e6)]}
T['scalar m=1 + 1e4 Proca m=1e3']={'fields':[('scalar',1.0,1),('proca',1e3,1e4)]}
T['1e4 scalars m=1 + Proca m=1e3']={'fields':[('scalar',1.0,1e4),('proca',1e3,1)]}
print("dens maxima relative to the UV value:")
for k in ('scalar','dirac','proca'):
    M=max((dens(k,i/20000.0)/UV[k],i/20000.0) for i in range(20001)); print("  %-7s %.4f at z=%.3f"%(k,M[0],M[1]))
for (al,Nw) in ((0.5,2.0),(0.9,2.0),(0.99,2.0),(0.9,6.0)):
    print("FO.1 ratio, alpha=%.2f N=%.0f; massless value (N-1)/(1-alpha)=%.3f"%(al,Nw,(Nw-1)/(1-al)))
    for name,th in T.items():
        q,u2=sup_ratio(th,al,Nw,1e-3,1e12 if '1e3' in name else 1e8,55)
        print("   %-32s sup ratio %.4f at u^2=%.3g"%(name,q,u2))
print("endpoint: sup_s rho_2(0,s]/(c_uv s)")
for name,th in T.items():
    q,s=sup_end(th,1e-3,1e12 if '1e3' in name else 1e8,220)
    print("   %-32s %.4f at s=%.3g"%(name,q,s))

# Kaluza-Klein tower of 5d scalar on a circle of radius 1: masses |n|, zero mode massless
print("KK tower of a 5d scalar on a circle, radius 1")
def kk(s):
    tot=1.0*s; n=1
    while 4*n*n<s:
        tot+=2*lhs({'fields':[('scalar',float(n),1)]},s,0.0,n=120); n+=1
    return tot
for s in (1.0,10.0,100.0,1000.0,10000.0):
    print("   s=%8.0f rho_2(0,s]/s = %.4f   /sqrt(s) = %.4f"%(s,kk(s)/s,kk(s)/s/math.sqrt(s)))

# narrow spin-two states (large N): atoms at s_n = n (linear trajectory), weights 1 each; and one light atom + a gap up to G
print("atoms at s=1,2,3,... with weight 1")
at={'fields':[],'atoms':[(float(n),1.0) for n in range(1,4001)]}
for (al,Nw) in ((0.5,2.0),(0.9,2.0),(0.99,2.0)):
    q,u2=sup_ratio(at,al,Nw,0.5,200.0,400); print("   alpha=%.2f sup FO.1 ratio %.3f (massless %.3f)"%(al,q,(Nw-1)/(1-al)))
print("one atom at s=1 of weight 1, nothing until s=G, then atoms of weight 1 per unit s: FO.1 ratio at u^2=G/2, alpha=0.9, N=4")
for G in (10,100,1000):
    at={'fields':[],'atoms':[(1.0,1.0)]+[(float(n),1.0) for n in range(G,40*G)]}
    print("   G=%5d ratio %.3f"%(G,lhs(at,G/2.0,0.9)/rhs(at,G/2.0,4.0)), " endpoint sup rho/s =",max(cumulative(at,s)/s for s in (1.0,G*1.0,2.0*G)))
print("one atom at s=1 of weight W, atoms of weight 1 per unit s from s=G on (W must be <~ C): FO.1 ratio at u^2=sqrt(G), alpha=.9, N=4")
for W,G in ((1,1000),(30,1000),(1000,1000),(1e6,1e3)):
    G=int(G); at={'fields':[],'atoms':[(1.0,float(W))]+[(float(n),1.0) for n in range(G,40*G)]}
    u2=math.sqrt(G); print("   W=%8.0f G=%5d ratio %.3f"%(W,G,lhs(at,u2,0.9)/rhs(at,u2,4.0)))

# a and c numbers
print("a/c in free units: a=(N_s+11 N_D+62 N_V)/360, c=(N_s+6 N_D+12 N_V)/120")
print("   vector a/c = %.6f = 31/18 = %.6f ; scalar %.6f ; Dirac %.6f = 11/18"%(62/360*120/12,31/18,1/360*120,11/360*120/6))
print("   largest c_IR/c_UV allowed for a Maxwell ultraviolet: c_IR<=3 a_IR<=3 a_UV = %.6f c_UV = 31/6"%(3*31/18))

# Large-N model with only narrow spin-two states: stress two-point function of the hard-wall AdS5 slice.
# masses m_n = j_{1,n} (zeros of J_1), weight of d rho_2 at s=m_n^2 proportional to 1/J_2(j_{1,n})^2 ; mean density c = w/4.
def J(n,x,N=2000):
    return sum(math.cos(n*t-x*math.sin(t)) for t in ((i+.5)*math.pi/N for i in range(N)))/N
def zero(a,b):
    fa=J(1,a)
    for _ in range(60):
        c=.5*(a+b); fc=J(1,c)
        if fa*fc<=0: b=c
        else: a,fa=c,fc
    return .5*(a+b)
zs=[zero((n+.25)*math.pi-.3,(n+.25)*math.pi+.3) for n in range(1,61)]
at=[(z*z,1/J(2,z)**2) for z in zs]
cbar=0.25
print("hard-wall model (large N, narrow spin-two states): m_n^2 =",["%.2f"%a[0] for a in at[:4]])
# normalisation check: cumulative/(s) at large s must tend to a constant
cum=[(sum(w for s1,w in at if s1<=s0),s0) for s0,_ in at]
cinf=(cum[58][0]-0.5*at[58][1])/cum[58][1]
print("   asymptotic density %.5f ; sup_s rho_2(0,s]/(c s) = %.4f at s=%.2f (first state)"%(cinf,max(c/(cinf*s) for c,s in cum[:50]),cum[0][1]))
th={'fields':[],'atoms':at}
for (al,Nw) in ((0.5,4.0),(0.9,4.0)):
    b=(0,0)
    for i in range(400):
        u2=5*(2000/5)**(i/399.)
        r=rhs(th,u2,Nw)
        if r>0: b=max(b,(lhs(th,u2,al)/r,u2))
    print("   FO.1 alpha=%.1f N=4: sup ratio %.3f (massless value %.1f)"%(al,b[0],(Nw-1)/(1-al)))
