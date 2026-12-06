# Guide: finest-shell first-order coefficient of one plaquette vertex (owner share), infinite lattice.
# ||delta_R vhat_p||^2 = E vhat(a)^2 - E vhat(a_<)^2, E[det X det Y] = 6 det(M_XY) (colour-iid Gaussians).
import numpy as np
from itertools import combinations
from common import plaq_links, S, sub
from green import G
def cov(l1,l2,drop):
    (x,m),(y,n)=l1,l2
    if m!=n: return 0.0
    d=sub(x,y); return G(d) - (drop if d==(0,0,0,0) else 0.0)
def Ev2(L,drop):
    tri=[( -0.5*S[i]*S[j]*S[t], (L[i],L[j],L[t])) for i,j,t in combinations(range(4),3)]
    tot=0.0
    for c1,X in tri:
        for c2,Y in tri:
            M=np.array([[cov(x,y,drop) for y in Y] for x in X]); tot+=c1*c2*6*np.linalg.det(M)
    return tot
L=plaq_links((2,2,0,0),0,1)
full=Ev2(L,0.0); coarse=Ev2(L,1/16)
print("E vhat_p^2 (all levels) = %.6f, (coarser than finest) = %.6f, finest-shell part ||delta_R vhat_p||^2 = %.6f, norm = %.4f"%(full,coarse,full-coarse,np.sqrt(full-coarse)))
