# Every numerical inequality used in Appendix C (Lemmas C.1-C.5, Proposition C.3, Theorem 6).
from math import log, exp
ok=True
def chk(name,a,b):
    global ok
    good = a<=b
    ok = ok and good
    print(("ok  " if good else "BAD ")+name, "%.6g <= %.6g"%(a,b))
chk("C.1(a): 4 log 2 <= 2.8",4*log(2),2.8)
chk("eta_p <= 0.0405 (p>=0,q<=1/2)",0.081*0.5,0.0405)
chk("base (a): 4.04/50 <= 0.081",4.04/50,0.081)
eta=0.0405
chk("2 eta+0.6 eta^2 <= 2.03 eta",2+0.6*eta,2.03)
chk("2.03 eta <= 1/10",2.03*eta,0.1)
chk("0.6*2.03^2 <= 2.5",0.6*2.03**2,2.5)
chk("2.5*0.081^2 <= 0.081",2.5*0.081**2,0.081)
chk("base (b): 0.6*2.006^2 <= 2.42",0.6*2.006**2,2.42)
chk("2.42/2500 <= 0.001",2.42/2500,0.001)
chk("2*0.6*0.081^2 <= 0.1*0.081",2*0.6*0.081**2,0.1*0.081)
s=sum(4.0**(-1-i)*4.0**(-(2**i-1)) for i in range(8))
chk("sum <= 0.267",s,0.267)
chk("0.001+1.1*0.081*0.267 <= 0.025",0.001+1.1*0.081*0.267,0.025)
# d=3: v_{p+1} <= 2 v_p + eta_p
s3=sum(2.0**(-1-i)*4.0**(-(2**i-1)) for i in range(8))
chk("d=3: 2^{p-k}(0.001+0.081*sum) <= 0.025*4^{p-k} at p=k+1",2*(0.001+0.081*0.5),0.025*4)
# direct simulation of the worst case of the recursions for v_p (d=3,4), q^{2^k}=x<=1/4
for x in (0.25,0.1,0.01,1e-4):
    v4=v3=0.001*x; 
    for m in range(0,9):
        bound=0.025*4**m*x
        if v4>bound or v3>bound: ok=False; print("BAD v",x,m)
        e=0.081*x**(2**m); v4=4*v4+1.1*e; v3=2*v3+e
chk("start: 0.54*0.1 <= 0.054",0.54*0.1,0.054+1e-15)
chk("start: 2.8*0.054 <= 0.16",2.8*0.054,0.16)
chk("max_j 0.1*4^{j-2^j} <= 0.025",max(0.1*4.0**(j-2**j) for j in range(8)),0.025)
chk("e^{3*0.025}/16 <= 0.0674",exp(0.075)/16,0.0674)
chk("2.8*0.0674 <= 0.189",2.8*0.0674,0.189)
chk("256*0.189 <= 49",256*0.189,49)
chk("8+2*2.03 <= 12.1",8+2*2.03,12.1)
chk("0.081/4 <= 0.021",0.081/4,0.021)
chk("16*12.1*0.081+12.1*0.021 <= 16",16*12.1*0.081+12.1*0.021,16)
chk("49*0.16^4/64+16 <= 16.01",49*0.16**4/64+16,16.01)
chk("16.01 <= 65/4",16.01,65/4)
chk("49/256+16/65^4 <= 1/4",49/256+16/65**4,0.25)
chk("log 65 <= 4.2",log(65),4.2)
chk("0.0067 <= (16 log 2-4.2)/1024",0.0067,(16*log(2)-4.2)/1024)
chk("C.5: 4*0.54*(1+2.006+4.04+8.2)/50 <= 0.7",4*0.54*(1+2.006+4.04+8.2)/50,0.7)
chk("C.5: 4*0.54*3.03*0.081 <= 0.54",4*0.54*3.03*0.081,0.54)
y=0.5; chk("C.5: sum",0.54*sum(y**(2**i) for i in range(8))/y,1.1)
chk("Theorem 3 region: 2.6e-4*16*32 <= 0.138",2.6e-4*16*32,0.138)
chk("2 log 20 - 4.2 >= 0",0,2*log(20)-4.2)
chk("0.138 <= 0.2 log 2",0.138,0.2*log(2))
# simulate the G recursion itself with equality, 65Q<1
for Q in (1/65.01,1/100,1/1000,1e-6):
    G=0.16*Q
    for j in range(0,4):
        G=49*G**4+16*Q**(4**j)
        b=0.25*(65*Q)**(4**j)
        if G>b: ok=False; print("BAD G",Q,j+1,G,b)
best=max(range(1,9),key=lambda k:(2**k*log(2)-4.2)/4**(k+1))
print("best kappa at q=1/2:",best,(2**best*log(2)-4.2)/4**(best+1))
print("ALL OK" if ok else "FAILED")
