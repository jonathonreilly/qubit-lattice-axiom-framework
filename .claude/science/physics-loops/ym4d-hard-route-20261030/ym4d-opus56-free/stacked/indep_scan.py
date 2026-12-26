import numpy as np
from indep import Q
# Q_t is a form in (a_1 a, al_1 al): only the angle between a and al, and x = a_1|a|/(al_1|al|) , |a|^2/|al|^2 matter.  Scan.
best={}
ts=[9]
for y in (.5,1,1.5,2,3,4,6,10):
    for g in (.5,.7,1,1.4,2,2.8,4,5.6,8):
        for z in (.5,1,1.5,2,3,4,6,10):
            if g*g*z<3*y*.5 or g*g*z>16*y: continue
            q=Q(ts,(1.,y),(g,-g*z))
            for t,v in enumerate(q):
                n=v/((1+y*y)*12+g*g*(1+z*z))**t
                if v<0 and (t not in best or n<best[t][0]): best[t]=(n,y,g,z)
for t in sorted(best): print(t,best[t])
