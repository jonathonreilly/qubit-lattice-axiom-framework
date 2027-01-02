import sympy as s
import itertools as it
from math import comb, factorial
from functools import lru_cache
l,w,a,b=s.symbols('l w a b')
i=s.I
def S(x): 
 p,q=x
 return (p*p-q*q,i*(p*p+q*q),2*p*q) 
def X(v,u):
 p,q=v;x,y=u
 return (-i*(p*y-q*x),p*x-q*y,i*(p*x+q*y),p*y+q*x)
def ax(x,z,V):
 x1,x2,x3=V
 return ((x*x-z*z)*x1+2*x*z*x2,(x*x-z*z)*x2-2*x*z*x1,(x*x+z*z)*x3)
L=(1,l);W=(1,w)
A=S(L);D=X(L,W)
B=X((l,-1),(w,-1))
def eps(j,k,m):return s.Integer((k-j)*(m-j)*(m-k)//2)
def dot(x,y):return sum(a*b for a,b in zip(x,y))
t,z,y=s.symbols('t z y')
def g(v,h):return s.Poly(s.expand(B[h]),l,w).coeff_monomial(l**(v[0]-2)*w**(v[1])) if 2<=v[0]<=3 and 0<=v[1]<=1 else 0
def pol(P):return s.Poly(s.expand(P),l,w).terms()
def div(Dat,h):
 return sum(g(v,h)*x for v,x in pol(Dat))*s.Rational(2,5)*z*z
def charge(Dat,h):
 return sum((u*(2-v)*(z-i*t)*g((u-1,v),h)+(6-u)*v*(z+i*t)*g((u,v-1),h))*x for (u,v),x in pol(Dat))*s.Rational(2,5)*z*z/24
def dfac(k):
 return 1 if k<1 else k*dfac(k-2)
def ave(P):
 Z=s.Poly(P,t,z)
 return sum(c*s.Rational(dfac(j-1)*dfac(k+1),dfac(j+k+2)//2) for (j,k),c in Z.terms() if j%2==k%2==0)
@lru_cache(None)
def Q(h,j,u,k):
 n=(t,0,0,z)
 G=dot(n,D)
 return charge(ax(t,z,A)[j]*A[u]*(-48*G**2*n[k]-16*G*D[k]),h)
def qs():
 ss=lambda f:sum(f(x,r) for x,r in it.product(range(3),repeat=2))
 ee=lambda f:sum(eps(x,r,j)*f(x,r,j) for x,r,j in it.permutations(range(3)))
 T=[sum(Q(0,j,j,0) for j in range(3)),ee(lambda j,k,u:Q(0,j,u,k+1)),ee(lambda h,j,u:Q(h+1,j,u,0)),ss(lambda h,j:Q(h+1,h,j,j+1)),ss(lambda h,j:Q(h+1,j,h,j+1)),ss(lambda h,j:Q(h+1,j,j,h+1))]
 for P in T:print(s.factor(P),ave(P))
def beta(a,b):return s.Rational(factorial(a-1)*factorial(b-1),factorial(a+b-1))
def vol(P):
 val=0
 for (a,c,k),r in s.Poly(P,t,y,z).terms():
  if k%2:continue
  for j in range(a+1):
   for h in range(c+1):
    if (j+h)%2:continue
    deg=(j+h+k)//2
    mom=s.Rational(dfac(j+h-1)*dfac(k+1),dfac(2*deg+2)//2)
    b1=4+(a-j)+deg-5;b2=3+(c-h)+deg-5
    assert b1>0 and b2>0
    val+=r*(-1)**(c-h)*comb(a,j)*comb(c,h)*mom*beta(2+deg,5-deg)*beta(b1,b2)*(-180)
 return val
def vs():
 S1=ax(y,z,A);v=(y*D[0]+z*D[3])
 T1=[ax(t,z,tuple(sum(A[m]*eps(m,j,k) for m in range(3))/2 for j in range(3))) for k in range(3)]
 # indices h k p q pair. h=k, p=q; h=p,k=q; h=q,k=p
 U=sum(div(v*(sum(S1[p]*T1[h][p] for p in range(3))+sum(S1[h]*T1[k][k]+S1[k]*T1[k][h] for k in range(3))),h+1) for h in range(3))/15
 # second h=0. p=3 q=1 k=2; B tensor contracts v on i leg with shifted p and b on unshifted q.
 V=0
 for a in range(2):
  uu=[1-a,a];uu1=uu[::-1]
  P=X(L,uu);v=y*P[0]+z*P[3]
  S2=ax(t,-z,X(uu1,W)[1:])
  V+=i*(-1)**a*sum(eps(p,q,k)*S1[p]*A[k]*S2[q]*v for p,q,k in it.permutations(range(3)))/6
 Q=div(V,0)
 for p in [U,Q]:
  print(s.factor(p));print(vol(p))
if __name__=='__main__':
 qs();vs()
