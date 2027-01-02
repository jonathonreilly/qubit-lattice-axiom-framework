"""Row 2595 guide (floating point, never a proof step): compression (row 1624) against transport (check.md 8.3).
One soft pair-coupled block plus n spectator modes.  Exact finite matrices.
Model: soft mode = two-level system with r^m = 0.6 whose speed is s; each spectator = hard oscillator whose width
changes with beta (free mode, K_beta(x,y)=sqrt(beta)K_1(sqrt(beta)x,sqrt(beta)y)), q=exp(-m w)=0.01.
E[N^2] for: raw score, compressed score Q dK Q / K, transported score.  Spectators must not enter an estimate of s."""
import numpy as np
q=0.01; r=0.6; s=1.0
x,wt=np.polynomial.hermite_e.hermegauss(40); wt=wt/wt.sum()
X,Y=np.meshgrid(x,x,indexing="ij"); W=np.outer(wt,wt)
p=np.exp(-(q*q*(X*X+Y*Y)-2*q*X*Y)/(2*(1-q*q)))/np.sqrt(1-q*q)          # Mehler ratio K/(Omega Omega), one spectator
score=0.5-( (X*X+Y*Y)*(1+q*q)-4*q*X*Y )/(4*(1-q*q))                    # d/dbeta log K at beta=1 (K normalised to top eigenvalue 1)
E=lambda f:(W*p*f).sum()
print("spectator: E[score]=%.1e, E[score^2]=%.4f (hand value at q=0: 1/4)"%(E(score),E(score**2)))
f1=np.array([1.,-1.]); P2=lambda a,b:1+r*a*b                             # soft pair ratio on {+-1}^2, weights 1/4
A,B=np.meshgrid(f1,f1,indexing="ij"); pi2=0.25*P2(A,B); soft=s*A*B/P2(A,B)
print("transported score: E[N^2] = %.4f for every n (spectators drop out)"%((pi2*soft**2).sum()))
g=(W*p*score).sum(1)/wt                                                # E[score | X]
# compressed score with n spectators: N_Q = soft + sum_j score_j - sum_j (g(X_j)+g(Y_j))/(P_soft prod_j p_j)
ex=lambda f:(W*p*f).sum(); G=g[:,None]+g[None,:]
a11=ex(score**2); a12=(W*score*G).sum(); g2=(W*G**2/p).sum(); gg=(W*G).sum(); i1=(W/p).sum()
Einv=(0.25/P2(A,B)).sum()                                              # sum over soft pair of pi2/P^2
for n in (0,1,10,100,1000):
    # independent spectators; cross terms between different j vanish because E[score]=0 and int G=0
    v=(pi2*soft**2).sum()+n*(a11-2*a12+g2*Einv*i1**(max(n-1,0)))
    raw=(pi2*soft**2).sum()+n*a11
    print("n=%-5d raw %.3f   compressed %.3f   transported %.3f"%(n,raw,v,(pi2*soft**2).sum()))
