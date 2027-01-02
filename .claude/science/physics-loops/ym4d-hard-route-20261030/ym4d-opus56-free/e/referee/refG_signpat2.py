# maximise N6 - (cost) n3 over the sign patterns of (1973): are there patterns where even the majorant U_1 of (1991), built on the printed triples, fails?
import random, math, itertools
random.seed(11)
exec(open('refG_signpat.py').read().split("best=None")[0])
def score(A):
    N6,n3=stats(A); return .012281*N6-.03945*n3,N6,n3
top=[]
for run in range(60):
    A=set()
    for k in range(3): A^=line(k,random.choice(sites))
    s=score(A); T=.01; b=(s,set(A))
    for it in range(6000):
        T=.012*(1-it/6000)+1e-5; i,j=random.sample(range(3),2); B=A^loop(random.choice(sites),i,j); u=score(B)
        if u[0]>=s[0] or random.random()<math.exp((u[0]-s[0])/T): A,s=B,u
        if s[0]>b[0][0]: b=(s,set(A))
    top.append((b[0],len(b[1]),sorted(b[1])))
top.sort(key=lambda x:-x[0][0])
for t in top[:6]: print("score %.5f  N6=%d n3=%d active=%d"%(t[0][0],t[0][1],t[0][2],t[1]))
A=set(top[0][2]); assert isdual(A); print(sorted(A))
print("needed for a violation of R<=U_1 (printed triples): log Z(A) - .03945 n3 > log 1.008 + 2 log Z_* = %.5f (Z_* = 1.00669 +- .0019)"%(math.log(1.008)+2*math.log(1.00669)))
