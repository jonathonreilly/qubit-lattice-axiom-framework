# independent check of every numerical inequality quoted in Section 1 (used in App. C) and in App. C
from math import log, exp, e
ok=True
def chk(name, lhs, rhs, strict=False):
    global ok
    good = lhs <= rhs + 0.0
    if not good: ok=False
    print(("ok   " if good else "FAIL ")+name, "%.6g <= %.6g"%(lhs,rhs))
# 1.2
chk("S<=e^.1-1<.106", exp(.1)-1, .106)
chk("S^2 <= .0113", (exp(.1)-1)**2, .0113)
chk("(e^d-1)/d", (exp(.1)-1)/.1, 1.0518)
chk("S<=.54d", 1.0113*1.0518/2, .54)
chk("2*(.54)^2", 2*.54**2, .6)
# Thm 1
ep=0.01
s2=2+.6*ep; chk("step2", s2, 2.006)
chk("step3 last", .6*2.006**2, 2.42)
chk("step3", 2*2.006+2.42*ep, 4.04)
chk("step4", 2*4.04+.6*4.04**2*ep, 8.2); chk("step4 <=1/10", 8.2*ep,.1)
chk("step5", .6*8.2**2, 50)
# C.1
chk("4log2", 4*log(2), 2.8)
# C.2
chk("4.04/50", 4.04/50, .081)
eta0=.081*.5
chk("eta<=.0405", eta0, .0405)
chk("2eta+.6eta^2", 2+.6*eta0, 2.03)
chk("2.03 eta<=.1", 2.03*eta0, .1)
chk(".6*2.03^2", .6*2.03**2, 2.5)
chk("2.5*.081^2<=.081", 2.5*.081**2, .081)
chk("d=3: .6*.081^2 <= .081", .6*.081**2, .081)
chk("d0 p=k:", .6*2.006**2, 2.42); chk("2.42/2500", 2.42/2500, .001)
chk(".6*.081<=.05", .6*.081, .05)
chk("1.1", 2*.05+1, 1.1)
s=sum(4.0**(-1-i-(2**i-1)) for i in range(0,8)); chk("sum", s, .267)
chk("v_p", .001+1.1*.081*.267, .025); chk("1.1*.081", 1.1*.081,.0892)
# d=3 version of (b): v_{p+1} <= 2 v_p + eta_p ; compare with .025*4^{p-k} q^{2^k} on a grid of x=q^{2^k}
worst=0
for m in range(1,2001):
    x=.25*m/2000
    v=.001*x
    for r in range(0,8):       # p=k+r
        worst=max(worst, v/(.025*4**r*x))
        v=2*v+.081*x**(2**r)
chk("d=3 (b) ratio", worst, 1.0)
worst=0
for m in range(1,2001):
    x=.25*m/2000
    v=.001*x
    for r in range(0,8):
        worst=max(worst, v/(.025*4**r*x))
        # d=4: v' <= 2(2v + d2)+ d3, d2<=.6 eta_{p-1}^2 = .6*.081^2 q^{2^p}, d3<=eta_p
        v=2*(2*v+.6*.081**2*x**(2**r))+.081*x**(2**r)
chk("d=4 (b) ratio", worst, 1.0)
# C.3
chk("G0", 2.8*.54*.1, .16)
chk("j sup of .1*4^{j-2^j}", max(.1*4.0**(j-2**j) for j in range(0,12)), .025)
chk("e^.075/16", exp(.075)/16, .0674)
chk("8+4.06", 8+2*2.03, 12.1)
chk(".081/4", .081/4, .021)
chk("16*12.1*.081+12.1*.021", 16*12.1*.081+12.1*.021, 16)
chk("2.8*.0674", 2.8*.0674, .189); chk("256*.189", 256*.189, 49)
chk("j=0", 49*.16**4*(1/65.)**3+16, 16.01); chk("16.01<=65/4", 16.01, 65/4.)
chk("49/256+16/65^4", 49/256.+16/65.**4, .25)
# C.5
chk("4*.54*15.25/50", 4*.54*(1+2.006+4.04+8.2)/50, .7)
chk("4*.54*3.03*.081", 4*.54*(1+2.03)*.081, .54)
xs=.5; chk("sum .54 x^{2^i}/x", .54*sum(xs**(2**i) for i in range(0,10))/xs, 1.1)
# C.6 / C.0
chk("log65", log(65), 4.2)
print("sigma kappa=4,q=1/2:", (16*log(2)-4.2)/1024, " >= .0067 ?", (16*log(2)-4.2)/1024>=.0067)
for k in range(1,8): print("  kappa",k,"sigma*n0n1 =", (2**k*log(2)-4.2)/4**(k+1))
print("Consequence 2: 2log20-4.2 =", 2*log(20)-4.2, " 2*log2/10 =", .2*log(2))
print("  inf_k ((2log20-4.2)+.138k)/(16*32k) -> .138/512 =", .138/512, ">=2.6e-4 ?", .138/512>=2.6e-4)
print("  65Q for q=1/20,kappa=1:", 65/400.)
print("ALL OK" if ok else "SOME FAIL")
