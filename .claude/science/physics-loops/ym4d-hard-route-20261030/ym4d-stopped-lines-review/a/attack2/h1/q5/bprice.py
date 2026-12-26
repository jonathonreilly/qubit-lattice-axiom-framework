# Own recomputation of the price P of result B from its return tables (MT (1393),(1397),(1399)-(1402),(1386),(1387)).
# Inputs: O_j, W_j (folded ordinary returns, wrapped returns), M_j, N_j (marked/residue returns), short cyclic tables. argv[1] = record folder.
import re,ast,sys
from fractions import Fraction as Fr
from math import sqrt,log2
R=sys.argv[1]
src=open(R+"/ym4d-method-transfer-astra63/PivotLookup.lean").read()
def arr(name):
    m=re.search(r"def "+name+r" [^\n]*:= #(\[.*?\])\n",src,re.S); return ast.literal_eval(m.group(1))
c0,c1,c2,c3=[arr("counts%d"%i) for i in range(4)]; O=arr("folded");W=arr("wrap");Mk=arr("marked");N=arr("residue")
print("table lengths",len(O),len(W),len(Mk),len(N))
x=Fr(2033,10000); s=Fr(74,100); rho=Fr(687,1000); X=float(x)
def low(k,j): return (4 if j%(4 if k==1 else 2)==0 else 0)+((168 if (k==0 or j%6==0) else 24) if j%3==0 else 0)
def disc(k,j): return 4*sum(5**(j-i-1)*low(k,i) for i in range(2,j))
cyc=lambda a,b,j,p: 4*a[j-1][p]+2*b[j-1][p]
def v(k,j):
    a=O[j]-disc(0,j)
    if j<=11: a=min(a,cyc(c0,c1,j,0))
    if k==0: return a
    if k==1:
        u=min(a,Mk[j]-disc(1,j))
        return min(u,cyc(c2,c3,j,0)) if j<=10 else u
    return min(a,N[j]-disc(2,j))
def Dk(k,r):
    n=r-1
    return 6*5**r+16*sum((r-j)*5**(r-j-1)*v(k,j) for j in range(2,r))+30*(W[n]+4*sum(5**(i-1)*W[n-i] for i in range(1,n)))
dpi=lambda j: Dk(2,min(j,24))*25**max(0,j-24)
Op={j:min(v(0,j)+6*W[j],Dk(0,j)) for j in range(2,39)}
Jp={j:min(Op[j],dpi(j)) for j in Op}
Cp={j:(min(Jp[j],v(2,j)+6*W[j]) if j<24 else Jp[j]) for j in Op}
Zp={j:min(Cp[j],Dk(1,j),v(1,j)+6*W[j]) for j in range(2,24)}
Fp={j:min(dpi(j),cyc(c2,c3,j,1) if j<=10 else Dk(1,j)) for j in range(4,24)}
print("O' ",[Op[j] for j in range(2,8)]);print("C' ",[Cp[j] for j in range(2,8)]);print("Z' ",[Zp[j] for j in range(2,8)]);print("J' ",[Jp[j] for j in range(2,8)]);print("F' ",[Fp[j] for j in range(4,8)])
# discounted middle, solved exactly by linear algebra in floats
def middle(t,x):
    g=12/13; best=None
    q=(x**2+x**4)/((1+x**2)*(1+x**4)); r=float(rho)
    d=max(r,t**(g/2)); H=d*d; A=max(H,sqrt(H*r),r**1.5); B=1-q*(1+d-2*H)
    def T(w): p,i,j,k,l,m=w; return [p+4*i,2*B*(p+i)+j,2*A*(p+i)+k,2*B*(p+i)+l,2*p+3*i,2*(p+i)+m]
    w=[1.0]*6
    for n in range(200000):
        u=T(T(w)); nw=[1+x*x*c for c in u]
        if max(abs(a-b) for a,b in zip(w,nw))<1e-13*max(nw): break
        w=nw
        if max(w)>1e9: return float("inf"),A,B
    # rows 1 and 3 carry B on the exits to other squares and parallels, row 2 carries A
    return max(w[0],w[5]),A,B
S=float(s)
T1,T2,T3=[middle(t,X)[0] for t in (S,.5,1/(2*S))]
print("middle bounds %.3f %.3f %.3f (printed 45.064, 17.256, 28.405); with no discount A=B=1: 5x = %.4f"%(T1,T2,T3,5*X))
f=lambda t,lo,hi:sum(Fr(t[j])*x**(2*j) for j in range(lo,hi))
Us=float(2*f(Op,2,39)-48*x**6); Cs=float(2*f(Cp,2,39)-48*x**6); Js=float(2*(f(Jp,2,39)-Jp[3]*x**6))
Ul=2*Dk(0,39)*X**78*T1; Cl=2*dpi(39)*X**78*T1; Q=2*Dk(2,24)*X**48; Z=float(2*f(Zp,2,24))+Q*T2
def V(d,i):
    P=4*min(d+1,4)*x**4 if i else 32*min(2**d,2)*x**6
    return float((P+4*sum(min(2**d*Fp[j],Jp[j])*x**(2*j) for j in range(4,24)))/(2*s)**d)
D_=V(0,0)+2*Q*T2; M_=V(0,1)+2*Q*T2; D=max(V(d,0) for d in range(0,40))+2*Q*T3; M=max(V(d,1) for d in range(0,40))+2*Q*T3
print("Us %.5f Cs %.5f Js %.5f Ul %.5f Cl %.6f Z %.5f D' %.5f M' %.5f D %.5f M %.5f"%(Us,Cs,Js,Ul,Cl,Z,D_,M_,D,M))
print("printed .09878 .01674 .03343 .03040 .000542 .00389 .00401 .00859 .00544 .01224")
lam=2*S-1;U=Us+Ul;J=Js+Cl;b=(M-D)/lam;Bb=(D+2*J*b)/(lam-2*U);bp=M_-D_;Bp=(D_+2*Js*bp+2*Ul*Bb+2*Cl*b)/(1-2*Us)
P=Z+Us*Bp+Cs*bp+Ul*Bb+Cl*b
print("P = %.7f ; needed: P + x^14 < c = 0.00564 ; exact cube part 48x^6 = %.6f"%(P,48*X**6))
