from FlipForce import *
J=qf()
print('imag',np.max(abs(J.imag)))
print('D0',np.linalg.norm(J[0]-56/3*D[0,:3]),np.linalg.norm(J[0]+56/3*D[0,:3]))
for k in range(1,4):print(k,J[k].round(2))
E0,J0=gval()
dE=grad(E0[None,...],2,cRot)[0]
print('Tdiv',np.max(abs(np.einsum('vab,vbkn->akn',stress,dE))))
P=act()
for i in [1,2,3]:
 T=inv(P[0],rot(i,1+i%3),cRot)
 print('rotation 0',np.max(abs(T)))
 V=inv(P[1:],rot(i,1+i%3),cRot)+apply(P[1:],rot(i,1+i%3)[1:,1:].T,0)
 print('rotation 1',np.max(abs(V)))
