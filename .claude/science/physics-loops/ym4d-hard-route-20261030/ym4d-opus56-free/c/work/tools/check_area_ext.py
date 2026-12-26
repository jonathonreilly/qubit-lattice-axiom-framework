# constants of C.8 (other groups) and C.9 (positive temperature)
from math import log, exp
ok=True
def chk(n,a,b):
    global ok; g=a<=b; ok=ok and g; print(("ok  " if g else "BAD ")+n,"%.6g <= %.6g"%(a,b))
# C.9: three growing directions, one fixed.  x<=1/100
x=0.01
a1=2+0.6*x; chk("2+0.6x <= 2.006",a1,2.006+1e-12)
a2=2*2.006+0.6*2.006**2*x; chk("<= 4.04",a2,4.04)
chk("0.6*4.04^2 <= 10",0.6*4.04**2,10)
chk("0.54*0.6 <= 0.33",0.54*0.6,0.33)
# C.8: central element of order p.  o<=g ; g<=2 log2 * p * o if p*o<=1/2
for p in (2,3,4,5,6,8,10,20,50,100):
    e=exp(0.075)
    a=256*2*log(2)*p*e          # coefficient of G^4
    c=(2*a)**(-1/3.)            # a c^3 = 1/2
    b=16.0                      # errors as before
    A=2*(b+1)/c                 # c*A=2*(b+1)
    good=True
    for frac in (0.999,0.5,0.1,1e-3):
        Q=min(0.25,frac/A)
        if A*Q>=1: continue
        G=2*log(2)*p*0.054*Q    # start, needs p*0.054Q<=1/2
        if p*0.054*Q>0.5: good=False
        for j in range(0,5):
            # condition p*o' <= 1/2 with o'<= e G^4
            if p*e*G**4>0.5: good=False
            G=a*G**4+b*Q**(4**j)
            if G>c*(A*Q)**(4**j)*(1+1e-12): good=False
    print("p=%d  coefficient %.0f  c=%.4f  A=%.1f  log A=%.2f  recursion %s"%(p,a,c,A,log(A),"ok" if good else "BAD")); ok=ok and good
print("ALL OK" if ok else "FAILED")
