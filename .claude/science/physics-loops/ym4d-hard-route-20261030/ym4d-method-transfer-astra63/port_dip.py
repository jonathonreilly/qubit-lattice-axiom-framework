import port_flow as p
import numpy as np
def follow(h,u,hb=None):
 H,R,T=p.init(h,hb)
 N=H-np.eye(p.M)
 print('target',h,u,hb,'bare merge',*[float(np.sum(A[0]*B[0])) for A,B in [(R,T),(R,N),(T,N)]])
 # translation symmetric, decompose copies into plus and minus sectors
 A=[(x,x) for x in [R,T]]+[(2*H-np.eye(p.M),-np.eye(p.M))]
 cur=A
 for q in range(24):
  nex=[]
  stages=[]
  for a in range(3):
   row=[]
   for s in range(2):
    U,V=cur[(a+1)%3],cur[(a+2)%3]
    P=(U[0]*V[s]+U[1]*V[1-s])*.5
    z=cur[a][s]
    row.append(A[a][s]+u*u*A[a][s]@P@z)
    if s==0:
     stages += [float(P[0].sum()),float(z[0].sum()),float(z[0,0])]
   nex.append(row)
  cur=nex
  if q in [0,1,2,3,5,10,20,23] or max(stages)>30:print('iter',q,*(round(x,4) for x in stages))
  if max(stages)>30:break
for h,u in [(.20637847,)*2,(.2125,.2064),(.22,.212)]:follow(h,u)
