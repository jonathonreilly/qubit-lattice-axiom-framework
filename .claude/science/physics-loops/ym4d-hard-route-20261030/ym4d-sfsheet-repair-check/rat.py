from fractions import Fraction as Q
from math import comb
fails=[]
def ok(cond,name):
    print(("OK  " if cond else "FAIL"),name)
    if not cond: fails.append(name)
E_LO=Q(163,60); E_HI=Q(11,4)
def exp_hi(x):   # e^x <= sum_{k<=4} x^k/k! + x^5/120/(1-x/6), 0<=x<6
    s=sum(x**k/Q(__import__('math').factorial(k)) for k in range(5))
    return s+x**5/120/(1-x/6)
def exp_lo(x): return sum(x**k/Q(__import__('math').factorial(k)) for k in range(8))
def sinh_hi(x): return x/(1-x*x/6)
def coshm1_hi(x): return x*x/2/(1-x*x/12)
# --- Bessel bounds (R_n <= b/(2(n+1)), R_n = b/(2(n+1)+b R_{n+1})) ---
def t_lo(b,depth=1):
    # lower bound on t=R_1 using R_{depth+1}<=b/(2(depth+2)) then alternate
    # exact alternating bounds: R_n lower if R_{n+1} upper
    R=b/(2*(depth+2))  # upper bound for R_{depth+1}
    up=True
    for n in range(depth,0,-1):
        R=b/(2*(n+1)+b*R); up=not up
    return R,up
def t_up(b): return b/(4+b*b/(6+b*b/8))
lo=lambda b: b/(4+b*b/6)
ok(lo(Q(4,3))==Q(9,29),"t>=9/29 at 4/3")
ok(lo(Q(20,13))==Q(195,557) and Q(195,557)>Q(7,20),"t>=195/557>7/20 at 20/13")
ok(lo(Q(3,2))==Q(12,35),"t>=12/35 at 3/2")
ok(lo(Q(15,8))==Q(240,587),"t>=240/587 at 15/8")
ok(lo(Q(1,2))==Q(12,97) and Q(12,97)>Q(1,10),"t>=12/97>1/10 at 1/2")
def t3(b,bR3):  # t >= b/(4 + b*(b/(6+bR3))) given lower bound bR3
    return b/(4+b*b/(6+bR3))
for b,thr,tt in [(Q(107,50),Q(1,2),Q(5,11)),(Q(7,4),Q(1,3),Q(39,100)),(Q(21,10),Q(1,2),None),(Q(2),Q(10,21),Q(68,157))]:
    bR3=b*b/(8+b*b/10)
    ok(bR3>=thr,f"bR3>={thr} at b={b}  (bR3 lower={float(bR3):.5f})")
    t=t3(b,thr)
    if tt is not None: ok(t>=tt,f"t>={tt} at b={b} (got {float(t):.6f})")
    if b==Q(21,10): ok(t==Q(1365,3041) and t*t>Q(1,5),"t=1365/3041, t^2>1/5 at 21/10")
ok(4+2*Q(107,50)**2/13<11*Q(107,50)/5,"4+2b^2/13<11b/5 at 107/50")
ok(t_up(Q(3,5))<=Q(4,27),"t<=4/27 at 3/5"); ok(t_up(Q(4,7))<=Q(17,120),"t<=17/120 at 4/7"); ok(t_up(Q(13,20))<Q(4,25),"t<4/25 at 13/20")
# --- link gas: cube/cuboid at t=3/8 ---
t=Q(3,8); c=4*t**6; s=4*t**10
ok(c>Q(1,90) and s>Q(1,4560),"c1>1/90, s1>1/4560 at t=3/8")
ok(79*15*Q(1,90)+366*23*Q(1,4560)>15 and 122*15*Q(1,90)+538*23*Q(1,4560)>23,"cube/cuboid path rows v=(15,23)")
ok(E_LO>Q(19,7),"e>19/7 so 7/19>1/e")
ok(E_LO*Q(3,8)>1+Q(1,64) and (1+Q(1,64))**64>=2,"3e/8>1+1/64,(1+1/64)^64>=2")
ok(1072*Q(5,11)**10>Q(3,8) and 4*Q(5,11)**10>Q(1,676) and Q(2**10,676)>1,"cuboid-only test")
# --- three species ---
c=4*Q(9,29)**6; ok(c>Q(71,20000) and Q(9,29)**4>Q(9,1000),"activities at 4/3")
c,s=Q(71,20000),Q(71,20000)*Q(9,1000); v=(1,Q(27,25),Q(6,5)); w=(c,s,c*c)
rows=[(79,1026,3960),(114,0,0),(132,0,0)]
ok(all(sum(n*a*x for n,a,x in zip(r,w,v))>Q(7,19)*v[i] for i,r in enumerate(rows)),"KP rows at 4/3")
ok(4*Q(7,20)**6>Q(11,1500) and Q(7,20)**4>Q(3,200),"activities at 20/13")
c=Q(11,1500); s=c*Q(3,200); w=(c,s,c*c); v=(1,Q(6,5),Q(7,5))
rows=[(79,1026,3960),(114,9*114,30*114),(132,9*132,30*132)]
ok(all(sum(n*a*x for n,a,x in zip(r,w,v))>v[i] for i,r in enumerate(rows)),"path rows at 20/13")
tt=Q(12,35); ok(tt**3>Q(1,25) and tt**4>Q(1,75),"(12/35)^3>1/25,(12/35)^4>1/75")
W=Q(4,625); w=(W,W/75,W*W); v=(1,Q(24,25),Q(11,10)); rows=[(39,513,1980),(57,0,0),(66,0,0)]
ok(all(sum(n*a*x for n,a,x in zip(r,w,v))>Q(3,8)*v[i] for i,r in enumerate(rows)),"predecessor rows at 3/2")
ok(W*2**8/Q(11,10)>1,"p_C>1 after 512 steps")
# --- face gas ---
tt=Q(39,100); ok(4*tt**6>Q(7,500) and tt**4>Q(23,1000),"face activities at 7/4")
c=Q(7,500); s=c*Q(23,1000); v=(1,Q(5,4)); rows=[(19,264),(28,210)]
ok(all(r[0]*c*v[0]+r[1]*s*v[1]>Q(7,19)*v[i] for i,r in enumerate(rows)),"face KP rows at 7/4")
c=Q(4,125); s=Q(4,3125); v=(1,Q(6,5))
ok(all(r[0]*c*v[0]+r[1]*s*v[1]>v[i] for i,r in enumerate(rows)),"face path rows at t^2=1/5")
tt=Q(68,157); ok(tt**3>Q(13,160) and tt**4>Q(7,200) and 4*Q(13,160)**2>=Q(33,1250),"face activities at 2")
c=Q(33,1250); s=c*Q(7,200); v=(1,Q(11,10)); rows=[(9,132),(14,42)]
ok(all(r[0]*c*v[0]+r[1]*s*v[1]>Q(371,1000)*v[i] for i,r in enumerate(rows)),"face predecessor rows at 2")
ok(E_LO*Q(371,1000)>1+Q(1,128) and (1+Q(1,128))**128>=2 and c*2**6/Q(11,10)>1,"face amplification")
# --- full gas b<=1/6 ---
A,X,Y=Q(33,40),Q(3,7),Q(3,80); H=1+Y
M=[Q(1),Q(32,75),Q(1,4),Q(64,375),Q(1,8),Q(256,2625),Q(5,64)]
def rowv(D,par,A,X,H,M,n=6,shift=0):
    tot=sum(comb(n-D,j)*M[j+shift]*X**j*H**(n-D-j) for j in range(par,n-D+1,2))
    if D==1 and par==0: tot-=1
    return A**D*tot
allrows={(D,p):rowv(D,p,A,X,H,M) for D in range(1,7) for p in (0,1) if not (D==6 and p==1)}
for k,vv in sorted(allrows.items()): print("   4D row D=%d parity=%d : %.5f"%(k[0],k[1],float(vv)))
ok(max(vv for (D,p),vv in allrows.items() if p==1)==allrows[(1,1)]<Q(999,1000),"odd rows max at D=1, <999/1000")
ok(max(vv for (D,p),vv in allrows.items() if p==0 and D>=2)==allrows[(2,0)]<Q(995,1000),"even rows D>=2 max at D=2, <995/1000")
ok(allrows[(1,0)]<Q(62,100),"D=1 even row <62/100")
M7=M+[Q(5,64)]
first=rowv(1,1,A,X,H,M7,shift=1); ok(first<Q(61,100),f"odd-root first row <61/100 ({float(first):.4f})")
b=Q(1,6); sh=sinh_hi(b); ch=coshm1_hi(b)
ok(sh==Q(36,215) and ch==Q(6,431),"sinh(1/6)<=36/215, cosh(1/6)-1<=6/431")
q=max(sh/(A**3*X),ch/(A**3*Y)); ok(q<Q(23,33),f"q<23/33 ({float(q):.5f})")
C=(Q(61,100)*X+Y)/A; ok(C<Q(4,11),"C<4/11")
ok(Q(23,33)**12<Q(1,75),"(23/33)^12<1/75"); ok(E_HI*Q(100,99)<Q(14,5),"e^{101/100}<14/5")
l=Q(1,12)+Q(1,1200); ok(Q(23,33)*exp_hi(l)<1,"q e^l<1")
ok(6*Q(4,11)*Q(1,75)*Q(14,5)==Q(336,4125),"6B_12=336/4125")
Hb=b/(1-b/2); ok(Hb==Q(2,11),"H_b<=2/11")
ok(b*Q(32,75)+b*b*exp_hi(b)/4<b/2,"int|h|<b/2")
ok(Hb*b/2<=Q(1,66),"H_b*(b/2)<=1/66")
ok(2*360*Q(14,5)/Q(66)**5<Q(1,100000) and 24*Q(14,5)*5/Q(24)**6<Q(1,100000),"small supports")
ok(Q(336,4125)+2*Q(1,100000)<Q(1,12),"KP total <1/12")
ok(4/(1-4*Q(1,10**6))<=Q(401,100),"401/100 geometric bound")
# --- purity ---
ok(Q(96,11)<16 and E_HI<Q(256,81) and 4*457<3*625,"purity constants: 96/11<16, e^{1/4}<4/3, 3/4>457/625")
# --- regular sheets ---
def Kshort(F):
    tot=1024
    h=F-8
    if 4*2+2<=F:
        p=sum(comb(36,j)*3**j for j in range(h//2+1))
        if h>=6: p+=8*3**6*(1+36*3 if h>=8 else 1)
        tot+=324*p
    if 4*3+2<=F:
        h=F-12; tot+=1024*sum(comb(108,j)*7**j for j in range(h//2+1))
    return tot
K={6:12,10:180,12:2_000_000,14:70_000_000,16:2_200_000_000}
for F in (12,14,16): print("   slice count F=%d: %d"%(F,Kshort(F))); ok(Kshort(F)<=K[F],f"K_{F} bound")
ls=Q(1,18)+Q(1,1800); e18=exp_hi(18*ls); ok(e18<Q(14,5),"e^{18 l*}<14/5")
def regcost(ts,tl):
    short=2*sum(n*ts**F for F,n in K.items()); tail=(Q(1,5)+Q(12,25))*(5*tl)**18
    return Q(401,100)*Q(14,5)*short, Q(401,100)*Q(14,5)*tail
a,bb=regcost(Q(3,20),Q(4,27)); ok(a<Q(17,1000) and bb<Q(37,1000),f"3/5: short {float(a):.5f}, tail {float(bb):.5f}")
a,bb=regcost(Q(1,7),Q(17,120)); ok(a+bb<Q(13,500),f"4/7: total {float(a+bb):.5f}")
ok(5*Q(4,27)*exp_hi(ls)<1,"5 t e^{l*}<1 at 3/5 (sup at F=18)")
ok(Q(1,18)-Q(54,1000)>=Q(1,800),"leaves |T|/800")
ok(exp_hi(Q(3,5))<2 and exp_hi(11*ls)<2 and exp_hi(Q(13,20))<2,"e^{3/5},e^{11l*},e^{13/20}<2")
ok(360*Q(401,100)*Q(3,20)**10*2<Q(1,50000),"three-disc family at 3/5")
ok(Q(13,500)<Q(1,36) and Q(13,500)+Q(1,50000)+Q(1,800)<Q(1,36),"forest budget")
ts=Q(4,25); short=sum(n*ts**F for F,n in K.items())/3; tail=Q(1,5)*(5*ts)**18
ok(Q(401,100)*Q(14,5)*short<Q(64,10000) and Q(401,100)*Q(14,5)*tail<Q(406,10000),"face regular short/tail at 13/20")
ok(5*ts*exp_hi(ls)<1,"5te^{l*}<1 at 13/20")
ok(66*2*Q(401,100)*ts**10<Q(1,100000),"eleven-face family")
ok(Q(47,1000)+Q(1,100000)+Q(1,125)<Q(1,18),"face remainder budget")
# --- fundamental majorant ---
ok(Q(12,97)**3>Q(1,1250),"t^3>1/1250 at b=1/2")
# --- U(1) ---
ok(Q(3,2)*sinh_hi(Q(1,9))<=Q(36,215),"(3/2)sinh(1/9)<=36/215")
ok(coshm1_hi(Q(1,9))<=Q(6,431),"cosh(1/9)-1<=6/431")
ok(Q(1,9)*(Q(16,25)+Q(1,9)*exp_hi(Q(1,9))/2)<Q(1,12),"U(1) int|h|<1/12")
ok(Q(1,9)/(1-Q(1,18))*Q(1,12)<=Q(1,66),"U(1) H*int|h|<=1/66")
ok(24*Q(14,5)*3/Q(18)**6<Q(1,100000),"U(1) cubes")
tu=Q(1)/(2+Q(1,4)); ok(tu==Q(4,9) and 158*tu**6>1,"U(1) converse at b=1")
tu=Q(6,5)/(2+Q(36,25)/4); ok(tu==Q(30,59) and tu>Q(1,2),"U(1) t_U at 6/5")
c,s=2*Q(1,2)**6,2*Q(1,2)**10; ok(19*c+264*s>1 and 28*c+210*s>1,"U(1) face rows")
# --- 5D ---
A,X,Y=Q(3,4),Q(3,10),Q(1,40); H=1+Y
M5=[Q(1),Q(32,75),Q(1,4),Q(64,375),Q(1,8),Q(256,2625),Q(5,64),Q(5,64),Q(5,64)]
r5={(D,p):rowv(D,p,A,X,H,M5,n=8) for D in range(1,9) for p in (0,1) if not(D==8 and p==1)}
ok(max(r5.values())<1,f"all 5D rows <1 (max {float(max(r5.values())):.4f} at {max(r5,key=r5.get)})")
ok(rowv(1,1,A,X,H,M5,n=8,shift=1)<1,"5D odd-root first row <1")
b=Q(1,16); q5=max(sinh_hi(b)/(A**3*X),coshm1_hi(b)/(A**3*Y)); ok(q5<=Q(1,2),"5D q<=1/2")
ok((X+Y)/A==Q(13,30),"5D C=13/30")
l5=Q(1,6)+Q(1,1200); ok(exp_hi(6*l5)<Q(14,5) and q5*exp_hi(l5)<1,"5D e^{6l}<14/5, qe^l<1")
ok(8*Q(13,30)*Q(1,64)*Q(14,5)<Q(1,6),"5D KP load")
ok(Q(52,3)<32,"5D purity constant")
ok(748*Q(12,35)**6>1,"5D converse")
ok(Q(31,54)+Q(732,1944)*Q(6,5)>1 and Q(48,54)+Q(600,1944)*Q(6,5)>Q(6,5),"5D face rows")
ok(6*240**2>587**2,"5D face t^2>1/6 at 15/8")
# --- K7 ---
for b,al in [(Q(3,2),Q(2,3)),(Q(7,5),Q(6,5))]:
    t=lo(b)
    ok(t*(1+al*(1+12/b**2)+9*al/(8*b))>3*(1+al)/8+3*al/b,f"K7 tilt at {b},{al} (t={t})")
ok(lo(Q(7,5))==Q(210,649),"t>=210/649 at 7/5")
x=Q(2,109); ok(x+x*x/2+x**3/6/(1-x/4)<=Q(1,54),"e^{2/109}-1<=1/54")
A,X=Q(2,3),Q(1,8); ok(A*((1+X)**7-1)<1 and A*A*(1+X)**6<1,"K7 untyped rows")
ok(Q(1,54)/(A**3*X)==Q(1,2) and X/A==Q(3,16),"K7 q, C")
ok(8*Q(3,16)*Q(1,64)*exp_hi(Q(5,4))<Q(1,6) and Q(1,2)*exp_hi(Q(5,24))<1,"K7 load")
print("FAILS:",fails)
