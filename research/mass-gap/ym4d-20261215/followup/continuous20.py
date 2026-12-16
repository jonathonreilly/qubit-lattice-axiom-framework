"""Finite checks of CT20.1--9. They are formula tests, not a proof or simulation of 4D mass gap."""
from itertools import product, combinations
from fractions import Fraction as F
import math
from scipy.special import ive

# Torus support/parity calculation (n=6); one reference suffices by cubic symmetry.
n = 6
def add(x, i):
    y = list(x); y[i] = (y[i]+1)%n; return tuple(y)
faces = [frozenset(((x,i),(x,j),(add(x,i),j),(add(x,j),i)))
         for x in product(range(n), repeat=3) for i,j in combinations(range(3),2)]
assert len(faces)==3*n**3 and len(faces)==len(set(faces))
p = faces[0]
assert all(len(p&q)<=1 for q in faces[1:])
assert sum(len(p&q)==1 for q in faces[1:])==12
support_set = set(faces)
assert all((p^q) not in support_set for q in faces)
assert len({p^q for q in faces})==len(faces)
print("Torus at n=6: 12 distinct adjacent plaquettes, parity labels distinct, zero internal block.")

# Quaternions ±basis have exact Haar second moments. The projected norm only
# needs second moments and the irreducible scalar/degree-two decomposition.
units = [(tuple(s if j==i else 0 for j in range(4))) for i in range(4) for s in (-1,1)]
def mul(a,b):
    a0,a1,a2,a3=a; b0,b1,b2,b3=b
    return (a0*b0-a1*b1-a2*b2-a3*b3,
            a0*b1+a1*b0+a2*b3-a3*b2,
            a0*b2-a1*b3+a2*b0+a3*b1,
            a0*b3+a1*b2-a2*b1+a3*b0)
def inv(a):return (a[0],-a[1],-a[2],-a[3])
def tr(a):return 2*a[0]
proj_norm=F(0)
total_norm=F(0)
for a,b in product(units,repeat=2):
    vals=[tr(mul(g,a))*tr(mul(inv(g),b)) for g in units]
    proj=sum(F(v,8) for v in vals)
    assert proj==F(tr(mul(a,b)),2)
    proj_norm+=proj*proj/64
    total_norm+=sum(F(v*v,8*64) for v in vals)
assert (total_norm,proj_norm,total_norm-proj_norm)==(1,F(1,4),F(3,4))
print("Shared-link orthogonal masses: total 1, trivial 1/4, degree-two 3/4.")

def A(x):return (1+x)/(1-x)
def D(c,d):return -2*A(c**4)+A((d/c)**4)+12*(A(c*c)/4+3*A(c*c*d)/4-A(c**4))
limit=-F(2,3)+F(1,5)+12*(F(1,4)*F(2,3)+F(3,4)*F(2,7)-F(1,3))
assert limit==F(11,105)
for beta in (.1,1.,10.,100.,1000.,10000.):
    c,d=ive(2,beta)/ive(1,beta),ive(3,beta)/ive(1,beta)
    coeff=D(c,d)
    assert (coeff<0) if beta<=1 else (coeff>0)
    if beta>=1000: assert abs(coeff/beta-float(limit))<1e-4
print("Bessel curvature: negative at beta=.1,1; positive at 10,100,1000,10000; large-beta limit 11/105.")

# Exact, noncommuting matrix test of trace differentiation and error subtraction.
cs=[F(1),F(3,4),F(3,4),F(1,2),F(1,4)]
S=[[F(x) for x in row] for row in [[0,1,2,0,0],[1,0,0,2,1],[2,0,0,3,1],[0,2,3,0,1],[0,1,1,1,0]]]
k=len(cs)
def mm(X,Y):return [[sum(X[i][j]*Y[j][l] for j in range(k)) for l in range(k)] for i in range(k)]
def plus(X,Y):return [[X[i][j]+Y[i][j] for j in range(k)] for i in range(k)]
def scale(x,X):return [[x*X[i][j] for j in range(k)] for i in range(k)]
def trace(X):return sum(X[i][i] for i in range(k))
def diag(a):return [[a[i] if i==j else F(0) for j in range(k)] for i in range(k)]
C=diag(cs); Id=diag([F(1)]*k); Z=diag([F(0)]*k)
jet=[C,mm(C,S),scale(F(1,2),mm(C,mm(S,S)))]
def jetmul(X,Y):
    ans=[Z,Z,Z]
    for i,j in product(range(3),repeat=2):
        if i+j<=2:ans[i+j]=plus(ans[i+j],mm(X[i],Y[j]))
    return ans
r2=sum(A(cs[j])*S[0][j]**2 for j in (1,2))
lam=cs[1]
for u in (2,4,9):
    X=[Id,Z,Z]
    for _ in range(u):X=jetmul(X,jet)
    z2=2*trace(X[2])
    assert trace(X[1])==0
    pair=F(0)
    for i,j in combinations(range(k),2):
        a,b=cs[i],cs[j]
        pair+=S[i][j]**2*((a+b)*(a**u-b**u)/(a-b) if a!=b else 2*u*a**u)
    assert pair==z2/u
    direct=sum(S[i][j]**2*sum(cs[i]**(u-t)*cs[j]**t for t in range(u))
               for i,j in product(range(k),repeat=2))
    assert direct==pair
    norm2=z2/u-r2*trace(X[0])
    leading=sum(-A(lam)*S[i][0]**2+
                sum(A(cs[j]/lam)*S[i][j]**2 for j in (3,4))-r2
                for i in (1,2))*lam**u
    residual=sum(A(cs[j]/lam)*cs[j]**u*S[i][j]**2 for i,j in product((1,2),(3,4)))
    high=r2*sum(a**u for a in cs[3:])
    assert norm2>=leading-residual-high
    # A raw-trace comparison would omit r2 and is not this quantity.
    assert pair-norm2==r2*trace(X[0])>0
print("Exact rational noncommuting finite-period trace pair formula and moving-top subtraction (u=2,4,9) passed.")

# The polynomial support-count costs are negligible against c^u at short
# aspect and logarithmic beta. Use log bounds to avoid underflow.
for n in (2**16,2**20,2**24):
    beta=math.log(n); c=ive(2,beta)/ive(1,beta)
    u=2*int(.05*n/2); Pn=3*n**3
    logerr=5*math.log(Pn)+7.5*math.log(beta)+u*math.log(c)
    if n>=2**20: assert logerr<-100
print("Short-aspect polynomial price versus c^u at logarithmic beta tends small (finite tests n=2^20,2^24).")
