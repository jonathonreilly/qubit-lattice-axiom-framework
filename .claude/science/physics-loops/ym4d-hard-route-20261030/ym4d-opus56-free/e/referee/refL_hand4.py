# Referee L: every scalar estimate in the hand proof of run 2456 behind section 4.5 (CCLXXXVII-CCXCVI), recomputed from my own derivation.
# Upper caps of the record are used as inputs only where they are themselves checked in refL_hand1/2/3.
from math import *
ok=[]
def T(name,val,bound,up=True):
    good = val<=bound if up else val>=bound
    ok.append(good); print('%-62s %.6g %s %.6g  %s'%(name,val,'<=' if up else '>=',bound,'ok' if good else 'FAILS'))
b=.85; v=b*b/4; u=.2064; w=.02881; j=.00304; a_=.20637; h=1.09307; B=1.40747
print('--- (1967)-(1971), coupling .85')
d=17/4000; eta=.95*v/(d+.95*v); T('(d+.95v)/Phi(b) < p',(d+.95*v)/1.09307,.161)
T('int f_H, C',1+(v/6)**9*1.01,1+1e-10); T('int f_H^2, C',((1+B)/(2*h*h))**9*(1+.10218**9*1.1),1.08)
T('int f_H, D',1+(eta/3)**9,1.0001); T('int f_H^2, D',2**9*(1+2.**-9+10.**-9),514)
eC=3*(v/6)**2/(1-(5*v/60)**2); T('edge price for C',eC,.003); rc=.141*(3*.003)**3
z=.415; g=z*z/.161
T('Z_0',(1+1e-10+sqrt(1.08*rc))**3,1.0011); T('Z_1^(1/3)',1.0001+sqrt(514*rc),g**9); T('Z_2^(1/3)',1+1e-10+sqrt(1.08*.141),g**18)
T('Z_3^(1/3)',1.0001+(6/27+36/243)*(1+3/3**9)+9/81*2*(1+3.**-8)+sqrt(514*.034),g**27)
print('--- (1974)-(1978), coupling 1.7')
U,W,J,Kk=.38158,.10218,.021,.0035; m=1/40
Jl=lambda l:J**l/(1-m**l); Ll=lambda l:U**l+W**l+J**l/(1-.17**l); Vl=lambda l:1+4*U**l+9*W**l+16*J**l/(1-(5/4)**2*.17**l); ol=lambda l:U**l+Jl(l); el=lambda l:W**l+Kk**l/(1-m**l)
T('V_9',Vl(9),1.001); T('odd edge price',2*U*U+4*J*J*sqrt(2)*1.01,.294); T('even edge price',3*W*W+5*Kk**2*(5/3)**.25*1.01,.032)
Y1=(1+Ll(9))**3; T('Y_1',Y1,1.008); T('Y_2',1+U**3*.130,1.008)
t00,t10,t11=sqrt(112*.0011),sqrt(112*.0019),sqrt(112*.0009)
T('second moment square, area 1',(1+Ll(8))*(1+3*W),1.31); T('area 2',(1+Ll(7))*(1+3*W*W),1.04); T('V_1',Vl(1),5.1); T('mean on a square',2*U+2*Ll(8),.765); T('V_3 V_6',Vl(3)*Vl(6),1.27)
m4=9*(.765**2*U**4+5.1*1.001*Jl(4)); d4=9*(1.31*U**4+5.1*Jl(4)); n0=sqrt(1.001**2+2*m4+d4**2); T('joint norm on 00',n0,1.14)
W0=18*(1.04*U**6+5.1*Jl(6))+6*1.27*ol(3)**2+6*1.001*el(3); W1=1.001*(3*ol(3)+18*ol(5)); W2=1.001*(42*ol(6)+9*ol(3)*(2*U**3+4*J**3/(1-1.5*m**3)))
T('norm 00',n0+W0+t00,1.59); T('norm 10',W1+t10,.78); T('norm 11',W2+t11,.51); T('Y_3',(n0+W0+t00)**3+2*(W1+t10)**3+(W2+t11)**3,5.2)
def comp(i,D,zz,Y3):
    A=(B**i-1)/(B**i+1); P=(B**i+1)/(2*h**(2*i)); de=D*((1+A)/2)**3
    T('  Y_3^(i/27), i=%d'%i,(Y3/1.008)**(i/27),1+D); T('  z_%d'%i,((A**3+de)/(1+de))**(1/3),zz)
    return 1.008**i*P**81*(1+de)**27,A,de
C1,A1,de1=comp(1,.063,.26,5.2); C2,A2,de2=comp(2,.13,.415,5.2); T('max H_c',C1*1.012,2.62); T('sum H_c^2',C2*1.188,110)
print('--- (1983)-(1988)')
r8=a_; s=.0079; gg=.0109; h1=.037; t=3*gg**2+h1**3
dens=(B/(h*h))**9*(1+U**9*1.01); T('int mu^2',dens,4.5); hi=sqrt(4.5*.00000407); T('high part',hi,.0043)
sq=u**4*sqrt(9*1.087**2+72*.171**2); T('|K_o|',sq+.0043,gg); T('|K_o 1|',u**4*.413*sqrt(9*1.087+72*.171)+.0043,s)
wi=u**3*sqrt(3*1.001**2+6*.0101**2)+18*u**5*1.001; T('|K_10|',wi+.0043,.0265); T('|K|',sqrt(sq**2+2*wi**2)+.0043,h1)
T('marked high part',2/b*sqrt(4.5*3e-6),.0087); T('|V|',2/b*(u**3*1.001+2*u**4*1.087+10*u**5*1.001)+.0087,.048); T('|V_o|',2/b*2*u**4*1.087+.0087,.019)
T('mu chi_p^2',1+3*w+1e-5,1.087); T('mu chi_p chi_q',(2*u)**2+4*u**7*1.05,.171)
var=sqrt(1.087-.4127**2)
T('nu chi_W^2',1.001+2*s*sqrt(1.001)+t*3.001,1.02); T('nu chi_p lower',.4127-2*s*var-t*2.413,.395,False); T('nu chi_p upper',.413+2*s*var+t*2.413,.431)
T('nu chi_p^2',1.087+2*s*2*sqrt(1.087)+t*4,1.125); T('nu chi_p chi_q, one plane',.171+2*s*2*sqrt(1.087)+t*5.087,.207)
T('parallel planes',.413**2+gg*(2*sqrt(1.087)*.413+1.087)+4*t,.207); T('perpendicular',sqrt(1.087)*.019+4*.019*gg+2*.048*h1**2+2*u*.431,.207)
T('windings, different layers',.0265*1.001+4*(3*h1**2+h1**3),.044)
add=2*s*2*1.0005+t*(4+.21); T('pentagon-triangle, area 1',.207+add,.243); T('area 2 and disjoint',.044+add,.08); T('mu: r_1^a + error, a=1',u+4*4*u**8*1.3,.207); T('mu: a=2',u*u+4*4*u**7*1.3,.044)
JJ=(B+1)/(2*h*h); LL=(B-1)/(B+1); MM=B/(2*h*h); OO=.103*B/(B-1.00001)
pp=lambda a:sqrt(JJ**9*(LL**a+LL**(9-a))*(1+OO**9/(1-(b*b/20)**9))+2*MM**9*.382**9/(1-(b/3)**9))
T('mu pentagons a=1',pp(1),.43); T('mu pentagons a>=2',max(pp(2),pp(3),pp(4)),.18); T('nu pentagons a=1',.43+add,.47); T('nu pentagons a>=2',.18+add,.22)
l=81*a_**4*.395**2; T('E K_L',l,.0228,False)
v1=27*u**6*(1.02**2+8*.044**2); v2=81*u**8*(1.125**2+80*.207**2)-l*l; v3=648*u**8*(.243**2+2*.08**2+6*.044**2); v4=648*u**10*(1.02**2+2*.47**2+15*.22**2+36*.044**2)
print('   four parts',v1,v2,v3,v4); T('(1982) Var K_L',v1+v2+v3+v4,.003317)
print('--- (1989)-(1991)')
a=1.001; T('six-cycle mean',2*U*U+2*Ll(7),.30); T('parallel windings',U**3+4*(Vl(6)-1)*Vl(3),.13); T('two squares',(2*U)**2+4*Ll(7),.59)
s9=U**4*sqrt(9*1.31**2+72*.59**2)+9*5.1*Jl(4); T('nine squares',s9,.136); T('three triangles',U**3*sqrt(3*a*a+6*.13**2),.100)
R=.136+W0+.352; m6=18*(.09*U**6+5.1*a*Jl(6))+6*(.0169*U**6+1.27*a*(ol(3)**2-U**6))+6*a*a*el(3); Ms=m4+m6+112*U**8; P=.100+a*(3*Jl(3)+18*ol(5))+.462; UU=W2+.318
T('Y_3 (sharper)',a**3+3*a*Ms+3*R*Ms+R**3+2*P**3+UU**3,2.9)
C1,A1,de1=comp(1,.04023,.234,2.9); C2,A2,de2=comp(2,.0821,.388,2.9); T('(1+D1)^2 <= 1+D2',1.04023**2,1.0821)
e1=.188*(.234/.415)**6; e2=.188*(.388/.415)**6; T('H_0',C1*(1+e1),2.31); T('E U_1^2',C2*(1+e2),71.7); al1=(A1+de1)/(1+de1); al2=(A1**2+de1)/(1+de1)
T('C_1',C1,2.28,False); T('C_1 alpha_1',C1*al1,.40,False); T('norm factor',(sqrt(71.7)+sqrt(71.7-2.28**2-81*.16))/2,7.9)
tt=.21; g6=(6/.234+75*.234)/81; T('alpha_1',al1,.176); T('alpha_2',al2,.037)
T('H_{dp}',C1*(tt*tt+2*tt*.176+(1+2*.037+78*.176**2)/81+e1*(tt*tt+2*tt*g6+g6**2+1/81))/(4*tt),.45)
print('--- (1993)-(1997)')
lam={3:.000024,4:.000831,5:.02881,7:.02881}; L={3:41,4:78,5:195,7:1600}; nn={3:0,4:0,5:1,7:4}; e_={3:3,4:2,5:1,7:1}; L0={3:4,4:4,5:4,7:16}
for i in (3,4,5,7): T('lambda_%d'%i,w**e_[i],lam[i]+1e-12); T('L*_%d'%i,1.13**((81-i)/6)*1.27**nn[i]*.171**(i/2)/u**i,L[i])
br=lambda i,k:L0[i]*lam[k]+L0[k]*lam[i]+min(lam[i]*L[k],lam[k]*L[i])
T('(1995)',2.31*(.000082+8*(27*u**6*lam[3]+81*u**8*lam[4]+324*u**10*lam[5])),.000219)
c0=(.431+3*.29**3*1.061)**2; c1=(.431+12*.29**3)**2
T('(1997) (basic part without the factor H)',81*2*u**10*(19*c0+4*c1)+81*.45*(2*23*u**10*br(3,7)+8*u**8*br(3,5)),.000312); T('bracket 3,3',br(3,3),.0012); T('bracket 3,5 / 4,4',max(br(3,5),br(4,4)),.121)
print('--- (2002)-(2004)')
O=4*.00304/(1-.015); E=5*.000257/(1-.015); T('p_oo',max(4*u*u+16*.00304**2/(1-(.015)**2),(2*u+O)**2/3),4.01*u*u); T('p_oe',max((2*u*3*w+O*(3*w+E))/2,(2*u+O)*(3*w+E)/4),.09*u); T('p_ee',max(9*w*w+25*.000257**2*1.01,(3*w+E)**2/3),.0076)
T('forest factor',(1/3)**(2/3),.49); T('w/z and w^2/t',max(w/.09,w*w/.0076),1/3)
def fd(s):
    TT=1.09**s*1.0076**(6-s); f=sqrt(1+.49**2*(TT-1-s*.09-(6-s)*.0076)); return f,sqrt(TT)/f
for s_,Js,A,k_ in ((0,1.106,1.217,None),(2,1.106,1.217,0),(4,1.190,1.263,1),(6,1.275,1.307,2)):
    f,dd=fd(s_); T('f_%d'%s_,f,1.00011 if s_==0 else 1.00171*1.008**k_); T('d_%d'%s_,dd,Js); T('1.34 d_%d'%s_,1.34*dd,A*A)
print('--- (2012)-(2015)')
Bs=.003317+.000219+.000312+.000892+7.9*sqrt(211e-9); T('Var K_prime',Bs,.0915**2); T('S(2;3^3)',((.0915+.00069)/1.0228)**2,.00813)
Bst=.003317+.000219+.000312+.000892+.003629
def S(th): return ((sqrt(th**6*(Bst+l*l)-l*l*th**14)+.00069*th**3)/(1+.0228*th**7))**2
grid=[.8+.2*i/2000 for i in range(2001)]; T('monotone in theta on [.8,1]: smallest increment',min(S(x+1e-4)-S(x) for x in grid[:-1]),0,False); T('S at theta=1',S(1),.00813); T('S for theta<=.8',(sqrt(.8**6*(Bst+l*l))+.00069*.8**3)**2,.00813)
T('(2015) at theta .8',(2*a_*.8-2*u**8*1.01)/(1+u**9*1.01)-.0176-.395*.8**1.5,0,False); T('(2015) at theta 1',(2*a_-2*u**8*1.01)/(1+u**9*1.01)-.0176-.395,0,False); T('shift in (1987)',2*s*var+t*2.413,.0176)
print('all %d checks ok: %s'%(len(ok),all(ok)))
