# G5: chessboard step behind (K15), exact in two dimensions. SU(2) on an N x N torus:
#   Z = sum_j c_j^V, c_j = int w(U) chi_j(U) dU / (j+1);  marking a plaquette by the event |1-P|>h replaces c_j by c_j^E.
# One marked plaquette: prob = sum c_j^(V-1) c_j^E / Z ; all marked: sum (c_j^E)^V / Z.  In 2D the inequality is Hoelder's.
import numpy as np
x,wq=np.polynomial.legendre.leggauss(4000); phi=(x+1)*np.pi/2; wq=wq*np.pi/2*(2/np.pi)*np.sin(phi)**2
J=np.arange(0,160); chi=np.sin(np.outer(phi,J+1))/np.sin(phi)[:,None]/(J+1)
print("%6s %3s %6s %12s %12s %8s   explicit 2D bound"%("beta","N","h","P(one)","root(all)","ok"))
bad=0
for beta in (1.0,4.0,16.0,64.0):
    w=np.exp(beta*(np.cos(phi)-1)); c=(wq*w)@chi
    for N in (2,4,6):
        V=N*N; Z=np.sum((c/c[0])**V)
        for h in (0.3,0.7,1.2):
            ev=(2-2*np.cos(phi))>h*h; ce=(wq*w*ev)@chi
            one=np.sum((c/c[0])**(V-1)*ce/c[0])/Z; allp=(np.sum((ce/c[0])**V)/Z)**(1/V)
            c0=(2/np.pi)*(0.5-np.sin(2)/4); expl=c0**-2*beta**3*np.exp(8)*np.exp(-beta*h*h/2)
            ok=one<=allp*(1+1e-10) and one<=expl; bad+=not ok
            if N==4: print("%6.1f %3d %6.2f %12.4e %12.4e %8s   %.3e"%(beta,N,h,one,allp,ok,expl))
print("violations:",bad)
c0=(2/np.pi)*(0.5-np.sin(2)/4); print("cap constant c_0 = %.4f (minimum over beta>=1 is at beta=1); 4D constant C = c_0^-4 e^48 = %.2e"%(c0,c0**-4*np.exp(48)))
print("\nscale reached by (K17): r = largest even integer <= (beta/(262144 log beta))^(1/4), log(1/a) = beta/(11/(3 pi^2))")
for lb in (8,9,10,12,13,15,20,30):
    b=10.0**lb; q=(b/(262144*np.log(b)))**0.25; r=int(q)//2*2
    if r>=2: print("  beta=1e%-3d r=%-8d theta=449/r^2=%-10.3g log10(1/a)=%.3g   P(A_z) exponent: beta^-17"%(lb,r,449/r**2,b/(11/(3*np.pi**2))/np.log(10)))
    else: print("  beta=1e%-3d r<2, not in range"%lb)
