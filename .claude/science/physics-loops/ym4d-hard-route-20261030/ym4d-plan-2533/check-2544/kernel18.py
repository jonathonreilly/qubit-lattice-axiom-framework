"""Guide (row 2544). (a) kernel (18): W-average of e^{B theta}-1 for growing J. (b) strip bound (19) on random vectors."""
import numpy as np
from math import pi
C = 2.23   # B/K for defining SU(2): 6*beta/(1+log M) tends to 6*0.3715
c = 0.25   # cos^2(u/2)<=exp(-c min(u^2,1)) on [0,pi]
u = np.linspace(1e-6,pi,400001); print("c=1/4 admissible:", bool(np.all(np.cos(u/2)**2 <= np.exp(-c*np.minimum(u*u,1))+1e-15)))
Astar = 1+(C+1)*max(2,pi)/c
def avg(J):
    K = 2.0**J; th = np.exp(np.linspace(np.log(1e-4/(K*J**.5)),np.log(pi),400001)); lw = np.zeros_like(th); deg = K*J
    for j in range(J+1):
        m = J+np.ceil(Astar*K/2.0**j); deg += 2.0**j*m
        with np.errstate(divide='ignore'): lw += m*np.log(np.cos(2.0**j*th/2)**2)
    w = np.exp(lw)*np.sin(th)**2*th
    return np.sum(w*np.expm1(np.minimum(C*K*th,600)))/np.sum(w), deg/(K*J)
for J in (2,4,8,16,32,48): 
    e,dg = avg(J); print(f"J={J:2d}  sup|DR-1| <= {e:.4f}   times sqrt(J): {e*J**.5:.3f}   degree/(K J) = {dg:.1f}")
rng = np.random.default_rng(1); worst = 0; near = 0
for _ in range(4000):
    P = 240; width = int(rng.integers(1,20)); s = int(rng.integers(width+1,60)); x = np.arange(P)
    kind = rng.integers(3)
    v = np.exp(-np.abs(x-P//2)/rng.uniform(.5,60)) if kind==0 else rng.normal(size=P)*np.exp(-((x-P/2)/rng.uniform(2,60))**2) if kind==1 else np.exp(-np.floor(np.abs(x-P//2)/s)*rng.uniform(.05,2))*(np.abs((x-P//2+s//2)%s-s//2)<=width/2)
    v = v/np.linalg.norm(v); J = 1-v@np.roll(v,s); cs = np.cumsum(np.r_[v*v,v*v]); mass = max(np.max(cs[width:]-cs[:-width]), 0)
    worst = max(worst, mass**2-2*J)
    if J>0: near = max(near, mass**2/(2*J-J*J) if J<1 else 0)
print("max of Pi^2-2J over 4000 vectors:", round(worst,6), "  max of Pi^2/(2J-J^2) for J<1:", round(near,4))
