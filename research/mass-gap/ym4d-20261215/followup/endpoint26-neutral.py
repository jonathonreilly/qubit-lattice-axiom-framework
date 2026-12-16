#!/usr/bin/env python3
import numpy as np
# positive symmetric PSD transfer commuting with the Z2 flip; Z2 toy for exact group averaging.
T=np.array([[2.,.3,.4,.2],[.3,1.7,.2,.5],[.4,.2,2.,.3],[.2,.5,.3,1.7]])
U=np.eye(4)[[2,3,0,1]]
assert np.linalg.eigvalsh(T).min()>0
assert np.max(abs(T@U-U@T))<1e-12
P=(np.eye(4)+U)/2
A=np.linalg.matrix_power(T,3)
both=(A@P)**2
one=A*(A@P)
assert abs(both.sum()-np.trace(np.linalg.matrix_power(T,6)@P))<1e-10
assert abs(one.sum()-both.sum())<1e-10
assert np.max(abs(one/both.sum()-both/both.sum()))>1e-4
# Mark a local gauge-invariant diagonal, commutes with flip.
D=np.diag([1.,0.,1.,0.])
G=[np.eye(4),U]
two=sum(np.trace(T@g@T@D@T@h@T@D@T@T) for g in G for h in G)/4
single=sum(np.trace(T@T@D@T@g@T@D@T@T) for g in G)/2
assert abs(two-single)<1e-10
print('two-seam neutral endpoint kernel, one-seam countercontrol, local invariant mark relabel passed')
