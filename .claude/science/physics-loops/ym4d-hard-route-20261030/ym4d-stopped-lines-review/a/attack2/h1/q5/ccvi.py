# Own recomputation of the numerical tests of CCVI (MT 24540-24716): (1407)-(1415), (1418), following my own reading of the path sums.
from math import sqrt,exp,log
s=.74;v=.204;x=.2033;rho=.687;b0=.8245;t0=1+b0*b0/24;g=12/13
def chk(n,a,b,op="<="):
    ok=a<=b if op=="<=" else a>=b
    print("%-44s %.6g %s %.6g %s"%(n,a,op,b,"ok" if ok else "VIOLATED")); assert ok
d=max(rho,s**(g/2));H=d*d;A=max(H,sqrt(H*rho),rho**1.5);q=(v**2+v**4)/((1+v**2)*(1+v**4));B=1-q*(1+d-2*H)
l=B*(v+v**3)/(1-v**4);o=2*A*v*v/(1-v**4);r0=2*v**4/(1-v**4);u0=2*l+o+r0
p,j,pf,jf=.3,.585,30,58;y=2*p+j;f0=2*v/(1-v)
chk("p+2j>=1",p+2*j,1,">=");chk("y>=1",y,1,">=");chk("v(p+2j)<=p",v*(p+2*j),p);chk("v+v^3<=l y",v+v**3,l*y);chk("u0 y<=j",u0*y,j);chk("(2l+r0)y+2v^2<=j",(2*l+r0)*y+2*v*v,j)
Ls=2*p+2*(2*(v+v*v+v**3)*y+2*v**4);chk("2 t0 L_*",2*t0*Ls,15/4)
chk("v(1+pf+2jf)<=pf",v*(1+pf+2*jf),pf);chk("f0+u0(2pf+jf)<=jf",f0+u0*(2*pf+jf),jf);Lf=2*pf+2*f0*(1+2*pf+jf);chk("4 t0 L_f",4*t0*Lf,800)
chk("(1411) 16+16x/(v-x)",16+16*x/(v-x),4700)
c=.00564;h=4*(b0/(4+b0*b0/6))**6;f=4*x**6;ws=h+rho*f;wu=h+f;Y=(2+.7*(1+rho))*c-4.9*ws-3.85*wu
chk("g_* = 6Y+144w_u+c",6*Y+144*wu+c,.17);chk("(1412)",7.5+log(4)+4*.17+2*800e-6+.25,10);chk("(1413)",16*4700e-11,1e-6)
eta=1e-6;R=(2*(.09878+.0304)+eta)/(2*s-1);chk("(1414)",eta/(1-R)**2,1e-5)
z=exp(-29)*1.0001;chk("(1418) a",30*z/(1-16384*z),1e-11);chk("(1418) b",960*z/(1-16384*z)**2,1e-6)
print("without the discounts (A=B=1): u0 y = %.4f against j = %.3f"%((2*(v+v**3)/(1-v**4)+2*v*v/(1-v**4)+r0)*y,j))
