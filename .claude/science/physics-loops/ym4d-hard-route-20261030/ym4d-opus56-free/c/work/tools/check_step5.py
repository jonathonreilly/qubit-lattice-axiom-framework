# Test of the rewritten step (5) of Proposition B.4 on a solvable toy: a cell of side s=2 has ONE interior site.
# O(3) spins (SU(2) acts through SO(3)), weight w = exp(b q.q'), cell Q={0,1,2}^2, ring of 8 spins, interior spin integrated exactly:
#   Z_Q(omega) = sinh(R)/R, R = b|sum of the 4 neighbours of the centre| (corners do not couple to the centre).
# Checked: (1) E[rho(c'* sigma)/rho(sigma)] = 1 for the reflected rotation c'* on a torus of 2x2 cells (4x4 sites);
#          (2) the factorisation rho(c'*sigma)/rho(sigma) = prod_k Z_Q(c' omega_k)/Z_Q(omega_k) * exp(H(A)), e^{A_e}=(c'_x)^{-1}c'_y;
#          (3) H(A) >= X(A) - b|A|^2/2 edge by edge.
import math,random,sys
random.seed(5)
def rot(axis,th,v):
    x,y,z=v; c,s=math.cos(th),math.sin(th)
    if axis==3: return (c*x-s*y,s*x+c*y,z)
    if axis==1: return (x,c*y-s*z,s*y+c*z)
def dot(a,b): return a[0]*b[0]+a[1]*b[1]+a[2]*b[2]
def rnd():
    z=random.uniform(-1,1); p=random.uniform(0,2*math.pi); r=math.sqrt(1-z*z)
    return (r*math.cos(p),r*math.sin(p),z)
b=1.3; s=2; N0=N1=2; n=s*N0
def fold(x): # torus coordinate -> cell coordinate z in [0,s]
    k=x//s; z=x-k*s
    return z if k%2==0 else s-z
# profiles on [0,1]^2 : F1 (axis 1), F3 (axis 3), any smooth functions constant near the sides in the normal direction are allowed in the text;
# here only values at z/s in {0,1/2,1} matter
F1=lambda u,v: 0.9*math.sin(math.pi*u)**2*(0.3+v*(1-v))
F3=lambda u,v: 1.7*(u*u*(3-2*u))-0.8*v*v*(3-2*v)
K=1.6
def cprime(x):  # c' = e^{-K F3 J3} e^{F1 J1}, as a list of (axis, angle), rightmost acts first
    u,v=fold(x[0])/s,fold(x[1])/s
    return [(1,F1(u,v)),(3,-K*F3(u,v))]
def act(x,q):
    for ax,th in cprime(x): q=rot(ax,th,q)
    return q
def actinv(x,q):
    for ax,th in reversed(cprime(x)): q=rot(ax,-th,q)
    return q
sites=[(i,j) for i in range(n) for j in range(n)]
gamma=[x for x in sites if x[0]%s==0 or x[1]%s==0]
inter=[x for x in sites if x not in gamma]
nb=lambda x:[((x[0]+1)%n,x[1]),((x[0]-1)%n,x[1]),(x[0],(x[1]+1)%n),(x[0],(x[1]-1)%n)]
edges=[(x,y) for x in sites for y in (((x[0]+1)%n,x[1]),(x[0],(x[1]+1)%n))]
gedges=[(x,y) for (x,y) in edges if x in gamma and y in gamma]
def ZQ(q,c):
    v=[sum(q[y][a] for y in nb(c)) for a in range(3)]
    R=b*math.sqrt(dot(v,v)); return math.sinh(R)/R if R>1e-9 else 1.0
def logrho(q): return sum(b*dot(q[x],q[y]) for x,y in gedges)+sum(math.log(ZQ(q,c)) for c in inter)
# (2),(3) on random configurations
worst2=worst3=0.0
for _ in range(300):
    q={x:rnd() for x in gamma}; qr={x:act(x,q[x]) for x in gamma}
    lhs=logrho(qr)-logrho(q)
    H=0.0
    for x,y in gedges:
        t=actinv(x,act(y,q[y]))      # c'_x^{-1} c'_y q_y
        H+=b*(dot(q[x],t)-dot(q[x],q[y]))
    rhs=sum(math.log(ZQ(qr,c)/ZQ(q,c)) for c in inter)+H
    worst2=max(worst2,abs(lhs-rhs))
# rotation vector of A_e: from the matrix c'_x^{-1}c'_y
def mat(x,y):
    cols=[actinv(x,act(y,e)) for e in ((1,0,0),(0,1,0),(0,0,1))]
    return [[cols[j][i] for j in range(3)] for i in range(3)]
A={}
for x,y in gedges:
    M=mat(x,y); tr=M[0][0]+M[1][1]+M[2][2]; th=math.acos(max(-1,min(1,(tr-1)/2)))
    if th<1e-12: A[(x,y)]=(0,0,0); continue
    f=th/(2*math.sin(th)); A[(x,y)]=(f*(M[2][1]-M[1][2]),f*(M[0][2]-M[2][0]),f*(M[1][0]-M[0][1]))
cross=lambda a,v:(a[1]*v[2]-a[2]*v[1],a[2]*v[0]-a[0]*v[2],a[0]*v[1]-a[1]*v[0])
for _ in range(300):
    for (x,y) in gedges:
        p,q=rnd(),rnd(); a=A[(x,y)]
        He=b*(dot(p,actinv(x,act(y,q)))-dot(p,q)); Xe=b*dot(p,cross(a,q))
        worst3=max(worst3,-(He-Xe+b*dot(a,a)/2))
print("edges in Gamma",len(gedges),"|A|^2 =",round(sum(dot(a,a) for a in A.values()),3))
print("(2) factorisation, max error",worst2, "PASS" if worst2<1e-9 else "FAIL")
print("(3) H >= X - b|A|^2/2, max violation",worst3, "PASS" if worst3<1e-9 else "FAIL")
# (1): E_rho[ratio] = E_unif[rho(c'sigma)]/E_unif[rho(sigma)] ; estimate both with the same uniform samples
# the density is heavy tailed for b = 1.3, so a smaller b is used here, otherwise the test says nothing
b=0.35
m=60000; s1=s2=0.0; d=0.0; lst=[]
for _ in range(m):
    q={x:rnd() for x in gamma}; r0=math.exp(logrho(q)); r1=math.exp(logrho({x:act(x,q[x]) for x in gamma}))
    s1+=r1; s2+=r0; lst.append(r1-r0)
mean=sum(lst)/m; sd=math.sqrt(sum((u-mean)**2 for u in lst)/m/m)
print("(1) E ratio = %.4f, difference %.4f +- %.4f (in units of the mean density)"%(s1/s2,mean/(s2/m),sd/(s2/m)),("PASS" if abs(mean)<4*sd and sd<0.03*s2/m else "NOT CONCLUSIVE" if abs(mean)<4*sd else "FAIL"))
