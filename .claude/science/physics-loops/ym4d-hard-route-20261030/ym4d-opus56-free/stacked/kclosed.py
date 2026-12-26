import numpy as np, sys
from scipy.integrate import quad
sys.path.insert(0,'work')
from kt_outer import Kouter
f=lambda w: w**4*(np.sinh(w)/w-1)*(2*np.cosh(w)**2+1)/np.sinh(w)**5 if w>1e-3 else w/2
v,e=quad(f,0,60,limit=200); print("closed form K(1/2) = -(pi/8) int =",-(np.pi/8)*v," vs numerical",Kouter(.5)+np.pi/32)
# time average of K(t) should vanish
x,W=np.polynomial.legendre.leggauss(24); ts=.5*(x+1)
print("time average of K(t):",sum(.5*w*(Kouter(t,n=120)+np.pi/32) for t,w in zip(ts,W)))
