import math
def psd(r,n):  # Toeplitz [r|i-j|], Levinson; r[0]=1
    e=1.0;a=[1.0]
    for k in range(1,n+1):
        g=sum(a[j]*r[k-j] for j in range(k))
        rc=-g/e
        if abs(rc)>1+1e-12: return False
        a=[(a[j] if j<k else 0)+rc*(a[k-j] if j>0 else 0) for j in range(k+1)]
        e*=1-rc*rc
        if e<=1e-13: return k==n or True
    return True
def feas(a,b,n,G=1500):
    for i in range(1,G+1):
        x=i/G; h=x*(a+2*b*x*x); r=[1.0,x]
        for k in range(1,n):
            r.append(r[k-1]-(r[k]+sum(r[j]*r[k-j] for j in range(1,k)))/h)
            if abs(r[-1])>1: break
        else:
            if psd(r,n): return x
    return None
def edge(b,n):
    lo,hi=0.0,1.6
    for _ in range(11):
        m=(lo+hi)/2
        if feas(m,b,n) is None: lo=m
        else: hi=m
    return lo
def spin(b):  # true solutions r1>0: r=h (h<=1/2) or r=1-1/(4h), h=r(a+2br^2)
    best=9
    for i in range(1,20000):
        x=i/20000
        h=x if x<=.5 else 1/(4*(1-x))
        best=min(best,h/x-2*b*x*x)
    return best
for b in (0.0,0.2):
    print("b=%.1f true edge of solutions with r1>0: a=%.4f; excluded below a ="%(b,spin(b)),", ".join("%.3f (n=%d)"%(edge(b,n),n) for n in (2,3,4,6,8,12)),flush=True)
# transition (free energy) for b=.2 : compare max over x of F(x)=a x^2+b x^4 - cost(x)
def trans(b):
    def cost(x): return x*x if x<=.5 else .25*(1-2*math.log(2*(1-x)))   # Gross-Witten entropy cost of <tr U>/N = x
    lo,hi=0,1.6
    for _ in range(40):
        a=(lo+hi)/2
        if max(a*x*x+b*x**4-cost(x) for x in (i/2000 for i in range(1,2000)))>1e-12: hi=a
        else: lo=a
    return hi
print("b=0.2 true transition a=%.4f"%trans(.2))
