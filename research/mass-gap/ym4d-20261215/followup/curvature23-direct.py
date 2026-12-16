"""Finite transverse compression and actual stencil checks for DC23."""
import numpy as np
from scipy.special import ive
for theta in np.linspace(0,np.pi,33):
    v=np.array([1.,0,0,0]);w=np.array([np.cos(theta),np.sin(theta),0,0]);P=np.eye(4)-np.outer(v,v);Q=np.eye(4)-np.outer(w,w)
    assert abs(np.trace(P@Q)-(2+(v@w)**2))<1e-12
    assert np.trace(P@Q)>=2-1e-12
for t in [0.,.001,.1,1.,10.,100.,1000.,10000.]:
    var=.25 if t==0 else ive(2,t)/ive(1,t)/t
    assert (1+t)*var>.24
print('DC23 transverse projection overlap and normalized vMF transverse variance: pass')
for n in (4,5,6,10):
    rows=[];opposites=[]
    for j in (1,2,3):
        for sg in (-1,1):
            a=[0]*4;a[0]=1;b=a.copy();b[j]=sg%n;c=[0]*4;c[j]=sg%n
            x=tuple(a) if sg==1 else tuple(b)
            y=tuple([0]*4) if sg==1 else tuple(c)
            opp=(tuple(c),0)
            staples={(x,j),opp,(y,j)};rows.append(staples);opposites.append(opp)
    assert len(set(opposites))==6
    assert all(sum(o in row for row in rows)==1 for o in opposites)
print('DC23 second-link geometry preserves the other five staples at tested periods: pass')
