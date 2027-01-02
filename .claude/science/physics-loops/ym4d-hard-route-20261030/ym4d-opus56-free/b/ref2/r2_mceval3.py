# Resolution check of the second grid: 10 extra points in [1.6,2.75] for (2;3,3). (a) does the spline through the second grid predict them? (b) integral on the union grid.
import numpy as np, sys, math
R="(SSD)/Mac Storage/Work/Codex/ym4d/opus-free-b/work/ref2/"; sys.path.insert(0,R)
from r2_mcplan2 import nodes
from scipy.interpolate import CubicSpline
b,W=nodes()
def load(t): 
    A=np.loadtxt(R+"out/%s_2233.txt"%t,ndmin=2); X=np.loadtxt(R+"out/%s_2263.txt"%t,ndmin=2); return A[:,0],X[:,1]-2*A[:,1],np.hypot(X[:,2],2*A[:,2])
x,D,e=load("mc2"); u,Du,eu=load("mc3"); cs=CubicSpline(np.r_[0,x],np.r_[0,D])
rng=np.random.default_rng(1)
S=np.array([CubicSpline(np.r_[0,x],np.r_[0,D+e*rng.standard_normal(len(D))])(u) for _ in range(400)]).std(0)
for p,q,r,s in zip(u,Du,eu,S): print("beta %.2f: D = %.4f +- %.4f, spline of the second grid %.4f +- %.4f, difference %.4f (%.1f sigma)"%(p,q,r,cs(p),s,q-cs(p),(q-cs(p))/math.hypot(r,s)))
X=np.r_[x,u]; Y=np.r_[D,Du]; E=np.r_[e,eu]; o=np.argsort(X); X,Y,E=X[o],Y[o],E[o]
I=CubicSpline(np.r_[0,X],np.r_[0,Y]).integrate(0,4.2); sd=np.std([CubicSpline(np.r_[0,X],np.r_[0,Y+E*rng.standard_normal(len(Y))]).integrate(0,4.2) for _ in range(400)])
T=np.trapezoid(np.r_[0,Y],np.r_[0,X]) if hasattr(np,"trapezoid") else np.trapz(np.r_[0,Y],np.r_[0,X])
print("integral on [0,4.2]: Gauss-Legendre second grid %.4f +- %.4f ; spline on the union grid %.4f +- %.4f ; trapezoid on the union grid %.4f"%(W@D,math.sqrt(((W*e)**2).sum()),I,sd,T))
tail,dt=-0.0009,0.0153; P=1.28421
print("total (union grid) %.4f +- %.4f against log 2 + a_oo = %.5f : %.1f sigma ; prefactor %.3f +- %.3f"%(I+tail,math.hypot(sd,dt),P,(I+tail-P)/math.hypot(sd,dt),2*math.exp(I+tail-P),2*math.exp(I+tail-P)*math.hypot(sd,dt)))
