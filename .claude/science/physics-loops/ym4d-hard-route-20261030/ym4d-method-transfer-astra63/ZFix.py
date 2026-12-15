from ZBdry import *
import ZilchForcing as ZF
A0=K0
u=np.einsum('pqd,rst->pqrsdt',A0[:,:,:,0],A0[:,:,0,:1])[...,0]
v=u-u.transpose(2,3,0,1,4)
ZF.L=L-v/16
if __name__=='__main__':
 A=homogeneous();F=force2()
 test(A,F)
 report({k:A[k] for k in ['012','divZ','divT']})
