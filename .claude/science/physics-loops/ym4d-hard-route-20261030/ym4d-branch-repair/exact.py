# Row 2126 exact checks (python3 -I, Fractions only for decisive numbers).
from fractions import Fraction as Fr
from math import comb, factorial
def expo_up(z):      # e^z <= 1/(1-z), 0<=z<1
    assert 0<=z<1; return 1/(1-z)
def expo_lo(z, n=6): # e^z >= partial Taylor sum, z>=0
    s=Fr(0); term=Fr(1)
    for k in range(n+1):
        s+=term; term=term*z/(k+1)
    return s
out=[]
P=lambda *a: out.append(' '.join(str(x) for x in a))
# ---- N: normalisation ----
def M(j):  # E[x0^{2j}] on S^3 via binomial formula
    return Fr(comb(2*j,j), 4**j*(j+1))
def M_rec(j):  # recurrence M_{2j}/M_{2j-2} = (2j-1)/(2j+2)
    m=Fr(1)
    for i in range(1,j+1): m*=Fr(2*i-1,2*i+2)
    return m
P('N: E x^2 =',M(1),M_rec(1),' E x^10 =',M(5),M_rec(5))
assert M(1)==Fr(1,4)==M_rec(1) and M(5)==Fr(21,512)==M_rec(5)
# fundamental cube: d^(V-E) Haar factor times b_1^6=(2r1)^6 -> 2^(8-12)*2^6 = 4
P('N: cube coefficient of r1^6 =', Fr(2)**(8-12)*2**6)
# ---- Bessel bounds ----
def bessel(beta):
    tau=beta*beta/4
    A1_lo=1+tau/2; A1_up=1+(tau/2)/(1-tau/6)
    A2_lo=1+tau/3; A2_up=1+(tau/3)/(1-tau/8)
    A3_lo=Fr(1); A3_up=1+(tau/4)/(1-tau/10)
    t_lo=beta/4*A2_lo/A1_up; t_up=beta/4*A2_up/A1_lo
    r2_lo=t_lo*beta/(6+beta*beta/8); r2_up=beta*beta/24*A3_up/A1_lo
    return t_lo,t_up,r2_lo,r2_up
b=Fr(13,20); l=Fr(101,1800)
t_lo,t_up,r2_lo,r2_up=bessel(b)
P('13/20: t in',float(t_lo),float(t_up),' r2 in',float(r2_lo),float(r2_up))
assert t_lo>Fr(159,1000) and t_up<Fr(4,25) and r2_lo>Fr(17,1000)
# ---- 2118 final comparison at 13/20 with the face mark l ----
def masses(x):
    d=1-25*x*x
    S=2*(4*x**4+170*x**6+1430*x**8+73630*x**10/d)
    Zs=48*x**6+8*x**8+2000*x**10+12*27000*x**12/d
    Zu=48*x**6+16*x**8+24000*x**10+24*27000*x**12/d
    H=4*(4*x**4+170*x**6+1430*x**8+73630*x**10)+24*27000*x**12/d
    D=S*H/(1-2*S)
    return S,Zs,Zu,H,D
# (i) the row-2118 constants unchanged (x=9/50, a=3/400, b=1/1000, s=3/400, u=7/500)
x=Fr(9,50); S_,Zs,Zu,H,D=masses(x)
assert S_<Fr(51,1000) and Zs<Fr(37,10000) and Zu<Fr(65,10000) and H<Fr(1,16)
assert Zs+D<Fr(3,400) and Zu+2*D<Fr(7,500) and Zs+D<Fr(73,10000)
a=Fr(3,400); bb=Fr(1,1000); s=Fr(3,400); u=Fr(7,500)
z=2*(a+bb)+s+u+l
lhs=t_up*expo_up(z)
P('2118 constants at 13/20 with face mark: r1*e^(77/2000+l) <=',float(lhs),'< 9/50:',lhs<x,' y=13/80<=x:',b/4<=x)
assert lhs<x and b/4<=x
P('  planted mass Zs+D <',float(Zs+D),'(<73/10000)')
# (ii) smaller x at 13/20 (b=0): search the least planted mass on a grid
best=None
for k in range(1625,1800):
    x=Fr(k,10000)
    if b/4>x: continue
    S_,Zs,Zu,H,D=masses(x)
    if 2*S_>=1: continue
    s=Zs+D; u=Zu+2*D; a=s*Fr(1001,1000)
    z=2*a+s+u+l
    if z>=1: continue
    if t_up*expo_up(z)<=x:
        best=(x,s,u,a); break
x,s,u,a=best
P('least grid x at 13/20 with face mark:',x,' planted mass a >',float(s),' u =',float(u))
# certify a clean rational choice
xc=Fr(174,1000); S_,Zs,Zu,H,D=masses(xc)
ac=Fr(43,10000); sc=Fr(43,10000); uc=Fr(77,10000)
assert Zs+D<sc and Zu+2*D<uc and Zs+D<ac
zc=2*ac+sc+uc+l
assert t_up*expo_up(zc)<=xc and b/4<=xc
P('certified at x=174/1000: Zs+D=',float(Zs+D),'< a=s=43/10000; Zu+2D=',float(Zu+2*D),'< u=77/10000; r1 e^z=',float(t_up*expo_up(zc)))
# ---- F1: the 84- and 109-face examples, all spins, upper bounds ----
q6=b/6
def sum_r_pow(f):   # sum_{j>=1} r_j^f <= t^f/(1-(b/6)^f)
    return t_up**f/(1-q6**f)
def sum_d_r_pow(f): # sum_j d_j r_j^f <= 2 t^f sum_{k>=0} ((k+2)/2) (b/6)^{fk} <= 2t^f/(1-(b/6)^f)^2
    return 2*t_up**f/(1-q6**f)**2
ex84 = sum_r_pow(31)**2*sum_r_pow(4)*sum_r_pow(17)*sum_d_r_pow(1)
# 109: annuli 41,41,4,17; caps 1 and 5; middle 4-valent loop factor <= min dim <= d of a cap label:
# bound sum_{k} N N <= d_{cap1}, so the cap-1 sum carries d^2: sum d_j^2 r_j <= 4t/(1-b/6)^3
sum_d2_r = 4*t_up/(1-q6)**3
ex109 = sum_r_pow(41)**2*sum_r_pow(4)*sum_r_pow(17)*sum_d2_r*sum_d_r_pow(5)
eL=lambda F: expo_up(l*F) if l*F<1 else None
mark84=1/(1-l)**84; mark109=1/(1-l)**109   # e^{lF} <= (1-l)^{-F}
place84=384*84; place109=384*109
c84=ex84*mark84*place84; c109=ex109*mark109*place109
budget=Fr(1,1000)*Fr(253,5000)
P('F1: 84-face family charge <', '%.3e'%float(c84), ' 109-face <', '%.3e'%float(c109), ' budget share', float(budget))
assert c84<budget and c109<budget
# ---- F2 necessary test for the row-1892 recursion with exact local cap price 3 r_2 ----
def nec(beta):
    tl,tu,rl,ru=bessel(beta)
    ql=tl*(1+l); sl=rl*(1+l)
    WE=3*sl
    return ql*expo_lo(16*WE)
P('F2 necessary test at 13/20: q e^{16*3 s} >=',float(nec(b)),' vs radius 231/1000')
assert nec(b)>Fr(231,1000)
for bet in [Fr(1,2),Fr(51,100),Fr(52,100),Fr(21,40),Fr(53,100)]:
    P('   beta',bet,'lower bound',float(nec(bet)),'fails' if nec(bet)>Fr(231,1000) else 'not excluded')
# with the most optimistic coefficient 1 (one-face term only, no animal series)
def nec1(beta):
    tl,tu,rl,ru=bessel(beta); return tl*(1+l)*expo_lo(16*rl*(1+l))
P('coefficient-1 one-face test at 13/20:',float(nec1(b)))
print('\n'.join(out))
# ---- upper bounds for the ARGUED remarks (coefficient one; four-contact charge) ----
def exp_up(z):  # e^z <= sum_{k<=5} z^k/k! + z^6/(720(1-z/7)), 0<=z<7
    s=Fr(0); term=Fr(1)
    for k in range(6):
        s+=term; term=term*z/(k+1)
    return s+term/(1-z/7)
q_up=t_up*expo_up(l); s_up=r2_up*expo_up(l)
c1=q_up*exp_up(16*s_up); c4=q_up*exp_up(12*s_up)
print('coefficient-1 one-face test upper bound:',float(c1),' four-contact (3*4*s) upper bound:',float(c4))
assert c1<Fr(231,1000) and c4<Fr(22,100)
