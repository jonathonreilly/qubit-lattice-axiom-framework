# Exact / high precision checks of the numerical constants used in anchor-gap-v2.md. Plain Python.
from fractions import Fraction as F
import math
ok=lambda name,c: print(("PASS " if c else "FAIL ")+name)
# 1.2 : S<1, d<=1/10  => S<=0.54 d ; d'<=0.6 d^2.  e^x upper bound by series with rational remainder
def exp_up(x,N=30):  # rational upper bound of e^x for 0<=x<=1
    s=F(0);t=F(1)
    for k in range(N): s+=t; t=t*x/(k+1)
    return s+2*t
e01=exp_up(F(1,10))
Smax=e01-1; ok("1.2 S<=e^0.1-1<0.106",Smax<F(106,1000))
slope=(e01-1)/F(1,10)                    # (e^d-1)/d is increasing in d
ok("1.2 S<=0.54 d",(1+Smax**2)*slope/2<=F(54,100))
ok("1.2 2 S^2 <= 0.6 d^2",2*F(54,100)**2<=F(6,10))
# Theorem 1, all bounds are eps*(polynomial with non-negative coefficients): worst case eps=1/100
e=F(1,100)
s2=2*e+F(6,10)*e**2;               ok("step 2: 2.006 eps",s2<=F(2006,1000)*e)
s3=2*F(2006,1000)*e+F(6,10)*(F(2006,1000)*e)**2; ok("step 3: 4.04 eps",s3<=F(404,100)*e)
s4=2*F(404,100)*e+F(6,10)*(F(404,100)*e)**2;     ok("step 4: 8.2 eps <= 1/10",s4<=F(82,10)*e and F(82,10)*e<=F(1,10))
ok("step 5: 0.6*8.2^2<=50",F(6,10)*F(82,10)**2<=50)
ok("0.54 eps <= 50 eps",F(54,100)<=50)
# 2.2, 2.3
z0=F(1,2**10); q=2*z0+F(6,10)*z0**2
ok("2.2 2 z0+0.6 z0^2<=2.001 z0",q<=F(2001,1000)*z0); z1=F(6,10)*(F(2001,1000)*z0)**2
ok("2.2 z1<=2.5 z0^2",z1<=F(25,10)*z0**2); ok("2.2 8 z1<=2e-5",8*F(25,10)*z0**2<=F(2,10**5))
ok("2.3 50 eps<1/5",50*(F(2,10**5)+128*F(3,10**5))<F(1,5))
ok("2.3 rates",math.log(5)/2>0.8 and math.log(5)>1.6)
# 3.1
p=F(404,100)*F(1,5)/50; ok("3.1a p(i)<=0.017",p<=F(17,1000)); ok("3.1a 4.04/50<=0.081",F(404,5000)<=F(81,1000))
ok("3.1a 2p+0.6p^2<=2.02p for p<=0.02",2+F(6,10)*F(2,100)<=F(202,100)); ok("3.1a 0.6*2.02^2<=2.5",F(6,10)*F(202,100)**2<=F(25,10))
ok("3.1a 2.5*0.081<=0.21",F(25,10)*F(81,1000)<=F(21,100)); ok("3.1a next p<=0.02",F(25,10)*F(2,100)**2<=F(2,100))
ok("3.1a S bounds<=5^-2^k",F(54,100)*F(84,1000)<=1 and F(54,100)*F(202,100)*F(84,1000)<=1 and (F(54,100)*F(84,1000))**2<=1)
# (b) worst case M=2: 6*sum_{m>=1} 4^{-m} 5^{-M 2^m} <= 2*5^{-2M};  5^-M/50+2*5^-2M<=5^-M
s=sum(F(6)*F(1,4**m)*F(1,5**(2*2**m)) for m in range(1,7))+F(1,10**60); ok("3.1b series",s<=2*F(1,5**4))
ok("3.1b sum",F(1,50)+2*F(1,25)<=1)
# (c) M>=8, b>=3
s=sum(F(6)*F(1,4**(m+1))*F(1,5**(8*2**m)) for m in range(0,5))+F(1,10**60)
ok("3.1c bracket <=0.05*5^-M/2",F(2006,1000)/50<=F(41,1000) and F(41,1000)*F(1,5**4)+s<=F(5,100)*F(1,5**4))
ok("3.1c last step <=0.06*4^k*5^-M/2",2*F(5,100)/64+2*F(1,5**4)/64<=F(6,100))
ok("3.1c mu1<=2/5",abs(4**0.5/5-0.4)<1e-12)
# 3.2
ok("3.2 log4<=2^k(log5-1), k>=2",math.log(4)<=4*(math.log(5)-1)); ok("3.2 (1-s)/(1+s)^2>=1-3s at s=5^-4",(1-F(1,625))/(1+F(1,625))**2>=1-3*F(1,625))
ok("1-rho>=0.9/R, R>=8",(1-math.exp(-1/8))*8>=0.9)
ok("cosh x -1<=x^2/2*... : (cosh1-1)/2<=1/2",(math.cosh(1)-1)/2<=0.5)
# 6.4, 6.5
ok("eps_rho=1/50",F(1,2)*F(1,25)==F(1,50)); ok("kappa>=0.45",(0.5+0.0225)/0.95<=0.55+1e-9)
ok("(1-k)/(-log k)>=0.688 at 0.45",0.55/(-math.log(0.45))>=0.688); ok("0.95*0.688>=0.65",0.95*0.688>=0.65); ok("0.65*1.4=0.91",abs(0.65*1.4-0.91)<1e-12)
# 7.3
ok("rates transverse",0.069/8>=0.008); ok("rates longitudinal",0.069/math.sqrt(32)>=0.01); ok("log2/10>=0.069",math.log(2)/10>=0.069)
# exponents in 5.2
ok("2^{0.4k}(2/5)^{2k/3}<=2^{-0.48k}",0.4+(2/3)*math.log2(0.4)<=-0.48)
