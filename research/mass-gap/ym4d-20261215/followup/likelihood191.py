"""IP191 likelihood control. Enumerate a positive transfer triple."""
import numpy as np

A = np.array([[.83,.18,.06],[.18,.69,.19],[.06,.19,.91]])
assert np.linalg.eigvalsh(A)[0]>0
A /= np.linalg.eigvalsh(A)[-1]
for j in (16,17,24):
    r, g = j//4, j//2
    K = [np.linalg.matrix_power(A,h) for h in range(2*j+1)]
    p = np.einsum('xy,yz,zx->xyz',K[r],K[g],K[2*j-r-g])/np.trace(K[-1])
    I = np.log(K[g][None,:,:]*np.diag(K[-1])[:,None,None]/
               (K[r+g][:,None,:]*K[2*j-r][:,:,None]))
    check = np.log(p*p.sum((1,2),keepdims=True)/
                   (p.sum(1,keepdims=True)*p.sum(2,keepdims=True)))
    assert np.max(abs(check-I))<1e-12
    assert abs((p*np.exp(-I)).sum()-1)<1e-12
    B = 2*np.log(A.max()/A.min())
    Q = (p*I).sum()
    assert 0<Q and abs(I).max()<=B
    assert (p*I**2).sum()<=2*(1+B)*Q
    assert abs((p*np.exp(-I/2)).sum()-1)>1e-9
    print(j,Q,(p*I**2).sum(),2*(1+B)*Q)
