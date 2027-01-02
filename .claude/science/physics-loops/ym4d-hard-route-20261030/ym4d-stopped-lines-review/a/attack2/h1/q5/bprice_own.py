# Price P of result B from my own walk counts only: ordinary returns (bord.out, 16381 cells), zero-residue returns (bres12.out, 12 label bits),
# exact short counts (bwalk.out). Zero physical mark is replaced by zero residue (a larger set). argv[1]=q5 folder, argv[2]=record folder (only for the tiny wrapped returns W_j and for comparison).
import re,ast,sys
from math import sqrt,ceil
q5,rec=sys.argv[1:3]
rd=lambda f:{int(l.split()[0]):float(l.split()[1]) for l in open(q5+"/"+f) if len(l.split())==2 and l.split()[0].isdigit()}
O=rd("bord.out");R=rd("bres12.out");O[0]=R[0]=1.0
src=open(rec+"/ym4d-method-transfer-astra63/PivotLookup.lean").read()
W=[10*w for w in ast.literal_eval(re.search(r"def wrap [^\n]*:= #(\[.*?\])\n",src,re.S).group(1))]   # ten times their value
T=ast.literal_eval(re.search(r"def folded [^\n]*:= #(\[.*?\])\n",src,re.S).group(1))
print("own ordinary/theirs at j=24,30,38:",[round(O[j]/T[j],5) for j in (24,30,38)])
pad=1+1e-9; O={j:v*pad for j,v in O.items()}; R={j:v*pad for j,v in R.items()}
X=.2033;S=.74;rho=.687
cyc_all={2:4,3:168,4:1428,5:29440,6:536620,7:10214792}; cyc_res={2:4,3:24,4:228,5:2000,6:24268,7:287784}; cyc_zero={2:0,3:24,4:4,5:360,6:2808,7:22008}; peak={4:16,5:116,6:988}   # bwalk.out
low=lambda k,j:(4 if j%(4 if k==1 else 2)==0 else 0)+((168 if (k==0 or j%6==0) else 24) if j%3==0 else 0)
disc=lambda k,j:4*sum(5**(j-i-1)*low(k,i) for i in range(2,j))
def v(k,j):
    a=O[j]-disc(0,j)
    if j in cyc_all: a=min(a,cyc_all[j])
    if k==0: return a
    b=min(a,R[j]-disc(2,j))
    if j in cyc_res: b=min(b,cyc_res[j] if k==2 else cyc_zero[j])
    return b
def Dk(k,r):
    n=r-1
    return 6*5.0**r+16*sum((r-j)*5.0**(r-j-1)*v(k,j) for j in range(2,r))+30*(W[n]+4*sum(5.0**(i-1)*W[n-i] for i in range(1,n)))
dpi=lambda j:Dk(2,min(j,24))*25.0**max(0,j-24)
Op={j:min(v(0,j)+6*W[j],Dk(0,j)) for j in range(2,39)};Jp={j:min(Op[j],dpi(j)) for j in Op};Cp={j:(min(Jp[j],v(2,j)+6*W[j]) if j<24 else Jp[j]) for j in Op}
Zp={j:min(Cp[j],Dk(1,j),v(1,j)+6*W[j]) for j in range(2,24)};Fp={j:min(dpi(j),peak.get(j,Dk(1,j))) for j in range(4,24)}
def middle(t,x):
    g=12/13;q=(x**2+x**4)/((1+x**2)*(1+x**4));d=max(rho,t**(g/2));H=d*d;A=max(H,sqrt(H*rho),rho**1.5);B=1-q*(1+d-2*H)
    def F(w):p,i,j,k,l,m=w;return [p+4*i,2*B*(p+i)+j,2*A*(p+i)+k,2*B*(p+i)+l,2*p+3*i,2*(p+i)+m]
    w=[1.0]*6
    for n in range(100000):
        u=F(F(w));nw=[1+x*x*c for c in u]
        if max(abs(a-b) for a,b in zip(w,nw))<1e-13*max(nw):break
        w=nw
    return max(w[0],w[5])
T1,T2,T3=[middle(t,X) for t in (S,.5,1/(2*S))]
f=lambda t,lo,hi:sum(t[j]*X**(2*j) for j in range(lo,hi))
def price(Op,Jp,Cp,Zp,Fp):
    Us=2*f(Op,2,39)-48*X**6;Cs=2*f(Cp,2,39)-48*X**6;Js=2*(f(Jp,2,39)-Jp[3]*X**6);Ul=2*Dk(0,39)*X**78*T1;Cl=2*dpi(39)*X**78*T1;Q=2*Dk(2,24)*X**48;Z=2*f(Zp,2,24)+Q*T2
    def V(d,i):return ((4*min(d+1,4)*X**4 if i else 32*min(2**d,2)*X**6)+4*sum(min(2**d*Fp[j],Jp[j])*X**(2*j) for j in range(4,24)))/(2*S)**d
    D_=V(0,0)+2*Q*T2;M_=V(0,1)+2*Q*T2;D=max(V(d,0) for d in range(40))+2*Q*T3;M=max(V(d,1) for d in range(40))+2*Q*T3
    lam=2*S-1;U=Us+Ul;Jt=Js+Cl;b=(M-D)/lam;B=(D+2*Jt*b)/(lam-2*U);bp=M_-D_;Bp=(D_+2*Js*bp+2*Ul*B+2*Cl*b)/(1-2*Us);P=Z+Us*Bp+Cs*bp+Ul*B+Cl*b
    print("Us %.5f Cs %.5f Js %.5f Ul %.5f Cl %.6f Z %.5f D' %.5f M' %.5f D %.5f M %.5f"%(Us,Cs,Js,Ul,Cl,Z,D_,M_,D,M));return P
P=price(Op,Jp,Cp,Zp,Fp);print("P from own counts only = %.7f ; needed < 0.00564 (printed 0.0056019)"%P)
