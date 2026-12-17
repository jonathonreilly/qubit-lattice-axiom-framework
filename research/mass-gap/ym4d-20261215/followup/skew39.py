"""Exact same-family control for NT39. OpenAI GPT-6.3 Astra max, tensorcritic.
Periodic Z2 gauge theory on 4 x 4 x 1 with counting weights 5 and 4
on positive and negative plaquettes. The long directions are i and j.
Gauge links within the 4 x 4 torus and the third-direction self-loop
spins decouple. This finite control does not test the SU(2) dynamics.
"""
from itertools import product
from math import prod
import numpy as np
n=4
Q=list(product((-1,1),repeat=n))
def mat(f):
    return np.array([[f(a,b) for b in Q] for a in Q],dtype=object)
def weight(x,y): return 4+int(x==y)
def char(x,y): return 1+int(x==y)
# On one z=i+j layer use k=i. Edges a and b advance k by one and zero.
# The two-link paths at the lower and upper boundary use the two pair entries.
# Sum_u char(x,u)*char(u,y) = weight(x,y), an exact positive feature split.
pairs=[(tuple(a[k]*b[(k+1)%n] for k in range(n)),tuple(a[k]*b[k] for k in range(n))) for a,b in product(Q,repeat=2)]
def K(x,y,m):
   return sum((t[0] if m else 1)*prod(char(x[k],s[k])*char(y[k],t[k]) for k in range(n)) for s,t in pairs)
def T(a,b,m):
   return sum((a[0]*b[0]*s[0]*s[1] if m else 1)*prod(weight(a[k]*b[k],s[k]*s[(k+1)%n]) for k in range(n)) for s in Q)
# G and H are the diagonal one-level gauge and spin kernels.
# U and V are the axis-j transfers. S corrects the tangential closure.
G=mat(lambda x,y:K(x,y,False))
D=G@G.T
U=mat(lambda x,y:T(x,y,False))
H=mat(lambda x,y:prod(weight(x[k],y[k])*weight(x[k],y[(k+1)%n]) for k in range(n)))
E=H@H.T
V=mat(lambda x,y:prod(weight(x[k],y[k])*weight(x[k],x[(k+1)%n]) for k in range(n)))
S=mat(lambda x,y:int(x==y[n//2:]+y[:n//2]))
Z=np.trace(U@U@U@U)*np.trace(V@V@V@V)
W=np.trace(D@D)*np.trace(E@E)
bound=(np.trace(U@U)*np.trace(V@V))**2
print('ordinary/unshifted/bound',Z,W,bound)
assert Z==np.trace(D@D@S)*np.trace(E@E@S)<W<=bound
# In the first two-level slab insert the ij plaquette at (0,0) by
# marking its two paths separately. Multiply by two transverse loops.
G0=mat(lambda x,y:K(x,y,True))
D0=G0@G0.T
U0=mat(lambda x,y:T(x,y,True))
# Separation (1,1) distinguishes the two closures.
E0=mat(lambda x,y:x[0]*y[0])*E
V0=mat(lambda x,y:x[0]*y[1])*V
M=np.trace(U0@U@U@U)*np.trace(V0@V@V@V)
N=np.trace(D0@D@S)*np.trace(E0@E@S)
B=np.trace(D0@D)*np.trace(E0@E)
print('marked ordinary/twisted/untwisted',M,N,B)
assert M==N!=B

# The first attempt with separation (2,0) fails as a perturbed control.
# Its marked integral is insensitive to the shift on this geometry.
E1=mat(lambda x,y:x[0]*y[1])*E
V1=mat(lambda x,y:x[0]*x[2])*V
M1=np.trace(U0@U@U@U)*np.trace(V1@V@V@V)
N1=np.trace(D0@D@S)*np.trace(E1@E@S)
B1=np.trace(D0@D)*np.trace(E1@E)
assert M1==N1==B1
print('axial negative control failed to discriminate',M1)
