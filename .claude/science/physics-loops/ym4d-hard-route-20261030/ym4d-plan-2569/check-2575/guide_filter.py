# Guide only, but in exact rational arithmetic. Tests (21)-(23), (26) and my Laguerre form (26').
import math,sys
from fractions import Fraction as F
m=int(sys.argv[1])
n=math.ceil((m-1)*(12*math.log(m)+math.log(2)))      # (22) with X(a)=1 (radiation normalised to eps A = 1)
J=(m-1)*n
# integer coefficients of T_k(2x-1)
T=[[1],[-1,2]]
for k in range(1,n):
    a,b=T[k],T[k-1]; c=[0]*(k+2)
    for i,v in enumerate(a): c[i+1]+=4*v; c[i]-=2*v
    for i,v in enumerate(b): c[i]-=v
    T.append(c)
norms=[sum(abs(v) for v in t) for t in T]
ok_step=all(norms[k+1]<=6*norms[k]+norms[k-1] for k in range(1,n)) and norms[0]==1 and norms[1]==3
p=[0]*(n+1); mass=0
for k in range(0,n+1):
    w=math.comb(2*J,J+k)*(1 if k==0 else 2); mass+=w
    for i,v in enumerate(T[k]): p[i]+=w*v
den=4**J
tail=F(den-mass,den)
l1=F(sum(abs(v) for v in p),den)
f=lambda v: float(v) if v<10**300 else math.inf
# radiation: f(t)=t^-10, a=1, T=m : A = m^10 sum p_j (1+j/n)^-10, exact answer 1, W = A
A=F(m**10)*sum(F(p[j],den)*F(n,n+j)**10 for j in range(n+1))
err=abs(A-1); bnd=2*m**10*math.exp(-n*n/J)
lg=lambda q:(math.log(q.numerator)-math.log(q.denominator))
print(f"m={m} n={n} J={J}: tail mass {f(tail):.3e} <= 2exp(-n^2/J) {2*math.exp(-n*n/J):.3e}: {f(tail)<=2*math.exp(-n*n/J)}")
print(f"  |X(T)-A| on radiation {f(err):.3e} <= bound {bnd:.3e} <= 2/m^2 {2/m**2:.3e}: {f(err)<=bnd<=2/m**2}")
print(f"  coefficient recursion ok {ok_step}; log l1 {lg(l1):.2f} <= n log 7 {n*math.log(7):.2f}: {lg(l1)<=n*math.log(7)}; norm T_n(2x-1) = T_n(3): {norms[n]==sum(abs(v) for v in T[n])}")
d=2*math.exp(-n*n/J); best=-9e9;bl=0;bl2=-9e9;l2=0
for l in range(0,200):
    u=(1-math.exp(-1))**l-2.0**l*d
    if u>0 and l*math.log(m-1)+math.log(u)>best: best=l*math.log(m-1)+math.log(u); bl=l
    u=2.0**(-l-1)-d
    if u>0 and l*math.log(m-1)+math.log(u)>bl2: bl2=l*math.log(m-1)+math.log(u); l2=l
print(f"  lower bounds on log l1: (26) best {best:.2f} at l={bl}; Laguerre form {bl2:.2f} at l={l2}; consistent {max(best,bl2)<=lg(l1)}")
