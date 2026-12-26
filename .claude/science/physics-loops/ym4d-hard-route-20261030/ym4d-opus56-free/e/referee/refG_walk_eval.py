from fractions import Fraction as F
import math
T={}
for line in open('refG_walk.out'):
    h,t=line.split(':'); d=int(h.split('d=')[1][0]); s=int(h.split('sigma=')[1])
    T[(d,s)]=[0]+[int(x) for x in t.split()]
def series(tr,n):  # coefficients of exp(2 sum tr_j x^j/j)
    c=[F(1)]
    for m in range(1,n+1):
        c.append(F(2,m)*sum(tr[i]*c[m-i] for i in range(1,m+1)))
    return c
for d in (2,3):
    tr=T[(d,0)]; print("d",d,"Tr N^j/(2j):",[float(F(tr[j],2*j)) for j in range(3,10)])
# det via (1984), and tails
def det(x,d,sig=0):
    V=3**d; q=2*d-1
    from itertools import product
    val=(1-x*x)**((d-1)*V)
    for ev in product((2,-1,-1),repeat=d):
        l=sum((-e if (sig>>i&1) else e) for i,e in enumerate(ev))
        val*= (1-l*x+q*x*x)
    return val
for d,nm in ((2,14),(3,20)):
    c=series(T[(d,0)],nm)
    # check (1984) by comparing the series at a small x
    x=F(1,1000); s=sum(c[k]*x**k for k in range(nm+1)); print("d",d,"(1984) check:", float(s*det(x,d)**2-1))
    for y,name in ((0.04261,'y'),(0.0354,'z')):
        full=1/det(y,d)**2; low=sum(float(c[k])*y**k for k in range(6)); low10=sum(float(c[k])*y**k for k in range(10))
        print("  d=%d %s: sum_{l>=6}=%.4e   sum_{l>=10}=%.4e"%(d,name,full-low,full-low10))
    print("  c:", [int(v) for v in c[:13]])
# signed
c0=series(T[(3,0)],20); dk=[]
cs=[series(T[(3,s)],20) for s in range(8)]
d_=[sum(cs[s][k] for s in range(8))/8 for k in range(21)]
print("d_k:",[(k,str(d_[k])) for k in range(0,21)])
