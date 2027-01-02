# Test of Lemma W3 (prefactor, power of beta, determinant) on the real 4D SU(2) theory with the (1,2) twist, n=2.
# a^{12}(x;y) = 2 log Z^{12}(x,y) - log Z^{12}(2x,y) = int_0^oo [<S>_{2x,y} - 2<S>_{x,y}] d beta  ->  log 2 + 2 g_oo(x;y) - g_oo(2x;y)
# (log 2 = one factor 2 = 4 orbits x 1/2 for the stabiliser; Z^{12} ~ 2 e^{c|L|}/det Delta).
import numpy as np, sys, math
sys.path.insert(0,"(SSD)/Mac Storage/Work/Codex/ym4d/opus-free-b/work/ref2")
from r2_mcplan import nodes
O="(SSD)/Mac Storage/Work/Codex/ym4d/opus-free-b/work/ref2/out/"
b,W=nodes()
def ev(small,big,target,name):
    A=np.loadtxt(O+small); X=np.loadtxt(O+big); n=min(len(A),len(X))
    if n<24: print(name,"incomplete:",n,"of 24 lines"); return
    assert np.allclose(A[:22,0],b) and np.allclose(X[:22,0],b)
    D=X[:,1]-2*A[:,1]; e=np.sqrt(X[:,2]**2+4*A[:,2]**2)
    I=(W*D[:22]).sum(); err=math.sqrt(((W*e[:22])**2).sum())
    # tail beyond 60: beta^2 D ~ c + d/beta, weighted fit at beta >= 33
    B=A[:,0]; s=B>=33; y=B[s]**2*D[s]; w=1/(B[s]**2*e[s]); M=np.vstack([np.ones(s.sum()),1/B[s]]).T
    C=np.linalg.inv((M*w[:,None]**2).T@M); p=C@((M*w[:,None]**2).T@y); v=np.array([1/60,1/7200]); t=v@p; te=math.sqrt(v@C@v)
    # check of the leading behaviour: beta*D -> 0 (the power of beta cancels), and beta<S> -> (9/2)|L|
    print("%s: int_0^60 = %.4f +- %.4f, tail = %.4f +- %.4f, total = %.4f +- %.4f ; predicted log 2 + a_oo = %.5f ; difference %.4f (%.1f sigma)"%(name,I,err,t,te,I+t,math.hypot(err,te),target,I+t-target,(I+t-target)/math.hypot(err,te)))
    print("   exp(total - a_oo) = %.3f (Lemma W3: 2)"%math.exp(I+t-target+math.log(2)))
ev("mc_2222.txt","mc_2242.txt",3.10729,"(n;x,y)=(2;2,2)")
ev("mc_2233.txt","mc_2263.txt",1.28421,"(n;x,y)=(2;3,3)") if __import__("os").path.exists(O+"mc_2233.txt") else print("(2;3,3) not started")
