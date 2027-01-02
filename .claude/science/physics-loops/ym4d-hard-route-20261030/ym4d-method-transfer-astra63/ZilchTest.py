from ZilchTrial import *
r=np.array([1.,1.,.4,-2.3])
for s in [1,-1]:
 X=np.array([evt(r+1e-6j*t,s,'free').imag*1e6 for t in np.eye(4)])
 print(np.einsum('aak->k',X[1:]),X[0]-s*np.einsum('aij,ijb->ab',E,X[1:]))
 a=np.array([1.,3.,4.])
 T=X[:,:,0]
 G=T[:,:,None]*a[None,None,:]+T[:,None,:]*a[None,:,None]
 B=T[1:,2]-T[3,:]
 print('direct',B[:,None]*a+a[:,None]*B)
 print('map',np.einsum('ijklm,klm->ij',build(s),G))
