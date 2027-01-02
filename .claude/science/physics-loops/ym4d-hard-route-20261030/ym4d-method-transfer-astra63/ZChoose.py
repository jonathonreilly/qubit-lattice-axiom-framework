from ZPair import *
from math import gcd,lcm
import json
import sympy as sy
def mat_choices(odd,fac=24):
 H,P,S=list(formMaps())[odd]
 if odd:P[-2,-2]=4;P[-1,-1]=24
 else:P[-2,-2]=4;P[-1,-1]=24
 A=H.homogeneous()
 if odd:F=H.force2()
 Q=Q1(0,rot(1,2))
 Qp=OPE5()
 code={}
 counts={}
 for k in ['012','divZ']:
  x=A[k]
  s=x.shape[1:]
  M=P@x.reshape(H.r,-1)
  e=fac if k=='012' else 1
  print('non-int',k,np.max(abs(e*M-np.rint(e*M))))
  for j in np.nonzero(np.linalg.norm(M,axis=0)>1.e-7)[0]:
   ii=np.unravel_index(j,s)
   val=np.rint(e*M[:,j]).astype('int64')
   g=gcd(*val)
   if k=='012':
    a,b,c=ii
    if odd:a,b=H.Y[a],H.X[b]
    ix=(0,int(a),int(b),int(c))
    cost=np.sum(np.abs(np.concatenate([Q[a],Q[b],Qp[a,b]]))>1.e-8)
    priority=(int(np.max(abs(Qp[a,b]))>1.e-8),int(cost))
   else:
    a,b,c,d=ii
    if odd:c=H.X[c]
    ix=(1,int(a),int(b),int(c),int(d))
    priority=(0,5+3*int(a==0)+3*int(b==0))
   k0=tuple((val//g)*np.sign(val[np.flatnonzero(val)[0]]))
   ordin=(np.count_nonzero(val), *priority,np.max(abs(val//g)),ix)
   row=(ordin,ix,val,F[k][ii] if odd else 0.)
   if k0 not in code or ordin<code[k0][0]:code[k0]=row
 vals=sorted(code.values())
 allrows=np.array([row[2] for row in vals])
 piv=sy.Matrix(allrows).T.rref()[1]
 assert len(piv)==H.r
 chosen=[vals[i] for i in piv]
 return chosen,S
def inverse(R):
 L=sy.Matrix(np.array([t[2] for t in R]))
 Inv=L.inv()
 out=[]
 for i in range(L.rows):
  d=lcm(*[int(x.q) for x in Inv[i,:]])
  out.append((d,[int(x*d) for x in Inv[i,:]]))
 return out
def sp(row):
 return [[int(i),int(row[i])] for i in np.where(abs(row)>1.e-8)[0]]
def choose(odd,fac):
 C,S=mat_choices(odd,fac)
 Inv=inverse(C)
 R=[]; q0=Q1(0,rot(1,2));a5=OPE5()
 for idx,(order,ip,val,f) in enumerate(C):
  typ=ip[0]
  if not typ:
   _,i,j,k=ip
   print('ward',idx,pair[i],pair[j],divmod(k,3),sp(val),f,Inv[-2][1][idx])
   q=sp(np.rint(fac*q0[i]));qb=sp(np.rint(fac*q0[j]));o=sp(np.rint(fac*a5[i,j]))
   for a in [q0[i],q0[j],a5[i,j]]:assert np.max(abs(a*fac-np.rint(a*fac)))<1.e-8
  else:
   _,i,j,k,l=ip
   print('divZ',idx,(i,j),pair[k],divmod(l,3),sp(val),f,Inv[-2][1][idx])
   q=qb=o=[]
  f0=round(float(f*96))
  assert abs(f0-96*f)<1.e-8
  R.append(dict(ip=ip,coef=val.tolist(),f=f0,qa=q,qb=qb,o=o))
 print('den',max(x for x,y in Inv),'num',max(abs(j) for x,y in Inv for j in y))
 print('target',Inv[-2])
 if odd:
  print('test',sum(v['f']*i*(1 if v['ip'][0] else fac) for v,i in zip(R,Inv[-2][1]))/(96*Inv[-2][0]))
 return dict(rows=R,inv=Inv,basis=S)
if __name__=='__main__':
 from pathlib import Path
 obj=[choose(i,12) for i in (0,1)]
 Path(__file__).with_name("ZRows.json").write_text(json.dumps(obj))
