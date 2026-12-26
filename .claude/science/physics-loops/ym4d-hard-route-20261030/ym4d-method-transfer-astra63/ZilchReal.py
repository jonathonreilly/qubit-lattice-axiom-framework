from ZilchTrial import *
P=np.diag([1.,-1.,0])
Q=np.diag([1.,1.,-2.])
x=np.array([[0,0,0,0],[1,0,0,1],[0,0,0,1]])
G,Y=differentiate(x)
print(np.einsum('ab,cd,ef,abcdef',P,P,Q,G))
for l in range(3):
 T=Y[l]
 W=np.moveaxis(T,(2*l+1,2*l+2),(1,2))
 T=np.einsum('kabcdef,cd,ef->kab',W,P,P if l==2 else Q)
 print(np.rint(8*T).astype(int))
 H=np.tensordot(build(-1 if l==2 else 1),T,axes=([2,3,4],[0,1,2]))
 print(np.rint(8*H).astype(int))
