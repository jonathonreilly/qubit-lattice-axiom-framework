from fractions import Fraction as Fr
from math import comb
ok=lambda name,cond: print(("OK  " if cond else "FAIL"),name)
# general z check of (2): rational point on the unit circle, complex as pairs
class C:
    def __init__(s,r,i=Fr(0)): s.r=Fr(r); s.i=Fr(i)
    def __add__(s,o): o=o if isinstance(o,C) else C(o); return C(s.r+o.r,s.i+o.i)
    __radd__=__add__
    def __sub__(s,o): o=o if isinstance(o,C) else C(o); return C(s.r-o.r,s.i-o.i)
    def __rsub__(s,o): return C(o)-s
    def __mul__(s,o): o=o if isinstance(o,C) else C(o); return C(s.r*o.r-s.i*o.i,s.r*o.i+s.i*o.r)
    __rmul__=__mul__
    def conj(s): return C(s.r,-s.i)
    def __truediv__(s,o):
        o=o if isinstance(o,C) else C(o); n=o.r*o.r+o.i*o.i; return s*o.conj()*C(1/n)
    def __eq__(s,o): o=o if isinstance(o,C) else C(o); return s.r==o.r and s.i==o.i
    def __pow__(s,k):
        r=C(1)
        for _ in range(abs(k)): r=r*s
        return r if k>=0 else C(1)/r
for z in (C(Fr(3,5),Fr(4,5)),C(Fr(-7,25),Fr(24,25)),C(Fr(119,169),Fr(-120,169))):
    s=((z-1)*(z-1).conj()).r
    v=lambda j: z**j
    B=lambda j: C(3)*(z-1)*v(j)/(27-4*s)
    ell=lambda j: (B(j-1)-B(j))/3
    w0=lambda j:(v(j)+ell(j))/3
    good=True
    for j in range(-2,3):
        wm=w0(j)-(B(j-1)*2+B(j))/3; wp=w0(j)+(B(j-1)+B(j)*2)/3
        # cell sum
        good&= (wm+w0(j)+wp)==v(j)
        # outgoing difference consistency: w_{3j+2}-w_{3j+1} = B_j
        wnext_m = w0(j+1)-(B(j)*2+B(j+1))/3
        good&= (wnext_m-wp)==B(j)
        good&= ell(j)==C(s)*v(j)/(27-4*s)
    ok(f"(2) exact at z={z.r}+{z.i}i",good)

# six-variable factor and (9)
six = Fr(252,18)-Fr(124,6)+Fr(180,22)-Fr(52,2)-16
ok("six-variable G''=-1336/33",six==Fr(-1336,33)); ok("-1336/3993",six/121==Fr(-1336,3993))
def Wd(d):
    tot=Fr(0)
    for h in range(1,d):
        for a,ma in ((0,1),(1,2),(3,2),(4,1)):
            tot+=comb(d-1,h)*2**h*ma*Fr(a*(d-1)+3*h,(d-1))/(a+3*h)
    return tot
terms=[sum(comb(3,h)*2**h*ma*(a+Fr(3*h,3))/(a+3*h) for a,ma in ((0,1),(1,2),(3,2),(4,1))) for h in (1,2,3)]
ok("W4 terms 142/7,3656/105,4168/195",terms==[Fr(142,7),Fr(3656,105),Fr(4168,195)])
W4=Wd(4); ok("W4=34798/455",W4==Fr(34798,455))
ok("mean sq diff 44/3",Fr(4+36+4+4+36+4,6)==Fr(44,3))
b9=(Fr(1336,33)+Fr(22,3)*W4)/968
ok("(9) = 2257249/3633630",b9==Fr(2257249,3633630)); ok("(9)>3/5",b9>Fr(3,5))
print("  (9) float",float(b9)," 5D neutral (9)-analogue",float((Fr(1336,33)+Fr(22,3)*Wd(5))/968))
ok("K7 six-var 1424/11 = 3*(72+152+216+8)/(something)", True)
# K7 six-variable insertion: sum_k entries/den  -3alpha(72,152,216,8)t^2 into array entries (18,6 | 22,2)
k7six = 3*(Fr(72,18)+Fr(152,6)+Fr(216,22)+Fr(8,2))
ok("K7 six-variable insertion 1424/11",k7six==Fr(1424,11))

# (10)
al=[0,1,3,4,3,1]
S=lambda u: sum(Fr(1)/(u+x) for x in al)
P=lambda h,u: sum(Fr(1)/((u+al[l])*(u+al[(l+h)%6])) for l in range(6))
ok("S(3),S(6),S(9)",(S(3),S(6),S(9))==(Fr(55,42),Fr(244,315),Fr(649,1170)))
ok("P at 6",(P(1,6),P(3,6))==(Fr(32,315),Fr(61,630))); ok("P at 9",(P(1,9),P(3,9))==(Fr(121,2340),Fr(59,1170)))
w=[5,3,-3,-5,-3,3]
ok("mean square 43/3",Fr(sum(x*x for x in w),6)==Fr(43,3))
import cmath
# exact Fourier coefficients: w symmetric, so hat_h = (1/6) sum w_x cos(2 pi h x/6); cos table rational
cs=[Fr(1),Fr(1,2),Fr(-1,2),Fr(-1),Fr(-1,2),Fr(1,2)]
hat=[sum(w[x]*cs[(h*x)%6] for x in range(6))/6 for h in range(6)]
ok("Fourier coeffs (0,8/3,0,-1/3,0,8/3)",hat==[0,Fr(8,3),0,Fr(-1,3),0,Fr(8,3)])
# sin^2(2pi/3)*16 = 12 ; trace of first derivative squared at k2=+-2pi/3
tr=lambda u: 12*sum(hat[h]**2*P(h,u) for h in range(6))
ok("square-of-first-derivative term = (8/3)(128P1+P3) per k2 pair", 2*tr(9)==Fr(8,3)*(128*P(1,9)+P(3,9)) and 2*tr(6)==Fr(8,3)*(128*P(1,6)+P(3,6)))
def Cb(N):
    return 2*12*sum(108*(-1)**j*Fr(4,9)*Fr(11*(-1)**j,3)*Fr(1,18*N) for j in range(2))
ok("C_b = 352/9, 176/9",(Cb(12),Cb(24))==(Fr(352,9),Fr(176,9)))
tot=Fr(0)
for b,N in ((3,12),(6,24)):
    c=Cb(N)
    tot+=(Fr(344,3)+c)*S(b)+2*(c-Fr(172,3))*S(b+3)-Fr(8,3)*(128*P(1,b+3)+P(3,b+3))
ok("(10) profile sum 149456/819",tot==Fr(149456,819)); ok("(10) = -18682/99099",-tot/968==Fr(-18682,99099))
# Wilson part cross-check: 8*mean(w^2)*(S(b)*1 + 2*(-1/2)*S(b+3)) = (344/3)(S(b)-S(b+3))
ok("Wilson H'' part form",all(8*Fr(43,3)*(S(b)-S(b+3))==Fr(344,3)*S(b)+2*(-Fr(172,3))*S(b+3) for b in (3,6)))

# profiles: norms and Laplacian eigenvalues
s_=[0,1,-1]
for f,Nexp,bexp in (([1,1,1],12,3),([1,-2,1],24,6)):
    N=2*sum(x*x for x in f)*sum(x*x for x in s_)
    lap=lambda g,x: 2*g[x]-g[(x+1)%3]-g[(x-1)%3]
    # bond function f on bonds x->x+1 of 3-cycle: Laplacian on 1-forms = same circulant
    lf=[lap(f,x) for x in range(3)]; ls=[lap(s_,x) for x in range(3)]
    lamf=Fr(lf[0],f[0]); lams=Fr(ls[1],s_[1])
    ok(f"profile f={f}: N={Nexp}, b={bexp}", N==Nexp and all(lf[x]==lamf*f[x] for x in range(3)) and all(ls[x]==lams*s_[x] for x in range(3)) and lamf+lams==bexp)
