# (FK.7) with (FK.6) at exponents gamma different from 1, by closed formulas.
# Example: free massless scalar in 4+n flat dimensions seen by its four-dimensional stress tensor. Then
#   d rho_2 ~ s^(gamma-1) ds with gamma = 1 + n/2.
# For n>0 this is a positive theory (sum of decoupled 4d massive scalars with a continuous mass distribution).
# For -2<n<0 it is the analytic continuation in n: (FK.7) is linear, so it must still hold,
# but positivity must fail (otherwise FL/FN would be false). Both are tested here.
# Two-body variables: x, K in R^2, K_perp in R^n, M^2=K^2+K_perp^2, measure dx (x(1-x))^(n/2) d^2K d^nK_perp;
#   psi_2 = xy K_+^2/(2 M^2), psi_1 = sqrt(xy)(1/2-x) K_+/M, psi_0 = [2(1/2-x)^2 M^2 - xy K^2]/(sqrt6 M^2), y=1-x.
#   h = |R|^2, Z = sqrt(y/x) Rhat with weight x, -sqrt(x/y) Rhat with weight y.
from math import gamma as G, sqrt, pi, sin
def Be(p,q): return G(p)*G(q)/G(p+q)
def b(nu,p): return 2**p*G((nu+p)/2)/G((nu-p)/2)
def B(a): return 2**a/G(1-a/2)**2
def I(s,n): return G(s-n/2)/G(s)                       # int d^n R_perp (1+R_perp^2)^(-s) / pi^(n/2)
def xint(c,poly,k,a):
    # int dx (xy)^c poly(x) [ x (y/x)^((k-a)/2) + (-1)^k y (x/y)^((k-a)/2) ],  poly = list of (coef, i, j): coef x^i y^j
    e=(k-a)/2; S=0
    for co,i,j in poly:
        S+=co*Be(c+i+1-e+1,c+j+e+1)+(-1)**k*co*Be(c+i+e+1,c+j+1-e+1)
    return S
def H(a,bb,n,sgn=1):
    g=1+n/2; D=g+a+bb; s0=g+2-a/2; c=n/2
    # k=0 : amplitudes (xy/2)*(xy/2)
    t0=.25*b(2+g,-D)*b(2+g,g+bb)*xint(c+2,[(1,0,0)],0,a)*I(s0,n)
    # k=1 : sqrt(xy)(1/2-x)*xy/2 ; phases i * conj(i) * i^2 = -1
    # (1/2-x) = (y-x)/2
    t1=-.5*b(1+g,1-D)*b(2+g,g+bb)*xint(c+1.5,[(.5,0,1),(-.5,1,0)],1,a)*I(s0,n)/(2-a)
    # k=2 : phases i^2 * conj(1) * i^2 = +1 for the scalar part; the harmonic part carries conj(i^2) = -1
    p=2-D
    # scalar part 2(1/2-x)^2 - 2xy/(2+n) ; (1/2-x)^2 = (y-x)^2/4
    A=[(.5,0,2),(-1-2/(2+n),1,1),(.5,2,0)]
    tA=b(g,p)*xint(c+1,A,2,a)*I(s0,n)
    tB=-1*(-1)*b(g+2,p)*xint(c+2,[(1,0,0)],2,a)*(I(s0+1,n)-2/(2+n)*I(s0,n))
    t2=.5*(tA+tB)/sqrt(6)*b(2+g,g+bb)/sqrt(6)/((2-a)*(4-a))
    return t0+sgn*t1+t2
def norm2(p,n):   # || beta_2(p) ||^2 for real p, must be <=1 for a positive theory
    g=1+n/2; return I(g+2+p,n)/I(g+2,n)
print("  n     gamma    a     b      B(a)H(a,b)       B(b)H(b,a)       diff      control (k=1 sign flipped)   |beta_2(0.3)|^2")
for n in (2.0,1.0,0.5,0.0,-0.3,-0.5,-1.0,-1.5,-1.9):
    for a,bb in ((0.08,0.03),(0.02,0.045)):
        L=B(a)*H(a,bb,n); R=B(bb)*H(bb,a,n); u=B(a)*H(a,bb,n,-1); v=B(bb)*H(bb,a,n,-1)
        nm=.25*Be(n/2+3,n/2+3)*I(1+n/2+2,n)
        print("%5.1f  %6.2f  %.3f %.3f  %.12f  %.12f  %.1e   %.6f %.6f   %.4f"%(n,1+n/2,a,bb,L/nm,R/nm,(L-R)/nm,u/nm,v/nm,norm2(0.3,n)))
# (FN.4) in the same example: B(-2g) b(g)^2 || |Z|^g beta_2(g) ||^2 = <beta_2(g),beta_2(-g)> = 1
print("(FN.4): right side and left side, normalised")
for n in (2.0,1.0,0.0,-0.5,-1.0,-1.5,-1.9):
    g=1+n/2
    rhs=B(-2*g)*b(2+g,g)**2*(Be(n/2+2+1-g+1,n/2+2+g+1)*2)*I(2*g+2,n)/(Be(n/2+3,n/2+3)*I(g+2,n))
    lhs=b(2+g,g)*b(2+g,-g)
    print("   gamma=%.2f  %.12f  %.12f"%(g,rhs,lhs))
# (FL.2) at gamma=0 (n=-2): <log|Z|> + <u,beta_2'(0)> = 0
from math import log
N=200000; S=0.0; T=0.0
for i in range(N):
    x=(i+.5)/N; y=1-x; w=x*y; S+=w*(x*.5*log(y/x)+y*.5*log(x/y)); T+=w
der=1/4.   # d/dp of I((4+p)/2,-2)/I(2,-2) at 0, I(s,-2)=s
print("(FL.2): <log|Z|> = %.8f, <u,beta_2'(0)> = %.8f, sum %.1e"%(S/T,der,S/T+der))
