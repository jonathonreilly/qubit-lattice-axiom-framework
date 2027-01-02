from port_flow import *
from math import sqrt
for h,u in [(17/80,.207),(.217,.214),(.22,.215),(.224,.22),(.23,.22)]:
 H,R,T=init(h)
 D=R*T
 A=D-h*h*G
 V=H[0]@A
 q=u*u*(2*H[0].sum()-1)*D[0].sum()
 c=2*u**4*M*((1+q)/(1-q))**2
 print('h,u,q,c',h,u,round(q,5),round(c,4))
 print('Hnorm, D*, V, price',np.linalg.norm(H[0]),np.linalg.norm(A[0]),np.linalg.norm(V), np.linalg.norm(V)**2*c)
 print('H R,T D rows D*, D*max, norm cap by schur',H[0].sum(),R[0].sum(),T[0].sum(),D[0].sum(),A[0].sum(),np.max(A[0]),np.linalg.norm(A[0])**2*H[0].sum()**2*c)
 print('top D*',Counter(np.round(A[0],6)).most_common(10))
 print('Vmax',np.max(V),'Hsum D*sum Vmax cap',H[0].sum()*A[0].sum()*np.max(V)*c)
