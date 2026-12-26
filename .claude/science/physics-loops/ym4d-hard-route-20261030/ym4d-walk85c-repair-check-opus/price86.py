"""Own exact-rational price for row 2186, written from the note formulas (rows 2178/2182/2186).
Inputs: returns.tsv (row 2178 tables), row 2174 Walk45 counts, own heat tables (heat.py)."""
from fractions import Fraction as Fr
import json, sys
LANE = __import__('os').path.dirname(__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
rows = [l.split('\t') for l in open(LANE + '/ym4d-e85/returns.tsv').read().split('\n')[1:] if l.strip()]
Ot = {int(r[0]): int(r[1]) for r in rows}
Mt = {int(r[0]): int(r[2]) for r in rows if r[2] != 'NA'}
Ct = {int(r[0]): int(r[3]) for r in rows if r[3] != 'NA'}
c0 = [(0,0),(1,1),(28,28),(257,257),(5120,5120),(92685,92685),(1767805,1767805),(35201850,35201850),(721861696,721861696),(15212738023,15212738023),(327974395105,327974395105)]
c1 = [(0,0),(0,0),(28,28),(200,200),(4480,4480),(83012,83012),(1593464,1593464),(31985894,31985894),(658297320,658297320),(13901250155,13901250155),(300111149039,300111149039)]
c2 = [(0,0),(0,1),(4,4),(1,12),(75,79),(841,908),(12217,12719),(223656,226231),(4745642,4745642),(108336355,108373598)]
c3 = [(0,0),(0,0),(4,4),(0,7),(74,74),(756,756),(11251,11251),(213827,213827),(4606021,4606021),(106486854,106486854)]
ordinary = lambda i: 4*c0[i-1][0] + 2*c1[i-1][0]
zeroCount = lambda i: 4*c2[i-1][0] + 2*c3[i-1][0]
peak = lambda i: 4*c2[i-1][1] + 2*c3[i-1][1]
ht = json.load(open('heat_tables.json'))
On, Wn = ht['O'], ht['W']   # new five-image vertex returns and winding maxima, index j = half-length

def Lcyc(kind, j):
    flat = 4 if j % (4 if kind == 'M' else 2) == 0 else 0
    six = 0 if j % 3 else (168 if (kind == 'O' or j % 6 == 0) else 24)
    return flat + six
def Dsub(kind, i): return 4*sum(5**(i-j-1)*Lcyc(kind, j) for j in range(2, i))
# row 2178 rays
def o(i):
    raw = Ot[2*i] - Dsub('O', i); return min(raw, ordinary(i)) if i <= 11 else raw
def z_(i):
    m = min(Mt[2*i] - Dsub('M', i), o(i)); return min(m, zeroCount(i)) if i <= 10 else m
def v_(i): return min(Ct[2*i] - Dsub('C', i), o(i))
def Wold(i): return Fr(0) if 2*i < 26 else 240*Fr(8)**(2*i)*Fr(4, 25)**26
def d(V, r): return 6*Fr(5)**r + 16*sum((r-j)*Fr(5)**(r-j-1)*V(j) for j in range(2, r)) + 5*Wold(r)
def f(V, i): return min(V(i) + Wold(i), d(V, i))
# row 2186 ordinary
def liftC(j):
    recent = On[j] - Dsub('O', j); assert recent >= 0
    if j <= 28:
        earlier = Ot[2*j] - Dsub('O', j)
        return min(recent, earlier, ordinary(j)) if j <= 11 else min(recent, earlier)
    return recent
def Lprefix(dd, vert):
    return 6*5**(dd-1) + vert(dd) + 4*sum(5**(k-1)*vert(dd-k) for k in range(1, dd))
vnew = lambda j: On[j] + Wn[j]
vold = lambda j: Ot[2*j] + Wold(j)
def dr(r):
    equal = 6*5**r + 16*sum((r-j)*5**(r-j-1)*liftC(j) for j in range(2, r))
    n = r - 1
    unequal = 30*(Wn[n] + 4*sum(5**(k-1)*Wn[n-k] for k in range(1, n)))
    return equal + unequal
def fnew(j):
    direct = liftC(j) + 6*Wn[j]
    if j <= 28: return min(Fr(direct), f(o, j))
    if j >= 55: return min(direct, dr(j))
    return direct
def Amass(u, T): return 2*(sum(fnew(j)*u**(2*j) for j in range(2, 60)) + dr(60)*u**120*T)
# patches (row 2182 constants and row 2186 constants)
def bias(w): return (1 + w**6)/((1 + w**2)*(1 + w**4))
def green(w, A, B):
    Q = (2*B*(w + w**3) + 2*A*w**2 + 2*w**4)/(1 - w**4)
    btw = 1 + 4*w/(1 - w); J = 1 + 2*w/(1 - w)
    assert Q*btw < 1
    return J + 2*J**2*Q/(1 - Q*btw), Q*btw
A86, B86 = Fr(6021, 10000), Fr(9601, 10000)
def besselUpper(b):
    v = b/12
    for j in (4, 3, 2, 1): v = b/(2*(j+1) + b*v)
    return v
def expLower(y): return 1 - y + y**2/2 - y**3/6
prob = [Fr(k, 10**6) for k in (4800, 14655, 19225, 22417, 24653, 26315)]

def price(beta, x, c, z=Fr(2104, 10000), Qn=Fr(1023, 1000), Qw=Fr(1607, 1000), verbose=True, cutoff=234, refunds=True):
    rho = Fr(2, 3)*(1 + beta**2/24)
    t = lambda Q, i: 1 - prob[i]/(Q + 1/(1 - rho))
    def ramp(Q, last, j):
        k = 2*j; out = Fr(1)
        for i in range(last+1):
            m = max(k - (4 + 2*i), 0)
            out *= t(Q, i)**(m if i == last else min(2, m))
        return out
    w = lambda v: 25*v**2
    q = lambda v: w(v)*t(Qw, 5)**2
    front = lambda v: sum(w(v)**j*ramp(Qn, 3, j) for j in range(20))
    tail0 = lambda v: w(v)**20*ramp(Qw, 5, 20)
    assert q(x) < 1
    middle = front(x) + tail0(x)/(1 - q(x))
    nk = (cutoff - 48)//2 - 20   # number of wide terms in the finite cut
    cut = lambda v: d(z_, 24)*v**48*(front(v) + tail0(v)*(1 - q(v)**nk)/(1 - q(v)))
    G, ratio = green(z, A86, B86)
    Mz = 6*z**39*Lprefix(19, vnew)*G
    marked = cut(x) + (x/z)**cutoff*(Mz - cut(z))
    U = Amass(x, middle) - 48*x**6
    tailC = d(v_, 24)*x**48*middle
    C = min(U, 2*(sum(min(f(v_, i), fnew(i))*x**(2*i) for i in range(2, 24)) + tailC) - 48*x**6)
    J = min(U, 2*(sum(min(fnew(i) - (24 if i == 3 else 0), d(v_, i))*x**(2*i) for i in range(2, 24)) + tailC))
    H = 4*(sum(peak(i)*x**(2*i) for i in range(4, 11)) + sum(d(z_, i)*x**(2*i) for i in range(11, 24)) + marked)
    Z = 2*(sum(min(f(z_, i), fnew(i))*x**(2*i) for i in range(2, 24)) + marked)
    pair = 32*(1 - rho**4)*x**8 + 1152*(1 - rho**6)*x**12
    known = 8*(1 - rho**4)*x**8 + (2240 + 336*(1 - rho**6))*x**12
    P = Z + U*(H + 32*x**6)/(1 - 2*U) + (4*x**4 - 32*x**6)*(C + 2*U*J/(1 - 2*U))
    if refunds: P -= pair + known
    b = x**14
    R = (beta/4)/(1 + beta**2/24); h = 4*R**6; fc = 4*x**6
    ws = h + rho*fc; wu = h + fc
    Y = (2 + Fr(7, 10)*(1 + rho))*c - Fr(49, 10)*ws - Fr(77, 20)*wu
    r = dict(rho=rho, U=U, Z=Z, C=C, H=H, J=J, P=P, Mz=Mz, Acut_z=cut(z), Acut_x=cut(x), marked=marked, middle=middle,
             qx=q(x), qz=q(z), G=G, ratio=ratio, Y=Y, h=h, ws=ws, wu=wu, b=b, pair=pair, known=known,
             slackP=c - P - b, slackB=x*expLower(Y) - besselUpper(beta), rate=c - b - 12*h,
             cs=(1 + rho)*c - 7*ws - wu/2, cu=2*c - Fr(15, 2)*wu, t14=t(Qw, 5), t10=t(Qn, 3))
    if verbose:
        for k, val in r.items(): print(f'{k:8s} {float(val):.12g}')
    return r

if __name__ == '__main__':
    beta = Fr(816009490, 10**9); x = Fr(20065024, 10**8); c = Fr(45458565, 10**10)
    r = price(beta, x, c)
    print('checks: 0<2U<1', 0 < 2*r['U'] < 1, ' 0<Y<1', 0 < r['Y'] < 1, ' P+b<c', r['slackP'] > 0,
          ' c-P-b>1e-9', r['slackP'] > Fr(1, 10**9), ' bessel slack>5e-10', r['slackB'] > Fr(5, 10**10),
          ' rate>0.0016', r['rate'] > Fr(16, 10**4), ' Mz<0.944', r['Mz'] < Fr(944, 1000), ' q(z)>1', r['qz'] > 1)
    print('rho <= 0.687', r['rho'] <= Fr(687, 1000), ' x<z', x < Fr(2104, 10000), ' 8x^2<1', 8*x**2 < 1,
          ' wu/2<ws<=wu', r['wu']/2 < r['ws'] <= r['wu'], ' coef', r['cs'] > 0, r['cu'] > 0, ' 12h+b<c', 12*r['h'] + r['b'] < c)
