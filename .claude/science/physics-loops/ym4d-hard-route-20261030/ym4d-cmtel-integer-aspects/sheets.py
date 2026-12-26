# Independent character calculation for sheet models.
# Raw twist integral of a sheet family on a 4-torus with lengths L (any positive rationals for coarse,
# integers for fine): F(n;L) = prod_{mu<nu} (1+(-1)^{n_mn} u^{L_mu L_nu})^{kappa L_rho L_sigma}.
# Electric sectors by explicit 8-term Fourier transform over temporal twists (frame 0),
# NOT by the E/O shortcut of row 2301.
from fractions import Fraction as Fr
import itertools, sys

PL = [(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]
def comp(p):
    return tuple(sorted(set(range(4))-set(p)))

def F(n, L, u, kappa=1):
    # n: dict plane->bit ; u: weight per unit area
    val = Fr(1)
    for p in PL:
        r,s = comp(p)
        a = L[p[0]]*L[p[1]]
        mult = kappa*L[r]*L[s]
        assert mult == int(mult), (p, L, mult)
        val *= (1 + (-1)**n[p] * u**int(a) if a==int(a) else None)**int(mult)
    return val

def twist(k, m):
    # k=(k1,k2,k3) temporal planes 01,02,03 ; m=(m1,m2,m3) complementary: m1->23, m2->31(=13), m3->12
    return {(0,1):k[0],(0,2):k[1],(0,3):k[2],(2,3):m[0],(1,3):m[1],(1,2):m[2]}

B3 = list(itertools.product((0,1),repeat=3))
def Z(chi, m, L, u, kappa=1):
    return sum((-1)**(sum(a*b for a,b in zip(k,chi)))*F(twist(k,m),L,u,kappa) for k in B3)/8

def top_power(L, u, kappa=1):
    # ordinary top to the power L0: all sheets empty -> product of spatial-sheet factors only
    # = lim behaviour; equals product over spatial planes (1+u^{area})^{kappa L0 L_k}
    val = Fr(1)
    for p in PL:
        if 0 in p: continue
        r,s = comp(p)
        val *= (1+u**int(L[p[0]]*L[p[1]]))**int(kappa*L[r]*L[s])
    return val

def data(Lsp_list, T, u, kappa=1):
    out = {}
    for j,Ls in enumerate(Lsp_list):
        L = (T,)+Ls
        lam = top_power(L,u,kappa)
        out['theta%d'%j] = Z((0,0,0),(0,0,0),L,u,kappa)/lam - 1
    L = (T,)+Lsp_list[3]
    lam = top_power(L,u,kappa)
    out['A'] = sum(Z(m,m,L,u,kappa) for m in B3 if m!=(0,0,0))/lam
    out['Zmm'] = {m: Z(m,m,L,u,kappa)/lam for m in B3 if m!=(0,0,0)}
    return out

if __name__=='__main__':
    eps = Fr(1,7688)
    # Grid witness of row 2301 (coarse units, D=1 coarse cell), z = 1/225 and 1/220
    shapes = [(1,1,1),(2,1,1),(2,2,1),(2,2,2)]
    for z in (Fr(1,225),Fr(1,220)):
        d = data(shapes,1,z,1)
        print('grid z=%s'%z, {k:float(v) for k,v in d.items() if k!='Zmm'},
              'all theta<=eps', all(d['theta%d'%j]<=eps for j in range(4)),
              '5041 s =', float(5041*(d['theta3']+d['A'])))
        # compare with row-2301 closed forms
        x=z*z; E=((1+x)**4+(1-x)**4)/2; O=((1+x)**4-(1-x)**4)/2; R=((1-z**4)/(1+z**4))**2
        print('  closed form (6) A =', float(3*E*E*R*O+3*E*R*R*O*O+R**3*O**3), ' match', 3*E*E*R*O+3*E*R*R*O*O+R**3*O**3==d['A'])
