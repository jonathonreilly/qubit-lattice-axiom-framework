# monotonicity claims of CCXCVI on a grid of couplings, direct evaluation
from math import factorial as f, sqrt, cosh, sinh, tanh
def I(n,x): return sum((x/2)**(2*k+n)/(f(k)*f(k+n)) for k in range(40))
def r(n,x): return I(n+1,x)/I(1,x)
def Phi(x): return 2*I(1,x)/x if x>0 else 1.0
bs=[0.01+0.84*i/200 for i in range(201)]
def inc(name,g):
    v=[g(b) for b in bs]; ok=all(y>=x-1e-15 for x,y in zip(v,v[1:])); print(name,"increasing",ok,"end",v[-1])
for n in (1,2,3,4): inc("r_%d(b)"%n,lambda b:r(n,b)); 
for n in (2,3,4): inc("r_%d/r_1"%n,lambda b:r(n,b)/r(1,b))
inc("Phi(2b)/Phi(b)^2",lambda b:Phi(2*b)/Phi(b)**2)
P1=lambda b:(Phi(2*b)+1)/(2*Phi(b)**2); a=lambda i,b:(Phi(2*b)**i-1)/(Phi(2*b)**i+1); P2=lambda b:(Phi(2*b)**2+1)/(2*Phi(b)**4)
inc("P1",P1); inc("P2",P2); inc("a1",lambda b:a(1,b)); inc("a2",lambda b:a(2,b))
inc("M",lambda b:Phi(2*b)/(2*Phi(b)**2)); inc("O ratio",lambda b:r(2,2*b)*Phi(2*b)/(Phi(2*b)-1))
inc("r_1^3/b",lambda b:r(1,b)**3/b); inc("2r_1'/b-type: r1(4b) r2(4b)",lambda b:r(2,4*b))
print("b/6<r_1:",all(b/6<r(1,b) for b in bs)," r_{n+1}/r_n<=b/6 for n=1..4:",all(r(n+1,b)/r(n,b)<=b/6+1e-15 for b in bs for n in range(1,5)))
bst=.85; A=0.20637; u=0.2064
d=lambda i:u**i/(1-(bst/6)**i)
l=81*A**4*0.395**2; B=(3317+219+312+892+3629)/1e6
mn=1e9; vals=[]
for i in range(1,1001):
    th=i/1000
    if th>=.8:
        low=(2*A*th-2*d(8))/(1+d(9))-0.0176; mn=min(mn,low-0.395*th**1.5)
        Y=th**6*(B+l*l)-l*l*th**14; S=((sqrt(Y)+0.00069*th**3)/(1+0.0228*th**7))**2
    else: S=(th**3*(sqrt(B+l*l)+0.00069))**2
    vals.append(S)
print("min slack of (2015) on [4/5,1]:",mn," l=",l," max of S-bound over theta:",max(vals),"at theta",(vals.index(max(vals))+1)/1000)
print("upper mean bound at any smaller b:",2*u+2*d(8)+0.0176,"<=0.431")
