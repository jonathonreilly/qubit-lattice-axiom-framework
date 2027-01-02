from ZKRows import *
from ZilchRep import D, lift, Rp
import numpy as np, sympy as sy
A=np.zeros((6,16));A[3:]=D[0,:3]
B=np.zeros((6,16))
for i in range(3):B[3+i]=D[1,i]+D[i+1,0]
f=lambda Y:lift(Y)@Rp
C1=f(B);C2=f(A)
def listc(X,i):
 v=X[i]*12
 assert max(abs(v-np.rint(v)))<1.e-7
 return [[j,int(round(a))] for j,a in enumerate(v) if abs(a)>1.e-8]
def produce(stem):
 s=defns(stem)+chunk("Jet").replace('next (','nxt (')+pat()+chunk("Left")
 s+=r'''
def tilt (u j i : Nat) : Int :=
 if j ≤ 3 then 0 else
 if u == 0 then deriv 0 (sp j) i else deriv u (sp j) i+deriv (sp j) u i
'''
 def lin2(L,fmt):return lin(L,fmt)
 k=data[1]
 for i,t in enumerate(k['rows']):s+=f'def mrow{i} : Int := '+lin(t['coef'],lambda l:f'X {l}')+'\n'
 for i,t in enumerate(k['rows']):s+=f'def srow{i} : Int := '+str(t['f']*(1 if t['ip'][0] else 12))+'\n'
 for u,a,b,z,arr,goal in [(1,15,16,2,C1,sy.Rational(1)),(0,4,5,7,C2,sy.Rational(1,16))]:
  for i in [a,b]:
   s+=f'def y{i} : Terms := {terms(listc(arr,i))}\n'
   s+=check('jet'+str(i),f'brd y{i}=true ∧ sumT y{i} grade5 = 36*choices {pair[i]} (tilt {u})')
  # get integer values via direct evaluation
  from ZPair import formMaps
  H,P,m=list(formMaps())[1]
  E0=H.Ek();J0=H.Jk()
  d=H.grad(E0,2,H.cRot).reshape(H.r,84,H.nc,9)
  U=np.concatenate([d,J0],axis=1)
  t=P@(U[:,:,b,z]@arr[a]-U[:,:,a,z]@arr[b])*12
  assert np.max(abs(t-np.rint(t)))<1.e-7
  L=list(map(int,np.rint(t)))
  s+=f'def yr{u} : Int := '+lin(L,lambda j:f'X {j}')+'\n'
  s+=check('test'+str(u),f'applied y{a} {pair[b]} {pos(z)}-applied y{b} {pair[a]} {pos(z)} = yr{u}')
  # integer dual certificate
  Y=sy.Matrix([t['coef'] for t in k['rows']]);V=sy.Matrix([L])*Y.inv()
  from math import lcm
  den=lcm(*[int(x.q) for x in V])
  W=[int(x*den) for x in V]
  print(u,L,W,den)
  s+=check('inverse'+str(u),lin(W,lambda j:f'mrow{j}')+f' = {den}*yr{u}')
  s+=check('value'+str(u),'('+lin(W,lambda j:f'srow{j}')+f')*{goal.q} = ({den}:Int)*12*96*{goal.p}')
 emit(stem,s)
if __name__=='__main__':produce(sys.argv[1])
