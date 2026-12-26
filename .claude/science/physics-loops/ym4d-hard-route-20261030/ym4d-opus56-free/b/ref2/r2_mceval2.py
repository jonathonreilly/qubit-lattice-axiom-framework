# Second evaluation of the Monte Carlo test of Lemma W3 (grid resolving the bump), n=2, real 4D SU(2) Wilson theory with the (1,2) twist.
# int_0^oo [<S>_{2x,y} - 2<S>_{x,y}] d beta = 2 log Z^{12}(x,y) - log Z^{12}(2x,y) at beta = oo  ->  log 2 + a_oo(x;y)  by Lemma W3.
# [0,4.2]: Gauss-Legendre (3+22 nodes, files mc2_*). [4.2,oo): fit D = c2/b^2+c3/b^3+c4/b^4 to the first-grid nodes with b>4 (files mc_*), as in the 1/beta expansion.
import numpy as np, sys, math, os
R="(SSD)/Mac Storage/Work/Codex/ym4d/opus-free-b/work/ref2/"; sys.path.insert(0,R)
from r2_mcplan2 import nodes
def predict(x,y,n=2):
    al=((0,1),(1,0),(1,1)); om=[]
    for a1,a2 in al:
        for k1 in range(n):
            for k2 in range(n):
                for k4 in range(y):
                    s=sum(4*math.sin(p/2)**2 for p in (math.pi*(2*k1+a1)/n,math.pi*(2*k2+a2)/n,2*math.pi*k4/y)); om.append(2*math.asinh(math.sqrt(s)/2))
    g=lambda t:-2*sum(math.log(1-math.exp(-t*o)) for o in om); return 2*g(x)-g(2*x)
b,W=nodes()
def ev(tag_s,tag_b,x,y):
    A=np.loadtxt(R+"out/mc2_%s.txt"%tag_s,ndmin=2); X=np.loadtxt(R+"out/mc2_%s.txt"%tag_b,ndmin=2)
    if len(A)<25 or len(X)<25: print(tag_s,tag_b,"incomplete",len(A),len(X)); return
    assert np.allclose(A[:,0],b) and np.allclose(X[:,0],b)
    D=X[:,1]-2*A[:,1]; e=np.hypot(X[:,2],2*A[:,2]); I=W@D; dI=math.sqrt(((W*e)**2).sum())
    a=np.loadtxt(R+"out/mc_%s.txt"%tag_s); q=np.loadtxt(R+"out/mc_%s.txt"%tag_b); s=a[:,0]>4; B=a[s,0]; d=q[s,1]-2*a[s,1]; de=np.hypot(q[s,2],2*a[s,2])
    M=np.vstack([B**-2,B**-3,B**-4]).T; w=1/de**2; C=np.linalg.inv((M*w[:,None]).T@M); p=C@((M*w[:,None]).T@d); v=np.array([1/4.2,1/(2*4.2**2),1/(3*4.2**3)]); t=v@p; dt=math.sqrt(v@C@v); chi=(((M@p-d)/de)**2).sum()
    T=I+t; dT=math.hypot(dI,dt); P=math.log(2)+predict(x,y)
    print("(2;%d,%d): [0,4.2] %.4f +- %.4f, tail %.4f +- %.4f (chi2 %.1f/%d), total %.4f +- %.4f ; Lemma W3: %.5f ; diff %.4f (%.1f sigma) ; prefactor %.3f +- %.3f (Lemma W3: 2)"%(x,y,I,dI,t,dt,chi,len(d)-3,T,dT,P,T-P,(T-P)/dT,2*math.exp(T-P),2*math.exp(T-P)*dT))
    # resolution check: compare with a cubic spline through the same points on [0,4.2]
    from scipy.interpolate import CubicSpline
    cs=CubicSpline(np.r_[0,b],np.r_[0,D]); print("    spline integral on [0,4.2]: %.4f ; peak D = %.3f at beta = %.3f"%(cs.integrate(0,4.2),D.max(),b[D.argmax()]))
    print("    D:"," ".join("%.2f:%.3f"%(u,z) for u,z in zip(b,D)))
if __name__=="__main__":
    print("predictions log2+a_oo:",[(x,y,round(math.log(2)+predict(x,y),5)) for x,y in ((2,2),(3,3))])
    for r in (("2222","2242",2,2),("2233","2263",3,3)):
        try: ev(*r)
        except Exception as ex: print(r,"not ready:",type(ex).__name__,ex)
