# Strong coupling, twisted box 3 x 1^3: Cov(E(x*),B(0)) = c beta^2 + O(beta^3), c = (1/2) k4(E,B,S,S) at beta = 0 (Haar measure). Prediction c = -6/256 = -0.0234375 (twist), +0.0234375 (periodic).
import numpy as np
rng=np.random.default_rng(5)
def rq(n): q=rng.normal(size=(4,n)); return q/np.sqrt((q*q).sum(0))
def mul(x,y): a,b,c,d=x; e,f,g,h=y; return np.array([a*e-b*f-c*g-d*h,a*f+b*e+c*h-d*g,a*g-b*h+c*e+d*f,a*h+b*g-c*f+d*e])
def dot(x,y): return (x*y).sum(0)
res={-1:[],1:[]}
for it in range(120):
    n=250000; U=[[rq(n) for j in range(3)] for t in range(3)]; h=rq(n)
    PE=np.zeros((3,n))
    for t in range(3):
        for j in range(3): PE[t]+=dot(U[t][j],U[t+1][j]) if t<2 else dot(mul(U[2][j],h),mul(h,U[0][j]))
    PB=np.array([sum(dot(mul(U[t][i],U[t][j]),mul(U[t][j],U[t][i])) for i in range(3) for j in range(i+1,3)) for t in range(3)])
    for eta in (-1,1):
        E=-PE[1]; B=-eta*PB[0]; S=-PE.sum(0)-eta*PB.sum(0)
        e,b,s=E-E.mean(),B-B.mean(),S-S.mean(); res[eta].append(.5*((e*b*s*s).mean()-(e*b).mean()*(s*s).mean()-2*(e*s).mean()*(b*s).mean()))
for eta in res: r=np.array(res[eta]); print("eta = %+d: c = %.5f +- %.5f   (prediction %+.5f)"%(eta,r.mean(),r.std()/np.sqrt(len(r)-1),eta*6/256))
