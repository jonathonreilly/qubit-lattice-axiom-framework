"""Own exact-rational price for row 2182, written from the note formulas (rows 2178/2182), not lane code.
Inputs: returns.tsv (row 2178 tables, reproduced by row 2179's own DP) and row 2174's Walk45 counts."""
from fractions import Fraction as Fr
import sys
rows = [l.split('\t') for l in open('returns.tsv').read().split('\n')[1:] if l.strip()]
O = {int(r[0]): int(r[1]) for r in rows}
M = {int(r[0]): int(r[2]) for r in rows if r[2] != 'NA'}
Cr = {int(r[0]): int(r[3]) for r in rows if r[3] != 'NA'}
c0 = [(0,0),(1,1),(28,28),(257,257),(5120,5120),(92685,92685),(1767805,1767805),(35201850,35201850),(721861696,721861696),(15212738023,15212738023),(327974395105,327974395105)]
c1 = [(0,0),(0,0),(28,28),(200,200),(4480,4480),(83012,83012),(1593464,1593464),(31985894,31985894),(658297320,658297320),(13901250155,13901250155),(300111149039,300111149039)]
c2 = [(0,0),(0,1),(4,4),(1,12),(75,79),(841,908),(12217,12719),(223656,226231),(4745642,4745642),(108336355,108373598)]
c3 = [(0,0),(0,0),(4,4),(0,7),(74,74),(756,756),(11251,11251),(213827,213827),(4606021,4606021),(106486854,106486854)]
ordinary = lambda i: 4*c0[i-1][0] + 2*c1[i-1][0]
zeroCount = lambda i: 4*c2[i-1][0] + 2*c3[i-1][0]
peak = lambda i: 4*c2[i-1][1] + 2*c3[i-1][1]

def L(kind, j):  # rooted lower counts of row 2178's table
    flat = 4 if j % (4 if kind == 'M' else 2) == 0 else 0
    if j % 3: six = 0
    elif kind == 'O' or j % 6 == 0: six = 168
    else: six = 24
    return flat + six
def Dsub(kind, i):
    return 4*sum(5**(i-j-1)*L(kind, j) for j in range(2, i))
def o(i):
    raw = O[2*i] - Dsub('O', i)
    return min(raw, ordinary(i)) if i <= 11 else raw
def z_(i):
    m = min(M[2*i] - Dsub('M', i), o(i))
    return min(m, zeroCount(i)) if i <= 10 else m
def v_(i):
    return min(Cr[2*i] - Dsub('C', i), o(i))
def W(i):
    return Fr(0) if 2*i < 26 else 240*Fr(8)**(2*i)*Fr(4, 25)**26
def d(V, r):
    return 6*Fr(5)**r + 16*sum((r-j)*Fr(5)**(r-j-1)*V(j) for j in range(2, r)) + 5*W(r)
def f(V, i):
    return min(V(i) + W(i), d(V, i))

def price(x, rho0, Q0, p, zf=Fr(2101, 10000), Cf=489, ncut=171, old=False):
    t = 1 - p/(Q0 + 1/(1-rho0))
    w = 25*x**2; q = w*t**2
    assert q < 1
    T = sum(w**j for j in range(5)) + w**5/(1-q)
    Tn = sum(w**j for j in range(5)) + w**5*(1-q**(ncut-5))/(1-q)
    def A(V, r, tail=None):
        s = sum(f(V, i)*x**(2*i) for i in range(2, r))
        return 2*(s + (d(V, r)*x**(2*r)*T if tail is None else tail))
    if old:
        mark = d(z_, 24)*x**48*T
    else:
        mark = d(z_, 24)*x**48*Tn + 6*zf*Cf*(x/zf)**(2*(24+ncut))
    U = A(o, 29) - 48*x**6
    Z = A(z_, 24, tail=mark)
    C = min(U, A(v_, 24) - 48*x**6)
    H = 4*(sum(peak(i)*x**(2*i) for i in range(4, 11)) + sum(d(z_, i)*x**(2*i) for i in range(11, 24)) + mark)
    Jp = min(U, 2*(sum(min(f(o, i) - (24 if i == 3 else 0), d(v_, i))*x**(2*i) for i in range(2, 24)) + d(v_, 24)*x**48*T))
    P = Z + U*(H + 32*x**6)/(1-2*U) + (4*x**4 - 32*x**6)*(C + 2*U*Jp/(1-2*U))
    return dict(t=t, T=T, U=U, Z=Z, C=C, H=H, J=Jp, P=P, q=q, Tn=Tn)

def besselUpper(b):
    v = b/12
    for j in (4, 3, 2, 1):
        v = b/(2*(j+1) + b*v)
    return v
def expLower(y): return 1 - y + y**2/2 - y**3/6

if __name__ == '__main__':
    beta = Fr(812812054, 10**9); x = Fr(200071898, 10**9); c = Fr(4783242978, 10**12)
    rho0 = Fr(68502, 10**5); Q0 = Fr(1023, 1000); p = Fr(22417, 10**6)
    r = price(x, rho0, Q0, p)
    for k in ('t', 'T', 'U', 'Z', 'C', 'H', 'J', 'P', 'q'):
        print(k, float(r[k]))
    b = x**14
    R = (beta/4)/(1 + beta**2/24)
    h = 4*R**6; fcube = 4*x**6
    ws = h + rho0*fcube; wu = h + fcube
    kappa = 2 + Fr(7, 10)*(1 + rho0)
    Y = kappa*c - Fr(49, 10)*ws - Fr(77, 20)*wu
    print('2U', float(2*r['U']), 2*r['U'] < Fr(313, 1000))
    print('c-P-b', float(c - r['P'] - b), c - r['P'] - b > 0)
    print('c-12h-b', float(c - 12*h - b), c - 12*h - b > 0)
    print('h', float(h), 'f', float(fcube), 'ws', float(ws), 'wu', float(wu))
    print('coef s', float((1+rho0)*c - 7*ws - wu/2), 'coef u', float(2*c - Fr(15, 2)*wu))
    print('Y', float(Y), 0 < Y < 1, 'kappa c', float(kappa*c))
    rhi = besselUpper(beta)
    print('rhi', float(rhi), 'x*expLower(Y)', float(x*expLower(Y)), 'slack', float(x*expLower(Y) - rhi), rhi < x*expLower(Y))
    print('rho0 >= 2t0/3', rho0 >= Fr(2, 3)*(1 + beta**2/24), float(Fr(2,3)*(1+beta**2/24)))
    print('R <= rhi', float(R))
    # pole at target
    print('5t*2040/9889 - 1', float(5*r['t']*Fr(2040, 9889) - 1))
