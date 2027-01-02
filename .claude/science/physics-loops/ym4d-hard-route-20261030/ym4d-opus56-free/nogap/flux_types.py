# Twisted partition functions of Maxwell theory for one pair of dual planes (12;34) on L^4, for every type of
# embedding of the Z_2 centre symmetry. Flux classes (chi,M): 0=(0,0), a=(1,0), b=(0,1), c=(1,1).
# Lattice Z^2 with rectangular form A n1^2 + B n2^2, A = pi/y, B = pi y/4  (A*B = pi^2/4).
import numpy as np
from math import pi,exp
n=np.arange(-60,61)
def S(A,B):
    f=lambda c,par: np.exp(-c*n[(n%2)==par]**2.0).sum()
    return {(i,j):f(A,i)*f(B,j) for i in (0,1) for j in (0,1)}
def types(y):
    A=pi/y;B=pi*y/4;s=S(A,B)
    W0=s[0,0]
    out={}
    # (i) a=e1,b=e2,c=e1+e2   (ii) a=e1,c=e2,b=e1+e2   (iii) b=e1,c=e2,a=e1+e2
    for name,(a,b,c) in {'i':((1,0),(0,1),(1,1)),'ii':((1,0),(1,1),(0,1)),'iii':((1,1),(1,0),(0,1))}.items():
        Wa,Wb,Wc=s[a],s[b],s[c]
        d=W0+Wa
        out[name]=dict(M=(Wb+Wc)/d,k=(W0-Wa)/d,kM=(Wb-Wc)/d,z=d)
    return out
for y in (0.5,1.0,1.5,2.0,2.5,2.618,3.0,4.0,6.0):
    t=types(y)
    print("y=%.3f"%y," ".join("(%s) r_M=%.5f r_k=%.5f r_kM=%.5f |"%(k,v['M'],v['k'],v['kM']) for k,v in t.items()))
