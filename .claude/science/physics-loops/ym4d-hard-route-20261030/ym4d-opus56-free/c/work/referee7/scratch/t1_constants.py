# every explicit numerical inequality of Sections 1,2,3.1,3.2,5.2,6.5,7,9 (independent recomputation)
from math import *
ok=True
def chk(name,cond,info=""):
    global ok
    print(("ok   " if cond else "FAIL ")+name+("   "+str(info) if info!="" else ""))
    ok = ok and cond
# Lemma 1.2: scan worst case over S given d: d=log((1+S)^2/(1+S')), S' in [0,min(S,S^2)]; smallest d for given S is S'=S^2 (S<1)
w=0; w2=0
for i in range(1,200000):
    S=i/200000*0.2
    d=log((1+S)**2/(1+S*S))
    if d<=0.1:
        w=max(w,S/d); w2=max(w2, 2*log(1+S*S)/d**2)
chk("1.2(b) S<=0.54 d", w<=0.54, w); chk("1.2(c) d'<=0.6 d^2", w2<=0.6, w2)
e=0.01
s1=0.6*e**2; s2=2*e+s1; s3=2*s2+0.6*s2**2; s4=2*s3+0.6*s3**2; s5=0.6*s4**2
chk("step2 2.006", s2<=2.006*e*(1+1e-12), s2/e); chk("step3 4.04", s3<=4.04*e, s3/e); chk("step4 8.2", s4<=8.2*e, s4/e); chk("step5 50", s5<=50*e*e, s5/e/e)
z0=2.0**-10
z1=0.6*(2*z0+0.6*z0**2)**2
chk("2.2 zeta1<=2.5 z0^2", z1<=2.5*z0**2, z1/z0**2); chk("2.2 8 zeta1<=2e-5", 8*2.5*2.0**-20<=2e-5, 8*2.5*2.0**-20)
eps=2e-5+128*3e-5
chk("2.3 eps<1/100", eps<0.01, eps); chk("2.3 50eps<1/5", 50*eps<0.2, 50*eps); chk("rates", log(5)/2>0.8 and log(5)>1.6)
# Lemma 3.1
chk("3.1a 4.04/50<=0.081", 4.04/50<=0.081); chk("3.1a p_i<=0.017", 0.081/5<=0.017)
chk("3.1a 2.02", 2+0.6*0.02<=2.02); chk("3.1a 2.5", 0.6*2.02**2<=2.5); chk("3.1a .21", 2.5*0.081<=0.21); chk("3.1a .084",0.21/2.5<=0.084+1e-15)
chk("3.1a S bounds", 0.54*2.02*0.084<=1 and (0.54*0.084)**2<=1)
# (b): 5^-M/50+6 sum_{l>b}4^{b-l}5^{-2^l} <= 5^-M/50 + 2*5^{-2M}
bad=[]
for b in range(1,6):
    M=2**b
    s=sum(6*4.0**(-j)*5.0**(-(2**(b+j))+2*M) for j in range(1,6) if 2**(b+j)-2*M<400)
    if s>2: bad.append(b)
    if 5.0**-M/50+2*5.0**(-2*M) > 5.0**-M: bad.append(-b)
chk("3.1b sums", bad==[], bad)
bad=[]
for b in range(3,8):
    M=2**b
    s=2.006/50+6*sum(4.0**(-j-1)*5.0**(-(2**(b+j))+M/2) for j in range(0,6) if 2**(b+j)-M/2<400)
    if s>0.05 or 2.006/50>0.041: bad.append(b)
chk("3.1c 0.05", bad==[])
chk("3.1c 0.06", 2*0.05/64+2*5.0**-4<=0.06, 2*0.05/64+2*5.0**-4)
chk("3.2 log4<=2^k(log5-1),k=2", log(4)<=4*(log(5)-1), 4*(log(5)-1))
chk("1-rho>=0.9/R (R>=8)", all(1-exp(-1/R)>=0.9/R for R in range(8,5000,2)))
chk("(1-s)(1+s)^-2>=1-3s", all((1-s)/(1+s)**2>=1-3*s for s in [i/1000 for i in range(0,1000)]))
# cor 3.7 : zeta/3+zeta/12+zeta/4 = 2zeta/3
chk("3.7", abs(1/3+1/12+1/4-2/3)<1e-12 and 1+2*(2/3)<=3)
# 5.2 exponents
chk("2nd: 2/5+ (2/3)log2(2/5) = -0.48", abs(0.4+2/3*log(0.4,2)+0.48)<0.005, 0.4+2/3*log(0.4,2))
chk("M(k)<=2^(k-1) for k>=7", all(M<=2**(k-1) for k in range(7,200) for M in [2**ceil(log2(4*k))]))
mono=True; prev=0
for k in range(1,5000):
    M=1
    while M<4*k: M*=2
    if not (4*k<=M<8*k) or M<prev: mono=False
    prev=M
chk("M(l) in [4l,8l), monotone", mono)
# 6.5
chk("kappa_j>=0.45", 1-(0.5+0.001)/0.95>=0.45, 1-(0.501)/0.95); chk("0.688", 0.55/(-log(0.45))>=0.688, 0.55/(-log(0.45)))
chk("0.95*0.688>=0.65", 0.95*0.688>=0.65); chk(".65*1.4=.91", abs(0.65*1.4-0.91)<1e-12)
chk("-log(1-u)<=u+u^2,u<=1/2", all(-log(1-u)<=u+u*u+1e-15 for u in [i/2000 for i in range(0,1001)]))
# 7.3
chk("rates tr.", log(2)/10/8>=0.008, log(2)/80); chk("rates long.", 0.069/sqrt(32)>=0.01, 0.069/sqrt(32))
# Sec 9: K1
best=0
for k in range(3,900):
    M=1
    while M<4*k: M*=2
    v=(10**3*k**2*M**6*2.0**(-k/10)) if k<9000 else 0
    v=v**1.25
    if 2.0**k>=v: best=max(best,(v,k))if best else (v,k)
print("Sec 9: K_1 needed (all other constants 1):", best)
print("ALL OK" if ok else "SOME FAIL")
