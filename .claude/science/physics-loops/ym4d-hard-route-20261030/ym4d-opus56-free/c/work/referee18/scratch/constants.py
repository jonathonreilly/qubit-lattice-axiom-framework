# Audit of every numerical constant used in the text. Worst case is always q = 1/2, smallest P.
from decimal import Decimal as D, getcontext
from fractions import Fraction as F
getcontext().prec = 40
bad = []
def ck(name, lhs, rhs):
    ok = lhs <= rhs
    if not ok: bad.append(name)
    print(("ok  " if ok else "BAD ") + name + "  %.8g <= %.8g" % (float(lhs), float(rhs)))

e01 = D('0.1').exp()
print("--- 1.2");
ck("S<=e^.1-1<.106", e01-1, D('0.106')); ck("S^2<=.0113", D('0.106')**2, D('0.0113'))
ck("(e^.1-1)/.1<=1.0518", (e01-1)*10, D('1.0518')); ck("S<=.54d", D('1.0113')*D('1.0518')/2, D('.54'))
ck("2S^2<=.6d^2", 2*D('.54')**2, D('.6'))
print("--- Thm 1 / C.2 with u<=1/100")
u = F(1,100); h=[F(1), F(2006,1000), F(404,100), F(82,10)]; c=[F(6,10),F(242,100),F(10),F(50)]
for s in range(1,4): ck("h_%d"%s, 2*h[s-1]+F(6,10)*h[s-1]**2*u, h[s])
for f in range(1,5): ck("c_%d"%f, F(6,10)*h[f-1]**2, c[f-1])
ck("h_3 u <= 1/10", h[3]*u, F(1,10))
print("--- C.1(a)"); ck("2.2", -(1-2*D('.08')).ln()/D('.08'), D('2.2'))
print("--- C.4 start (q arbitrary <=1/2, eps<=q/50)")
ck("p=1", F(54,100)*F(6,10)/2500, F(1,100)); ck("p=2", F(54,100)*F(4,1000), F(1,100)); ck("p=3", F(54,100)*F(41,10000)*4, F(1,100))
print("--- C.4 (i)")
ck("d_1(B')<=.1", F(201,10000)*4, F(1,10))
for l in range(1,12): assert 4**l <= 2**(2**l)
ck("(Cd)", e01*D('1e-4'), D('1.2e-4')); ck("g from (Cd)", D('2.2')*D('1.2e-4'), D('2.7e-4'))
print("--- C.4 (ii)")
ck("p=k+m+1, d=4", 9*F(27,100000)+F(5006,1000)*F(1,1000), F(1,100))
ck("p=k+m+1, d=3", 3*F(27,100000)+F(1,1000), F(1,100))
ck("(Ce) k=1", F(54,100)*F(41,10000)*16, F(36,1000)); ck("(Ce) k=1, d_1<=.1", F(41,10000)*16/4, F(1,10))
g1 = 9*F(27,100000)+F(5006,1000)*F(3,10**6); ck("(Ce) step 1", g1, F(25,10000))
ck("(Ce) step 2", 9*F(25,10000)+F(5006,1000)*F(3,10**6), F(36,1000))
print("--- remark, all in units of X=q_{P-1}; q_P=X^2; worst X=1/4 (P=2,q=1/2)")
X = F(1,4); qP = X*X
yP = F(3,10**6)*qP                    # P>=m+1
yPm1 = F(1,1000)*X                    # P-1>=m, equality only for k=1
g2M = F(22,1000)*X
S2a = F(54,100)*yP;                    ck("S_2(M2,2M3)<=2e-6 q_P", S2a, F(2,10**6)*qP)
ck("0.022X+S_2 <= 0.0221X", g2M+S2a, F(221,10000)*X)
S2b = F(54,100)*F(6,10)*yP**2
d2MM = F(6,10)*yPm1**2;               ck("d_2(M2,M3)<=1e-6 q_P", d2MM, F(1,10**6)*qP)
S2c = F(54,100)*F(6,10)*(F(1,10**6)*qP)**2
# d_3(M2',M3) <= (M2'/2M2)[y_P + S2b] + 2 S2c ; M2'/M2 >= 2
for r in (F(2), F(5,2), F(1000)):
    ck("d_3(M2',M3) coefficient, M2'/M2=%s"%r, r/2*(yP+S2b)+2*S2c, F(2,10**6)*r*qP)
ck("final .0221+2e-6 <= .023", F(221,10000)+F(2,10**6), F(23,1000))
print("--- by-product: same proof with M_i/2 in place of M_i (sides M_i' >= M_i)")
def two_step(gX, S2X, d3X):           # all in units of X per (M2'/Mt2)(M3'/Mt3)
    return gX + S2X + d3X
for P in range(2,7):
    XX = F(1,2)**(2**(P-1))
    o = F(54,100)*F(4,1000) if P==2 else F(12,100000)   # o[1,1;2,2] resp. (Cd) with p'=P
    x = D(o.numerator)/D(o.denominator)*D(XX.numerator)/D(XX.denominator)
    gX = -(1-2*x).ln()/(D(XX.numerator)/D(XX.denominator))
    S2X = D('.54')*D('.001');
    yPm2 = D('.02')                    # y_{P-2}<=.02 q_{P-2}
    d2 = D('.6')*yPm2**2               # d_2[k,m;P-1,P-1] in units of X
    d3X = D('.0005') + D('.54')*D('.6')*D('.001')**2/2 + D('.54')*D('.6')*d2**2
    print("P=%d: d=4 constant %.5f, d=3 constant %.5f  (text: .023)" % (P, 4*float(two_step(gX,S2X,d3X)), 2*float(gX+S2X)))
print("BAD:", bad)
