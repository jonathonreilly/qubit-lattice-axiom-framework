# Symbolic guide checks for row 2251 (not proof steps).
import sympy as sp
x = sp.symbols('x1:5', real=True)
def strain(v):
    return sp.Matrix(4,4,lambda m,n: sp.Rational(1,2)*(sp.diff(v[n],x[m])+sp.diff(v[m],x[n])))
def flux(v, T):  # sum_{mu,nu} T_{mu nu} d_mu v_nu  (T symmetric symbols)
    return sp.expand(sum(T[m,n]*sp.diff(v[n],x[m]) for m in range(4) for n in range(4)))
Ts = sp.Matrix(4,4,lambda m,n: sp.Symbol('T%d%d'%(min(m,n)+1,max(m,n)+1)))
# 1. psi family (divergence free)
psi = sp.Function('psi')(*x)
v = [sp.diff(psi,x[1]), -sp.diff(psi,x[0]), 0, 0]
print('1 div v =', sp.simplify(sum(sp.diff(v[i],x[i]) for i in range(4))))
target = ((Ts[0,0]-Ts[1,1])*sp.diff(psi,x[0],x[1]) + Ts[0,1]*(sp.diff(psi,x[1],2)-sp.diff(psi,x[0],2))
          + sum(Ts[a,0]*sp.diff(psi,x[a],x[1]) - Ts[a,1]*sp.diff(psi,x[a],x[0]) for a in (2,3)))
print('1 flux - row2232 formula =', sp.simplify(flux(v,Ts)-sp.expand(target)))
print('1 psi=x2 gives v=', [sp.simplify(sp.sympify(c).subs(psi, x[1]).doit()) for c in v])
# 2. b family: all diagonal strains equal (trace + shear only)
b = sp.Function('b')(*x)
vb = [sp.diff(b,x[1],x[2],x[3]), sp.diff(b,x[0],x[2],x[3]), sp.diff(b,x[0],x[1],x[3]), sp.diff(b,x[0],x[1],x[2])]
E = strain(vb)
print('2 diag strains equal:', all(sp.simplify(E[i,i]-E[0,0])==0 for i in range(4)))
print('2 b=x2x3x4 gives v=', [sp.simplify(sp.sympify(c).subs(b, x[1]*x[2]*x[3]).doit()) for c in vb])
# 3. box collar v = e1 g(x1) chi(x2,x3,x4)
g = sp.Function('g')(x[0]); chi = sp.Function('chi')(x[1],x[2],x[3])
vc = [g*chi,0,0,0]
print('3 flux box =', flux(vc,Ts))
# 4. metric score: S = 1/2 sum_{mu<nu} g^{mu mu} g^{nu nu} F_{mu nu}^2, g=diag(e^{2s},e^{-2s},1,1)
s = sp.symbols('s')
ginv = [sp.exp(-2*s), sp.exp(2*s), 1, 1]
planes = [(i,j) for i in range(4) for j in range(i+1,4)]
F2 = {p: sp.Symbol('F%d%d_sq'%(p[0]+1,p[1]+1)) for p in planes}
S = sp.Rational(1,2)*sum(ginv[i]*ginv[j]*F2[(i,j)] for (i,j) in planes)
score = sp.expand(-sp.diff(S,s).subs(s,0))
# canonical T_mu mu = sum_rho F_{mu rho}^2 - 1/4 F_{ab}F_{ab} = sum_rho F_{mu rho}^2 - 1/2 sum_planes F_p^2
def Tdiag(m):
    return sum(F2[tuple(sorted((m,r)))] for r in range(4) if r!=m) - sp.Rational(1,2)*sum(F2.values())
print('4 score - (T11-T22) =', sp.simplify(score-(Tdiag(0)-Tdiag(1))))
print('4 trace of canonical T =', sp.simplify(sum(Tdiag(m) for m in range(4))))
print('4 T11 =', sp.expand(Tdiag(0)))
# 5. free scalar: d_mu phi d_mu(v.dphi) + m^2 phi v.dphi - (d_mu v_nu) T_{mu nu} is a total derivative d_nu(v_nu L)
phi = sp.Function('phi')(*x); m = sp.symbols('m')
V = [sp.Function('v%d'%i)(*x) for i in range(4)]
L = sp.Rational(1,2)*sum(sp.diff(phi,xi)**2 for xi in x) + sp.Rational(1,2)*m**2*phi**2
vdphi = sum(V[n]*sp.diff(phi,x[n]) for n in range(4))
dS = sum(sp.diff(phi,x[mu])*sp.diff(vdphi,x[mu]) for mu in range(4)) + m**2*phi*vdphi
Tphi = lambda mu,nu: sp.diff(phi,x[mu])*sp.diff(phi,x[nu]) - (L if mu==nu else 0)
rhs = sum(sp.diff(V[nu],x[mu])*Tphi(mu,nu) for mu in range(4) for nu in range(4)) + sum(sp.diff(V[n]*L,x[n]) for n in range(4))
print('5 dS - [T(dv) + div(vL)] =', sp.simplify(sp.expand(dS-rhs)))
