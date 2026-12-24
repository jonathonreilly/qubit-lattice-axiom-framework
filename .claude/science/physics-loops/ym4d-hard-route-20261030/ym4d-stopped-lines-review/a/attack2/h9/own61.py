# Own check of (6.1) and of the whole of Step 6.  Pure python, no import of work/t17.
# rho = sum of point masses on a fine log grid of s; kernels from I5.
import math, random, sys
PI=math.pi
def I5(u):                      # 2 pi int_{sqrt u}^inf (q^2-u)^{5/2} e^{-2q} dq
    a=math.sqrt(u)
    if a<1e-7: return 2*PI*120/64.
    # q = a cosh th, trapezoid
    top=math.acosh(max(1.0,(a+40.0)/a)); n=400; h=top/n; s=0.0
    for i in range(1,n+1):
        th=i*h; sh=math.sinh(th); ch=math.cosh(th)
        s+=sh**6*math.exp(-2*a*(ch-1))*(0.5 if i==n else 1.0)
    return 2*PI*a**6*s*h*math.exp(-2*a)
def H(v,s):                     # 2 pi int_{sqrt s}^v (E^2-s)^{5/2} dE  = int_{E_k<=v} |k|^4 d^3k/(2E_k)
    if v*v<=s: return 0.0
    n=200; r=math.sqrt(v*v-s); h=r/n; t=0.0
    for i in range(n+1):
        k=i*h; w=1 if i in(0,n) else (4 if i%2 else 2)
        t+=w*(k**6/math.sqrt(s+k*k) if k>0 else 0.0)
    return 2*PI*t*h/3
# sanity of kernels
assert abs(I5(1e-20)-3.75*PI)<1e-9
assert abs(H(1.0,1e-14)-2*PI/6)<1e-3
# y^2 for rho=ds must be 15 pi (E-check 4.2)
tot=0.0; n=4000; lo,hi=math.log(1e-8),math.log(2000.0); h=(hi-lo)/n
for i in range(n+1):
    u=math.exp(lo+i*h); tot+=u*u*I5(u)*(0.5 if i in(0,n) else 1)*h
print('y^2(ds) / 15pi = %.8f'%(tot/3/(15*PI)))
if __name__=='__main__':
    # best constant in (6.1): sup over point masses at s, t=1
    best=(0,)
    for a in range(-60,61):
        v=2**(a/6.0)
        for b in range(0,240):
            s=v*v*2**(-b/6.0)*0.999
            y2=s*I5(s)
            if y2<=0: continue
            r=H(v,s)*s/v**10/(y2)*v**4*math.exp(-2*v)
            if r>best[0]: best=(r,v,s)
    print('sup of LHS/RHS of (6.1) over point masses (this is the best constant C): %.4f at v t=%.3f, s t^2=%.4g'%best)
    # constant that the written proof gives
    c=(4*PI/3)*(127/7.0)/(2*math.sqrt(5))*math.exp(-2*math.sqrt(5))
    print('constant from the written proof: vt<=1: %.3f ; vt>=1: 1'%((PI/9)/c))
