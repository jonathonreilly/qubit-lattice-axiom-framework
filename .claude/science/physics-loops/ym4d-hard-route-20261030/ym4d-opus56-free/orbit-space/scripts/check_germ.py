# Theorem 8 (f): the scalar part A of the repaired potential V' against A0 = j sum_<xy>(pi^2/4 - phi_x phi_y), on X = (Z/4)^3.
# a_x=(j/2) sum_{y~x}(pi^2/4-phi_x phi_y); kap_x = 1 if all 1-u in the star of x are <= eta, 0 if one is >= 2 eta; A = sum_x[(1-kap_x)(a_x+eta)+kap_x t(1-u_x)]
import random
from math import pi,cos,sqrt,acos
random.seed(3); M=4; D=3; j=0.45; t=4.0
X=[(a,b,c) for a in range(M) for b in range(M) for c in range(M)]
nb={x:[tuple((x[i]+(d if i==k else 0))%M for i in range(3)) for k in range(3) for d in (1,-1)] for x in X}
def terms(th,eta):
    ph={x:th[x]-pi/2 for x in X}; u={x:cos(th[x]) for x in X}
    A=A0=0.0
    for x in X:
        a=(j/2)*sum(pi*pi/4-ph[x]*ph[y] for y in nb[x])
        w=max([1-u[x]]+[1-u[y] for y in nb[x]])
        k=min(1.0,max(0.0,2-w/eta))
        A0+=a; A+=(1-k)*(a+eta)+k*t*(1-u[x])
    return A,A0,sum(t*(1-u[x]) for x in X),max(1-u[x] for x in X)
for eta in (1e-1,1e-2,1e-3,1e-4):
    thm=acos(1-2*eta); worst=0.0; germ=True; pos=True
    for trial in range(400):
        mode=trial%4
        if mode==0: th={x:random.uniform(0,pi) for x in X}
        elif mode==1: th={x:random.uniform(0,thm) for x in X}
        elif mode==2: th={x:random.uniform(0,acos(1-eta)) for x in X}
        else: th={x:(random.uniform(0,thm) if random.random()<.9 else pi-random.uniform(0,thm)) for x in X}
        A,A0,KS,w=terms(th,eta)
        worst=max(worst,abs(A-A0)/len(X))
        if w<=eta and abs(A-KS)>1e-9: germ=False
        if A<=0: pos=False
    # bound used in the proof: eta + sup a_x on {kap>0} + 2 t eta,  a_x <= (j/2)(2D)(pi/2)(2 thm)
    bound=eta+j*D*pi*thm/1.0+2*t*eta
    zero=terms({x:0.0 for x in X},eta)[0]; allpi=terms({x:pi for x in X},eta)[0]
    print("eta=%.0e  max|A-A0|/|X|=%.4f <= %.4f  germ equals KS: %s  A>0 off the flat point: %s  A(flat)=%.1e  A(all theta=pi)=%.2e"%(eta,worst,bound,germ,pos,zero,allpi))
