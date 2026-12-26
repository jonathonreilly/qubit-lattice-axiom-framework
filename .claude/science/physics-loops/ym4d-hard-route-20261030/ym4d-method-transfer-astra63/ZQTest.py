from ZilchForcing import *
# compute sphere flux for free bilinear Z on strength u 
# kernel K=-A(x,x)/|x|^6, derivative -2A_{cx} +6x_c A(x,x).
def mom(indices):
 s=np.bincount(indices,minlength=4)
 if np.any(s%2):return 0
 p=1
 for k in s:
  for j in range(1,k,2):p*=j
 for j in range(4,4+len(indices),2):p/=j
 return p
U4=np.array([mom(t) for t in it.product(range(4),repeat=4)]).reshape((4,)*4)
U6=np.array([mom(t) for t in it.product(range(4),repeat=6)]).reshape((4,)*6)
def qflux(v,G):
 # Z_{abc} = 1/3 (t_ab * derivative_c + ...)
 ZA=np.zeros((4,4,4,4,6,6)) # raw,c derivative,p on derivative,q other
 ZA[:,:,:, :, :3,3:]=np.einsum('abij,cd->abcdij',tmap,np.eye(4))
 ZA[:,:,:, :, 3:,:3]=-ZA[:,:,:,:,:3,3:].swapaxes(-1,-2)
 ZA=(ZA+ZA.transpose(1,2,0,3,4,5)+ZA.transpose(2,0,1,3,4,5))/3
 H=np.einsum('abcdpq,cm->amdpq',ZA[:,v:v+1],G)
 # if contraction p then derivative of kernel times y·D_q, if q then kernel times D_{dp}
 return ( -2*np.einsum('amdpq,pudk,amkl,lqi->ui',H,K0,U4,D,optimize=True)+
           6*np.einsum('amdpq,pujk,amdjkl,lqi->ui',H,K0,U6,D,optimize=True)-
           np.einsum('amdpq,qujk,amjk,dpi->ui',H,K0,U4,D,optimize=True))
if __name__=='__main__':
 for v in range(4):
  G=rot(1,2)
  Q=qflux(v,G)
  H=-Frot(G)@D[v]-np.einsum('i,ijk->jk',G[:,v],D)/2
  H[3:]*=-1
  L=D.reshape(4,-1)
  def mod(A):
   c=np.linalg.lstsq(L.T,A.ravel(),rcond=None)[0]
   return A.ravel()-c@L,c
  print(v,np.linalg.norm(Q),np.linalg.norm(H),np.linalg.norm(mod(Q)[0]-mod(H)[0]),mod(Q-H)[1],(mod(Q)[0]@mod(H)[0])/np.linalg.norm(mod(H)[0])**2)
