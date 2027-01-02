# GUIDE only: floating-point evaluation of constants in Theorem V; not a proof step.
import math
def iv(nu,x):
    t=0.0
    for l in range(90):
        t+= (x/2)**(2*l+nu)/(math.factorial(l)*math.factorial(l+nu))
    return t
# (a) vMF on S^3: Var(x0)=1-A^2-3A/k, A=I2/I1 ; E x_perp^2 = A/k. Check both <= 1/4.
mx=0
for i in range(1,3001):
    k=i*0.01; A=iv(2,k)/iv(1,k)
    v=1-A*A-3*A/k; p=A/k
    mx=max(mx,v,p)
print("max over k in (0,40] of Var_par, Var_perp:", mx)
# (b) B1(n,beta)=2 b^2 n^2 (3b)^(floor(n/2)-1)/(1-3b); sup over n>=3
for b in [0.1,0.15,0.2,0.25,0.3,0.32]:
    B=max(2*b*b*n*n*(3*b)**(n//2-1)/(1-3*b) for n in range(3,4000))
    ana=2*b*b*(3*b)**(-1.5)*16/(math.e**2*math.log(1/(3*b))**2)/(1-3*b)
    print(f"beta={b}: sup_n B1={B:.4g}  closed-form bound={ana:.4g}  A needed (s=2,eps0=0.05): {B/(2*0.05):.4g}")
