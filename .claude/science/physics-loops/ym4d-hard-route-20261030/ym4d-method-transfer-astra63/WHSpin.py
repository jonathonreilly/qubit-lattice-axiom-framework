import sympy as s
from itertools import product
l0,l1,w0,w1=s.symbols('l0 l1 w0 w1')
l=[l0,l1];w=[w0,w1];ee=[[1,0],[0,1]]
def x(u,v):
 a,b=u;c,d=v
 return [-s.I*(a*d-b*c),a*c-b*d,s.I*(a*c+b*d),a*d+b*c]
X=x(l,w)
S=x(l,l)[1:]
def E(i,j,k):return (j-i)*(k-i)*(k-j)//2
def N(k,i,j):
 if i==0:return int(j==k+1)
 if j==0:return -int(i==k+1)
 return -E(i-1,j-1,k)
def iota(t,B):return s.expand(-sum((-1)**(i+j)*x(ee[1-i],ee[1-j])[t]*s.diff(B,l[i],w[j]) for i,j in product([0,1],repeat=2))/24)
h=lambda a,i,j:X[a]*S[i]*S[j]
def coef():
 B=[s.simplify(s.I*sum((-1)**j*x(l,ee[j])[i]*x(ee[1-j],w)[k+1]*N(k,i,t) for k,i,j in product(range(3),range(4),range(2)))) for t in range(4)]
 print('B',B,X,[s.simplify(b/x0) for b,x0 in zip(B,X)])
 r0,r1,r2=s.symbols('r0 r1 r2')
 ls=[]
 for k,i,j in product(range(4),range(3),range(3)):
  U=iota(k,X[0]**2*S[i]*S[j])
  if k==0:U-=r0*h(0,i,j)
  else:U-=r1*h(k,i,j)+r2*sum(E(k-1,i,a)*h(0,a,j)+E(k-1,j,a)*h(0,i,a) for a in range(3))
  ls+=s.Poly(U,l0,l1,w0,w1).coeffs()
 print('coef',s.solve(ls,(r0,r1,r2)))
if __name__=='__main__':coef()
