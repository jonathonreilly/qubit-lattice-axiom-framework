# Own recomputation of the scalars in CCXC.2 to CCXC.4 of MT, following my own hand derivation of (1985)-(1988), (1982).
from math import sqrt,comb
def I(n,x):
    t=1.0
    for k in range(1,n+1): t*=x/2/k
    s=t
    for k in range(1,60): t*=(x/2)**2/(k*(k+n)); s+=t
    return s
r=lambda n,b=.85: I(n+1,b)/I(1,b)
Phi=lambda b: 2*I(1,b)/b
b=.85; u,w=r(1),r(2); C,h=Phi(2*b),Phi(b)
def chk(name,val,bound,op="<"):
    ok=val<bound if op=="<" else val>bound
    print("%-34s %.6g %s %.6g  %s"%(name,val,op,bound,"ok" if ok else "VIOLATED")); assert ok
# walk series in two dimensions
N=40
def pol(a,b_): 
    c=[0.0]*(N+1)
    for i,x in enumerate(a):
        for j,y in enumerate(b_):
            if i+j<=N: c[i+j]+=x*y
    return c
def det(d):
    a=[1.0]+[0.0]*N; q=2*d-1
    for _ in range((d-1)*3**d): a=pol(a,[1,0,-1])
    for j in range(d+1):
        for _ in range(comb(d,j)*2**j): a=pol(a,[1,-(2*d-3*j),q])
    return a
D=det(2); inv=[1.0]+[0.0]*N
for n in range(1,N+1): inv[n]=-sum(D[k]*inv[n-k] for k in range(1,n+1))
G=pol(inv,inv); y=.04261
hi=sum(G[l]*y**l for l in range(6,N+1)); hiE=sum(G[l]*y**l*l*l/54 for l in range(6,N+1))
chk("2d walk sum l>=6",hi,4.07e-6); chk("same with n_e^2",hiE,3e-6)
dens=(C/h**2)**9*(1+2*r(1,1.7)**9); chk("int mu-density^2",dens,4.5); H=sqrt(4.5*hi); chk("high part, HS",H,.0043)
mu1=2*u; mu2=1+3*w; mupq=(2*u)**2+4*4*u**7*1.01; W2=1+4*u**9*1.01; WW=u**3+4*u**6*1.05
chk("mu chi_p",mu1+1e-5,.413); chk("mu chi_p^2",mu2+1e-5,1.087); chk("mu chi_p chi_q",mupq,.171); chk("mu WW'",WW,.0101)
sq=u**4*sqrt(9*1.087**2+72*.171**2); chk("K0",sq+H,.0109)
chk("K0 1",u**4*.413*sqrt(9*1.087+72*.171)+H,.0079)
win=u**3*sqrt(3*1.001**2+6*.0101**2)+18*u**5*1.001; chk("K10",win+H,.0265); chk("K",sqrt(sq**2+2*win**2)+H,.037)
Hm=sqrt(4.5*hiE)*2/b; chk("marked high part",Hm,.0087)
chk("V",(u**3*1.001+2*u**4*1.087+10*u**5*1.001)*2/b+.0087,.048); chk("V0",2*u**4*1.087*2/b+.0087,.019)
s,g,h1=.0079,.0109,.037; t=3*g*g+h1**3
chk("nu W^2",1.001+2*s*sqrt(1.001)+4*t,1.02)
sd=sqrt(1.087-.4127**2); chk("nu chi_p upper",.413+2*s*sd+2.42*t,.431); chk("nu chi_p lower",.4127-2*s*sd-2.42*t,.395,">")
chk("nu chi_p^2",1.087+2*s*sqrt(1.09)+4*t,1.125)
chk("coplanar squares",.171+2*s*2*sqrt(1.087)+5.087*t,.207)
chk("parallel planes",.413**2+g*(2*sqrt(1.087)*.413+1.087)+4*t,.207)
chk("perpendicular squares",sqrt(1.087)*.019+4*.019*g+2*.048*h1**2+2*u*.431,.207)
chk("windings, different layers",.0265*1.001+4*(3*h1**2+h1**3),.044)
J=(C+1)/(2*h*h); L=(C-1)/(C+1); M=C/(2*h*h); O=r(2,1.7)*C/(C-1); T9=r(1,1.7)**9*1.001
P=lambda a: sqrt(J**9*(L**a+L**(9-a))*(1+O**9*1.001)+2*M**9*T9)
chk("pentagons a=1",P(1),.43); chk("pentagons a=2",P(2),.18); chk("+0.036",.43+.036,.47); chk("+0.036",.18+.036,.22)
chk("pentagon/line a=1",u+4*4*u**8*1.05+.036,.243); chk("pentagon/line a=2",u**2+4*4*u**7*1.05+.036,.08)
mean=81*u**4*.395**2; chk("E K_L",mean,.0228,">")
v=27*u**6*(1.02**2+8*.044**2)+81*u**8*(1.125**2+80*.207**2)-mean**2+648*u**8*(.243**2+2*.08**2+6*.044**2)+648*u**10*(1.02**2+2*.47**2+15*.22**2+36*.044**2)
chk("Var K_L",v,.003317)
