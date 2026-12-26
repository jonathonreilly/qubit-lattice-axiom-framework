# Sections 5.2, 7.1, 7.3: choice of scales, size of errors, in logs (base 2)
import math, random
random.seed(4)
def Mof(l):
    m=1
    while m<4*l: m*=2
    assert 4*l<=m<8*l
    return m
assert all(Mof(l+1)>=Mof(l) for l in range(1,5000))
print("M(l) nondecreasing up to 5000; M(1..10) =",[Mof(l) for l in range(1,11)])
print("2^{k-1}>=M(k) first holds for all k >=",min(k0 for k0 in range(1,40) if all(2**(k-1)>=Mof(k) for k in range(k0,200))))
bad=0; ks=[]
for _ in range(20000):
    beta=10**random.uniform(-3,3); lr=max(2.0,random.uniform(0,3)*(1+beta)/math.log(2))  # log2 r
    lK1=random.uniform(7,60)                        # log2 K_1
    lbL=2*lK1+10*math.log2(1+beta)+2*lr+random.choice([0,random.uniform(0,.01),random.uniform(0,200)])   # log2 beta_L
    k=1
    while 2*(k+1+lr)<math.log2(Mof(k))+lbL: k+=1
    M=Mof(k); la=k+1+lr
    s2=2*la-lbL                                       # log2(a^2/beta_L)
    ok=(math.log2(M)<=s2+1e-9 and s2<math.log2(M)+2+1e-9)
    ok&=(k>=lK1+5*math.log2(1+beta)-1e-9)
    ok&=(2**(k-1)>=M and M>=max(8,4*k) and 2+2*math.log2(M)<=2*la)
    bad+=not ok; ks.append(k-lK1-5*math.log2(1+beta))
print("violations of (S1)-(S3) and consequences:",bad,"   min(k-log2(K1(1+b)^5)) =",min(ks))
# error list with D^2 = C0 (1+beta) log a ; worst case allowed by (S3): (1+beta)=(2^k/K1)^{1/5}, log a <= C1 k (1+beta)
def total(k,lK1,C):
    M=8*k
    lb=(k-lK1)/5                 # log2(1+beta)
    lD2=math.log2(C)+2*lb+math.log2(k)
    e1=2*lD2+6*math.log2(M)-k
    e2=lD2+3*math.log2(M)+(4*k/6)*math.log2(.4)
    e3=lD2+3*math.log2(M)-2**min(k-1,60)/3*math.log2(5)
    x=2**min(lD2+3*math.log2(M)+math.log2(C),900); e4=(x-(.225)*2.0**k)*math.log2(math.e) if k<1000 else -1e9
    e5=2*k-4*k*math.log2(5); e6=2*math.log2(4*k)-.9*4*k*math.log2(math.e)
    return [e+math.log2(C) for e in (e1,e2,e3,e4,e5,e6)]
for C in (1,10,100,1e4):
    # minimal log2 K1 such that for all k>=log2 K1 every term <= 1e-3 2^{-k/10}/50
    for lK1 in range(5,400):
        if all(max(total(k,lK1,C))<=math.log2(1e-3/50)-k/10 for k in range(lK1,lK1+900)): break
    print("all constants C =",C,": smallest log10 K_1 ~",round(lK1*math.log10(2),1)," => K=K_1^2 ~ 10^%.0f"%(2*lK1*math.log10(2)))
# rates
print("log2/10 =",math.log(2)/10," .069/8 =",.069/8," .069/sqrt(32) =",.069/math.sqrt(32))
print("6.5: .55/-log(.45) =",.55/-math.log(.45)," .95*.688 =",.95*.688," .65*1.4 =",.65*1.4)
print("(1-u)>=exp(-u-u^2) on [0,1/2]:",min(math.log(1-u/1000)+u/1000+(u/1000)**2 for u in range(0,501)))
print("Corollary: min beta(1+beta^-1/2)^2 =",min(b*(1+b**-.5)**2 for b in [10**(i/50) for i in range(-400,400)])," max beta/(1+beta)^10 =",max(b/(1+b)**10 for b in [10**(i/50) for i in range(-400,400)]))
