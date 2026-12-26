from ZilchForcing import *
from ZQTest import U4,U6,mom
from math import comb
from functools import lru_cache
TA=np.zeros((4,2,2),dtype=complex)
TA[0]=[[0,-1j],[1j,0]]
TA[1]=[[1,0],[0,-1]]
TA[2]=[[1j,0],[0,1j]]
TA[3]=[[0,1],[1,0]]
def X(l,w):return np.einsum('aij,i,j->a',TA,l,w)
def u(j,d):return np.array([1,np.exp(2j*np.pi*j/(d+1))])
def dual(x):return np.array([x[1],-x[0]])
def S(l):return X(l,l)[1:]
def poly(a,b,f):
 m=np.array([[f(u(i,a),u(j,b)) for j in range(b+1)]for i in range(a+1)])
 z=np.fft.fft2(m,axes=(0,1))/((a+1)*(b+1))
 z[abs(z)<1.e-9]=0
 return z
def fct(l,w): # e_h * x_d x_e
 return np.einsum('h,d,e->hde',X(dual(l),dual(w)),np.r_[0,S(dual(l))],np.r_[0,S(dual(l))])
F=poly(5,1,fct)
for i in range(6):F[i]/=comb(5,i)
def ymat():
 # Q(v,h)[i',j'] contraction n_v times projection of Y onto f
 L=np.zeros((7,3,4,4,4,4),dtype=complex)
 for i,j in product(range(7),range(3)):
  for z,w in product(range(2),repeat=2):
   k,l=i-z,j-w
   if not (0<=k<6 and 0<=l<2):continue
   factor=(i if z else 6-i)*(j if w else 2-j)
   V=TA[:,1-z,1-w]*((-1)**(z+w))
   L[i,j]-=factor*np.einsum('v,hde->vhde',V,F[k,l])/24
 return L
def Hmat(h):
 def ff(l,w): # parameter of highest [5,1] coefficient, derivative, three legs [D_v F_i,F_j] F_k
  a=S(l);d=X(l,w)
  T=np.zeros((4,6,6,6),dtype=complex)
  if h==1:T[:,:3,:3,:3]=np.einsum('v,i,l,ljk->vijk',d,a,a,E)/2
  else:
   U=np.eye(2)
   for q in [0,1]:
    e=U[q]; t=U[1-q]
    T[:,:3,:3,3:]+=(-1)**q*np.einsum('v,i,j,k->vijk',X(l,e),a,a,X(t,w)[1:])
  return T
 return poly(5,1,ff)
def hf(h):return np.einsum('abhde,abvijk->hdevijk',F,Hmat(h))
@lru_cache(None)
def M8():
 return np.array([mom(t) for t in it.product(range(4),repeat=8)]).reshape((4,)*8)
def qf():
 L=ymat()
 # separate to simplify poly extraction.
 A=poly(6,2,lambda l,w:np.einsum('p,abpj,c,d,i->abcdij',S(l),tmap,X(l,w),X(l,w),S(l)))
 # reuse A: second term uses d=k for the linear derivative instead.
 Q2=-48*np.einsum('ABvhde,ABpqstij,vdepqstk->hijk',L,A,M8(),optimize=True)
 Q1=-16*np.einsum('ABvhde,ABpqskij,vdepqs->hijk',L,A,U6,optimize=True)
 J=np.einsum('hijk,kil->hjl',Q2+Q1,D[:,:3,:])
 # h parameter, j b_j input, l derivative of a output
 return J
if __name__=='__main__':
 print('max check')
 for i in range(2):
  l=u(i+1,6);w=u(i+1,2)
  print(np.max(abs(np.einsum('i,abij,b->ja',S(l),tmap,X(l,w)))))
 for h in [1,2]:print(h,np.max(abs(hf(h))),np.max(abs(hf(h).imag)))
 J=qf()
 print('Q',np.max(abs(J)))
 for h in [0,3]:print(h,np.round(J[h,:,:8],5))
