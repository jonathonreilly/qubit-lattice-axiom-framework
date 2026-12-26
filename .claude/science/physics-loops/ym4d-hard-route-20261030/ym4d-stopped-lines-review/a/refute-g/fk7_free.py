# (FK.7) with the coefficients of (FK.6) in the free massless theories, gamma = 1 (analytic values of the
# multipliers; realization: h = x(1-x) r^2, Z = sqrt((1-x)/x) zeta_hat with weight x, -sqrt(x/(1-x)) zeta_hat with 1-x)
from math import gamma, sin, cos, sqrt, pi
def d2(j,l,t):
    c,s=cos(t),sin(t)
    tab={(2,2):((1+c)/2)**2,(2,1):-s*(1+c)/2,(2,0):sqrt(6)/4*s*s,(2,-1):-s*(1-c)/2,(2,-2):((1-c)/2)**2,
         (1,1):(1+c)/2*(2*c-1),(1,0):-sqrt(1.5)*s*c,(1,-1):(1-c)/2*(2*c+1),(0,0):1.5*c*c-.5}
    if (j,l) in tab: return tab[(j,l)]
    if (l,j) in tab: return (-1)**(j-l)*tab[(l,j)]
    if (-j,-l) in tab: return (-1)**(j-l)*tab[(-j,-l)]
    return tab[(-l,-j)]
sg={2:1,1:-1,0:1}
def b(nu,p): return 2**p*gamma((nu+p)/2)/gamma((nu-p)/2)
def v(j,p):       # multiplier for weight j at gamma=1 (true Hankel order j, i.e. nu=j+1)
    return b(j+1,p)
def mom(k,a,lam,n=4000):
    # < A_{2-k} e^{i(2-k)phi}, e^{-ik theta_Z}|Z|^{k-a} A_2 e^{2 i phi} >, midpoint in theta with a cubic map at the ends
    S=0
    for m in range(n):
        u=(m+.5)/n; t=pi*(u*u*(3-2*u)); w=pi*6*u*(1-u)/n
        x=sin(t/2)**2; y=cos(t/2)**2
        f=x*(y/x)**((k-a)/2)+(-1)**k*y*(x/y)**((k-a)/2)
        S+=w*sin(t)/2*5*sg[2-k]*d2(2-k,lam,t)*d2(2,lam,t)*f
    return S
def H(a,bb,lam,sign1=1):
    D=1+a+bb; c=[1,1,1/sqrt(6)]; S=0
    for k in range(3):
        pr=1.
        for l in range(1,k+1): pr*=(2*l-a)
        # phases: input i^2, output (i^{2-k})^* = i^{-(2-k)};  i^k * i^{-(2-k)} * i^2 = i^{2k} = (-1)^k
        ph=(-1)**k*(sign1 if k==1 else 1)
        S+=ph*c[k]/pr*v(2-k,k-D)*v(2,1+bb)*mom(k,a,lam)
    return S
def B(a): return 2**a/gamma(1-a/2)**2
for lam in (0,1,2):
    for (a,bb) in ((0.2,0.35),(0.1,0.6),(0.45,0.3)):
        L=B(a)*H(a,bb,lam); R=B(bb)*H(bb,a,lam)
        print("lam=%d a=%.2f b=%.2f   B(a)H(a,b)=%.10f  B(b)H(b,a)=%.10f  diff %.1e | control (sign of k=1): %.5f %.5f"
              %(lam,a,bb,L,R,L-R,B(a)*H(a,bb,lam,-1),B(bb)*H(bb,a,lam,-1)))
