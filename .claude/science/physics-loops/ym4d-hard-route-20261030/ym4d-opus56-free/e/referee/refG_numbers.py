# Recomputation of all scalar constants of (1967)-(2012), written from the text with the exact Bessel data; no use of the Lean files.
import math
from refG_bessel_f import Phi,r
ok=lambda n,v,c,s='<': print("%-78s %-14.9g %s %-12g %s"%(n,v,s,c,"ok" if (v<c if s=='<' else v>c) else "**FAIL**"))
b=.85; v=b*b/4
print("--- one-face bound (1967)")
d=17/4000
worst=max(math.sinh(t)**2/math.cosh(t)-d-.95*t*t for t in [i*b/20000 for i in range(20001)]); ok("max sinh^2/cosh - d - .95 t^2 on [0,b]",worst,1e-12)
eta=.95*v/(d+.95*v); p=(d+.95*v)/Phi(b); ok("p",p,.161)
ok("int f_H for C",sum(r(n,b)**9 for n in range(0,30,2)),1+1e-10)
aC2=[ ((1 if n==0 else 0)+Phi(2*b)*r(n,2*b))/(2*Phi(b)**2) for n in range(0,30,2)]
ok("int f_H^2 for C",sum(a**9 for a in aC2),1.08)
ok("int f_H for D",1+(eta/3)**9,1.0001); aD2=[1+eta**2,(2*eta+eta**2)/3,eta**2/5]; ok("int f_H^2 for D",sum(a**9 for a in aD2),514)
rc=.141*(3*.003)**3; ok("C edge price",sum((n+1)*r(n,b)**2*((n+1)/3)**.25 for n in range(2,30,2)),.003)
z=.415; P=.161
Z0=(1+1e-10+math.sqrt(1.08*rc))**3; Z1=(1.0001+math.sqrt(514*rc))**3; Z2=(1.0001+math.sqrt(1.08*.141))**3; Z3=(1.0001+(6/27+36/243)*(1+3/3**9)+9/81*2*(1+3**-8)+math.sqrt(514*.034))**3
ok("Z_0",Z0,1.0011); ok("Z_1/(z^2/p)^27",Z1/(z*z/P)**27,1); ok("Z_2/(z^2/p)^54",Z2/(z*z/P)**54,1); ok("Z_3/(z^2/p)^81",Z3/(z*z/P)**81,1)
print("--- (1974)-(1977), coupling 1.7")
u=.38158;w=.10218;j=.021;k=.0035;m=1/40; R=lambda n:r(n,1.7)
for n,c in ((1,u),(2,w),(3,j),(4,k)): ok("r_%d(1.7)"%n,R(n),c)
ok("ratio r_{n+1}/r_n n>=3",max(R(n+1)/R(n) for n in range(3,12)),.17+1e-12); ok("ratio r_{n+2}/r_n n>=3",max(R(n+2)/R(n) for n in range(3,12)),m)
ok("odd edge price",sum((n+1)*R(n)**2*((n+1)/2)**.5 for n in range(1,30,2)),147/500); ok("even edge price",sum((n+1)*R(n)**2*((n+1)/3)**.25 for n in range(2,30,2)),16/500)
g2=(Phi(3.4)/Phi(1.7)**2)**9*sum(r(n,3.4)**9 for n in range(40)); ok("int g^2",g2,112); ok("int g",sum(R(n)**9 for n in range(30)),1.001)
V=lambda l:1+4*u**l+9*w**l+16*j**l/(1-(5/4)**2*.17**l); L=lambda l:u**l+w**l+j**l/(1-.17**l); J=lambda l:j**l/(1-m**l); o=lambda l:u**l+J(l); e=lambda l:w**l+k**l/(1-m**l)
ok("V9",V(9),1.001);ok("V3V6",V(3)*V(6),1.27);ok("(1+L8)(1+3w)",(1+L(8))*(1+3*w),1.31);ok("(1+L7)(1+3w^2)",(1+L(7))*(1+3*w*w),1.04);ok("(1+L7)V1",(1+L(7))*V(1),5.1);ok("2u+2L8",2*u+2*L(8),.765)
d4=9*(1.31*u**4+5.1*J(4)); m4=9*(.765**2*u**4+5.1*1.001*J(4)); ok("joint norm 00",math.sqrt(1.001**2+2*m4+d4**2),1.14)
W0=18*(1.04*u**6+5.1*J(6))+6*1.27*o(3)**2+6*1.001*e(3); W1=1.001*(3*o(3)+18*o(5)); W2=1.001*(42*o(6)+9*o(3)*(2*u**3+4*j**3/(1-1.5*m**3)))
n0=1.14+W0+.352;n1=W1+.462;n2=W2+.318; ok("norm 00",n0,1.59);ok("norm 10",n1,.78);ok("norm 11",n2,.51);ok("Y_3 first bound",n0**3+2*n1**3+n2**3,5.2);ok("Y_2",1+u**3*.13,1.008);ok("Y_1",V(9)**3,1.008)
for a,b_ in ((112*.0011,.352),(112*.0019,.462),(112*.0009,.318)): ok("tail norm",math.sqrt(a),b_)
print("--- (1975),(1972)")
from refG_Tz_f import T
B=1.40747;h=1.09307
def cst(i,D,zc,Tz):
    a=(B**i-1)/(B**i+1);PP=(B**i+1)/(2*h**(2*i));dl=D*((1+a)/2)**3
    ok("  i=%d ((a^3+d)/(1+d))^(1/3)"%i,((a**3+dl)/(1+dl))**(1/3),zc)
    return a,PP,dl,1.008**i*PP**81*(1+dl)**27
a1,P1,dl1,C1=cst(1,.063,.26,1.012); ok("H_0 (first)",C1*T(.26),2.62); ok("H_0 (first, with 1.012)",C1*1.012,2.62)
a2,P2,dl2,C2=cst(2,.13,.415,1.188); ok("sum H_c^2 (with 1.188)",C2*1.188,110); ok("5.2^(1/27)",5.2**(1/27),1.063); ok("5.2^(2/27)",5.2**(2/27),1.13)
print("--- (1989)-(1991)")
a=1.001; ok("|mean six-cycle|",2*u*u+2*L(7),.30); ok("parallel lines product",u**3+4*(V(6)-1)*V(3),.13); ok("different squares product",(2*u)**2+4*L(7),.59)
sq=u**4*math.sqrt(9*1.31**2+72*.59**2)+9*5.1*J(4); ok("nine squares norm",sq,.136); ok("three triangles norm",u**3*math.sqrt(3*a*a+6*.13**2),.100)
Rn=.136+W0+.352; m6=18*(.30**2*u**6+5.1*a*J(6))+6*(.13**2*u**6+1.27*a*(o(3)**2-u**6))+6*a*a*e(3); Ms=m4+m6+112*u**8
Pn=.100+a*(3*J(3)+18*o(5))+.462; U=W2+.318
ok("Y_3",a**3+3*a*Ms+3*Rn*Ms+Rn**3+2*Pn**3+U**3,2.9)
ok("2.9^(1/27)",2.9**(1/27),1.04023); ok("2.9^(2/27)",2.9**(2/27),1.0821); ok("(1+D1)^2",1.04023**2,1.0821)
a1,P1,dl1,C1=cst(1,.04023,.234,None); a2,P2,dl2,C2=cst(2,.0821,.388,None)
e1=.188*(.234/.415)**6; e2=.188*(.388/.415)**6
ok("H_0",C1*(1+e1),2.31); ok("C_1",C1,2.28,'>'); ok("C_1 alpha_11",C1*(a1+dl1)/(1+dl1),.40,'>'); ok("E U_1^2",C2*(1+e2),71.7)
ok("restricted norm",math.sqrt(71.7-2.28**2-81*.4**2),7.32); ok("half sum",(math.sqrt(71.7)+math.sqrt(71.7-2.28**2-81*.4**2))/2,7.9)
al1=(a1+dl1)/(1+dl1); al2=(a1*a1+dl1)/(1+dl1); ok("alpha_1",al1,.176); ok("alpha_2",al2,.037)
t=.21; zz=.234; g=(6/zz+75*zz)/81; Hp=C1*(t*t*(1+e1)+2*t*(.176+e1*g)+(1+2*.037+78*.176**2)/81+e1*(g*g+1/81))/(4*t); ok("H_dp",Hp,.45); ok("(7/6)^2 z/.415",(7/6)**2*zz/.415,1)
print("--- (1983)")
u=.2064;w=.02881;j=.00304
E2=9*(27*w**6+81*w**8)+3.2610e-8; ok("||K_E||",math.sqrt(2.62*E2),.00069)
print("--- (1985)-(1988)")
r1=r(1,b); lo=(2*r1-2*sum(r(n,b)**8 for n in range(1,20)))/(1+sum(r(n,b)**9 for n in range(1,20))); hi=2*r1+2*sum(r(n,b)**8 for n in range(1,20))
ok("mu chi_p upper",hi,.413); ok("mu chi_p lower",lo,.4127,'>'); s8=sum(r(n,b)**8 for n in range(1,20)); s7=sum(r(n,b)**7 for n in range(1,20))
ok("mu chi_p^2",(1+3*r(2,b))*(1+s8),1.087); ok("mu chi_p chi_q",(2*r1)**2+4*s7,.171); ok("parallel lines",r1**3+4*sum((n+1)**2*r(n,b)**6 for n in range(1,20)),.0101)
dens=(Phi(2*b)/Phi(b)**2)**9*sum(r(n,2*b)**9 for n in range(30)); ok("||dmu/dA||^2",dens,4.5); hp=math.sqrt(4.5*4.07e-6); ok("high part",hp,.0043)
S=math.sqrt(u**8*(9*1.087**2+72*.171**2)); W=math.sqrt(u**6*(3*1.001**2+6*.0101**2))+18*u**5*1.001
ok("||K_o||",S+.0043,.0109); ok("||K_o 1||",math.sqrt(u**8*.413**2*(9*1.087+72*.171))+.0043,.0079); ok("||K_10||",W+.0043,.0265+1e-9); ok("||K||",math.sqrt(S*S+2*W*W)+.0043,.037)
mh=2/b*math.sqrt(4.5*3e-6); ok("marked high part",mh,.0087); ok("||V||",2/b*(u**3*1.001+2*u**4*1.087+10*u**5*1.001)+.0087,.048); ok("||V_o||",2/b*2*u**4*1.087+.0087,.019)
s_=.0079;g_=.0109;h1=.037;t_=3*g_*g_+h1**3
ok("nu chi_W^2",1.001+2*s_*math.sqrt(1.001)+t_*4,1.02)
sd=math.sqrt(1.087-.4127**2); ok("nu chi_p upper",.413+2*s_*sd+t_*(2+.413),.431); ok("nu chi_p lower",.4127-2*s_*sd-t_*(2+.413),.395,'>')
m4c=2+9*r(2,b)+5*r(4,b)+16*s8; ok("nu chi_p^2",1.087+2*s_*math.sqrt(m4c-1)+t_*4,1.125)
ok("coplanar shift",2*s_*2*math.sqrt(1.087)+t_*(4+1.087),.036); ok("parallel squares, other plane",.413**2+g_*(2*math.sqrt(1.087)*.413+1.087)+4*t_,.207)
ok("perpendicular squares",math.sqrt(1.087)*.019+4*.019*g_+2*.048*h1**2+2*u*.431,.207); ok("windings on different planes",.0265*1.001+4*(3*h1**2+h1**3),.044)
C=1.40747;Jp=(C+1)/(2*h*h);M=C/(2*h*h);Lp=(C-1)/(C+1);O=.103*C/(1.40746-1);T9=.382**9/(1-(b/3)**9)
for a_,c in ((1,.43),(2,.18)): ok("pentagon pair, area %d"%a_,math.sqrt(Jp**9*(Lp**a_+Lp**(9-a_))*(1+O**9/(1-(b*b/20)**9))+2*M**9*T9),c)
ok("O check r2(2b)Phi(2b)/(Phi(2b)-1)",r(2,1.7)*Phi(1.7)/(Phi(1.7)-1),O)
for a_,c in ((1,.207),(2,.044),(4,.044)): ok("pentagon-triangle area %d"%a_,r1**a_+4*sum((n+1)**2*r(n,b)**(9-a_) for n in range(1,20)),c)
print("--- (1982)")
l=81*.20637**4*.395**2; ok("mean K_L",l,.0228,'>')
t1=27*u**6*(1.02**2+8*.044**2); t2=81*u**8*(1.125**2+80*.207**2)-l*l; t3=648*u**8*(.243**2+2*.08**2+6*.044**2); t4=648*u**10*(1.02**2+2*.47**2+15*.22**2+36*.044**2)
print("   four parts:",t1,t2,t3,t4); ok("Var K_L",t1+t2+t3+t4,.003317)
print("--- (1993)-(1997)")
C6=(10+15*Phi(1.7)+6*Phi(3.4)+Phi(5.1))/32/Phi(b)**6; ok("cosh^6 norm",C6,1.13); ok("cosh(b)/Phi",math.cosh(b)/Phi(b),1.27); ok("sinh L2^2",(Phi(1.7)-1)/(2*Phi(b)**2),.171)
for i,l_,c in ((3,0,41),(4,0,78),(5,1,195),(7,4,1600)): ok("L*_%d"%i,1.13**((81-i)/6)*1.27**l_*.171**(i/2)/u**i,c)
lam={3:.000024,4:.000831,5:.02881,7:.02881}; Ls={3:41,4:78,5:195,7:1600}; L0={3:4,4:4,5:4,7:16}
ok("w^3",w**3,lam[3]); ok("w^2",w*w,lam[4]); ok("j/u",j/u,w)
br=lambda i,h_:L0[i]*lam[h_]+L0[h_]*lam[i]+min(lam[i]*Ls[h_],lam[h_]*Ls[i])
ok("(1995)",2.31*(.000082+8*(27*u**6*lam[3]+81*u**8*lam[4]+324*u**10*lam[5])),.000219)
A1=(.431+3*.29**3*1.061)**2; A2=(.431+12*.29**3)**2; tot=81*.45*8*u**8*br(3,5)+81*2*u**10*(.45*23*br(3,7)+19*A1+4*A2); ok("(1997)",tot,.000312)
ok("sqrt(nu chi_p^2)",math.sqrt(1.125),1.061); ok("bracket 3,3",br(3,3),.0012); ok("bracket 3,5",br(3,5),.121); ok("bracket 4,4",br(4,4),.121)
print("--- (2002)-(2005)")
q=.04261; rr=lambda n:r(n,b)
def pI(I,Jj,N=24):
    best=0
    for k_ in range(0,N):
        s=sum((i+1)*(jj+1)/(k_+1)*rr(i)*rr(jj) for i in I for jj in Jj if abs(i-jj)<=k_<=i+jj and (i+jj-k_)%2==0); best=max(best,s)
    return best
odd=range(1,16,2);ev=range(2,16,2)
ok("p_oo/u^2",pI(odd,odd)/u**2,4.01);ok("p_oe/u",pI(odd,ev)/u,.09);ok("p_ee",pI(ev,ev),.0076); ok("w/z",w/.09,1/3); ok("w^2/t",w*w/.0076,1/3)
T_=lambda s:(1.09)**s*(1.0076)**(6-s); f=lambda s:math.sqrt(1+.49**2*(T_(s)-1-s*.09-(6-s)*.0076)); dd=lambda s:math.sqrt(T_(s))/f(s)
print("   f_s",[f(s) for s in (0,2,4,6)]," d_s",[dd(s) for s in (0,2,4,6)])
ok("f_0",f(0),1.00011);ok("f_2",f(2),1.00171);ok("f_4/f_2",f(4)/f(2),1.008);ok("f_6/f_2",f(6)/f(2),1.008**2)
for s,A,Jm in ((2,1.217,1.106),(4,1.263,1.190),(6,1.307,1.275)): ok("d_%d"%s,dd(s),Jm); ok("1.34 d_%d / A^2"%s,1.34*dd(s)/A**2,1); ok("R^2/15 d/A^3",4.01**2/15*dd(s)/A**3,1)
ok("3^(-2/3)",3**(-2/3),.49)
