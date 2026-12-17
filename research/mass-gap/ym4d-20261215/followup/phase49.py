"""PH49 finite controls. Standard library only. No sampled Wilson input."""
from fractions import Fraction as F
from decimal import Decimal as D, getcontext
from math import pi, exp, log, log1p

getcontext().prec = 155

# Stationary two-state chain with crossing probability u, second eigenvalue 1-d.
# Edge action is (x+y)/2, so the pressure is the site-action pressure by
# telescoping, and its curvature equals Var(x) times 1+2 sum_{r>=1}(1-d)^r.
for p in (F(1,2), F(1,10), F(1,10000)):
    for d in (F(1,1000000), F(2,5), F(1)):
        mu = (1-p,p)
        P = [[(1-d)*int(i==j)+d*mu[j] for j in range(2)] for i in range(2)]
        J = [[mu[i]*P[i][j] for j in range(2)] for i in range(2)]
        g = [sum(P[i][j]*(F(i+j,2)-p) for j in range(2)) for i in range(2)]
        edgevar = sum(J[i][j]*(F(i+j,2)-p)**2 for i in range(2) for j in range(2))
        resolvent = sum(mu[i]*g[i]**2 for i in range(2))/d
        curvature = edgevar + 2*resolvent
        assert curvature == p*(1-p)*(2-d)/d
        assert (p*g[1])**2 == J[1][0]*resolvent
        assert (p*g[1])**2 <= J[1][0]*curvature/2
print("exact susceptibility and indicator bound: 9 cases")

# Symmetric Perron coordinates. pi(1)=1/10. A(t)=diag(1,exp(-t/2)) K diag(...)
# Use the independent trace predictor B=|(3,4)/5><(3,4)/5|.
g = D(1)/8
d = g**100
p = D(1)/10
def tilted(t):
    a = 1-p*d
    b = (p*(1-p)).sqrt()*d*(-t/2).exp()
    c = (1-(1-p)*d)*(-t).exp()
    disc = ((a-c)**2+4*b*b).sqrt()
    top = (a+c+disc)/2
    weight0 = (1+(a-c)/disc)/2
    q = (9*weight0 + 16*(1-weight0) + 24*b/disc)/25
    return top.ln(), disc/top, q

center, plus, minus = tilted(D(0)), tilted(g**5), tilted(-g**5)
assert abs(center[2] - D(169)/250) < D("1e-55")
assert min(plus[1], minus[1]) >= g**6/2
assert max(plus[2], minus[2]) >= center[2]/2
assert abs(plus[2]+minus[2]-1) < D("1e-55")
cusp = (plus[0]+minus[0]-2*center[0])/g**5
assert cusp >= (1-p*d).ln()/g**5 + (1-(1-p)*d).ln()/g**5 + 1
print("biased q center,+,-:",*(f"{r[2]:.6f}" for r in (center,plus,minus)))
print("minimum relative split:",f"{min(plus[1],minus[1]):.6e}","cusp:",f"{cusp:.6f}")

# Two equal leading levels, one fast level at 1-h. A'_13=A'_31=c only.
# Check the reduced second derivative against the exact quadratic formula.
h,c,z = D("0.25"),D("0.125"),D("1e-20")
gain = ((h*h+4*c*c*z*z).sqrt()-h)/2
assert abs(2*gain/z**2-2*c*c/h) < D("1e-38")
print("second derivative from fast level:",f"{2*gain/z**2:.6f}","raw second derivative: 0")

# Energy-blind sign K(t)=exp(-t/2)K. Every centered log derivative vanishes.
# Sign centered variance 4*p*(1-p). A hidden sign has zero local overlap.
# Gapped product: L^3 independent bits E=1, T=4 log L.
# Massless comparison: momenta 2pi*k/L, k in {1,...,s}^3, T|p|<=1.
for L in (512, 2048, 8192):
    T=4*log(L)
    gas_log=D(L)**3*(1+D(L)**(-4)).ln()
    s=int(L/(2*pi*3**.5*T))
    massless_floor= -s**3*log1p(-exp(-1))
    assert gas_log < 1/D(L) and massless_floor > 0
    assert F(4*L,(L+1)**2)<F(4,L)
    print(f"L={L} gapped log H={gas_log:.6g} massless log H>={massless_floor:.6g} "
          f"fair/hidden/rare zero-weight proxy=1/0/{4*L/(L+1)**2:.6g}")
