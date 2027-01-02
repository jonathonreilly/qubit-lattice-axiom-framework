from pricetest import *
for x in (.2033,.208,.21,.211):
 print('speed',x,'radius',cap(.85,x),'48x^6',48*x**6)
 for t in (.5,.51,.52,.53,.54,.55,.56,.57,.58,.59,.6,.61,.62,.63,.64,.65,.66,.67,.68,.69,.7,.71,.72,.73,.74,.75):
  w,delta,a,b,z=par(x,t)
  mat=np.array([[1,4,0,0,0,0],[2*b,2*b,1,0,0,0],[2*a,2*a,0,1,0,0],[2*b,2*b,0,0,1,0],[2,3,0,0,0,0],[2,2,0,0,0,1]])
  print(t,'%.6f %.4g %.4g'%(max(np.linalg.eigvals(mat).real)*x,w,1/max(np.linalg.eigvals(mat).real)))
 for r in (8,9,10,11,12,13,14,16,18,20,22,24,30,36,39):
  Us,Cs,Js,Z0,F,G,Q=short(x,r)
  print('r %d U %.5f C %.5f Z %.6f Q %.6f F %.6f M %.6f N %.6f'%(r,Us,Cs,Z0,Q,sum(F),2*col(0,r)*x**(2*r),2*col(2,min(r,24))*x**(2*min(r,24))))
