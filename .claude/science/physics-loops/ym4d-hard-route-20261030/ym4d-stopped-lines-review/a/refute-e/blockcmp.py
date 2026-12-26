"""Compare the exact block sums (blocks.cpp) with the price (1386)-(1387) restricted to the same short tables.
No hidden bits here, so U_l=J_l=C_l=0: this tests first/intermediate/last conventions (factors 2, half incidences, 4 in last prices)."""
import re
def read(fn):
    R={};cur=None
    for l in open(fn):
        m=re.match(r'root (\w+) type (\d+)',l)
        if m: cur=(m[1],int(m[2]));R[cur]={}
        m=re.match(r' total +(\d+) blocks (\d+)  sum\(g=1\) ([\d.]+)  sum\(g\) ([\d.]+)',l)
        if m: R[cur][int(m[1])]=(float(m[3]),float(m[4]))
    return R
O={2:4,3:168,4:1428};Zt={2:0,3:24,4:4};Ct={2:4,3:24,4:228};F4=62
def price(x,LW):
    J=[j for j in (2,3,4) if 2*j<=LW]
    U=2*sum(O[j]*x**(2*j) for j in J)-48*x**6
    C=2*sum(Ct[j]*x**(2*j) for j in J)-48*x**6
    Jj=2*sum(O[j]*x**(2*j) for j in J if j!=3)
    Z=2*sum(Zt[j]*x**(2*j) for j in J)
    f=4*F4*x**8 if LW>=8 else 0
    D=32*x**6+f; M=max(4*x**4+f,D)
    if 2*U>=1: return None,U
    b=M-D; B=(D+2*Jj*b)/(1-2*U)
    return Z+U*B+C*b,U
bad=0
for fn,LW in (('blocks_6_24.out',6),('blocks_8_20.out',8)):
    R=read(fn)
    for root,cf in R.items():
        print(fn,root)
        for x in (.05,.1,.15,.2033,.23,.25,.27,.29,.30):
            P,U=price(x,LW)
            if P is None: continue
            t1=sum(a*x**t for t,(a,b) in cf.items()); tg=sum(b*x**t for t,(a,b) in cf.items())
            bad+= t1>P
            print('  x=%.4f 2U=%.4f  exact partial sum g=1: %.8f  with g: %.8f   price %.8f  ratio(g=1) %.4f'%(x,2*U,t1,tg,P,t1/P))
print('violations',bad)
