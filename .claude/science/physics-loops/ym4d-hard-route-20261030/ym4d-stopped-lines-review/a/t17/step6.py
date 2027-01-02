# Test of Step 6 of curl-floor.md (version 2) on random spectra: a finite sum of masses with positive weights.
# No locality is assumed, because Step 6 uses only the spectral form I5.
# Claim: S := sum_j 2^(-j-1) log(w(v_j)^2/v_j^10)  <=  W log( y(t)^2 a^4 ) + C,  W = sum_{j<=J} 2^(-j-1), with one constant C for all spectra.
import math, random
random.seed(5)
def simpson(f,a,b,n):
    if b<=a: return 0.0
    n+=n%2; h=(b-a)/n; s=f(a)+f(b)
    for i in range(1,n): s+=(4 if i%2 else 2)*f(a+i*h)
    return s*h/3
def w2(v,at):
    tot=0.0
    for s,r in at:
        if s<v*v:
            K=math.sqrt(v*v-s)
            tot+=r*s*K**7*simpson(lambda x:2*math.pi*x**6/math.sqrt(s+K*K*x*x) if x>0 else 0.0,0,1,40)
    return tot/3
def y2(t,at):
    # variable q = t k; mass x = t^2 s
    tot=0.0
    for s,r in at:
        x=s*t*t; m=math.sqrt(x)
        if m>300: continue
        top=math.sqrt((m+25)**2-x)
        tot+=r*s*t**-6*math.exp(-2*m)*simpson(lambda q:2*math.pi*q**6/math.sqrt(x+q*q)*math.exp(-2*(math.sqrt(x+q*q)-m)) if q>0 else 0.0,0,top,400)
    return t**10*tot/3
def lp(x): return max(0.0,math.log(x)) if x>0 else 0.0
worst=-1e9; rows=[]
for trial in range(160):
    n=random.randint(1,7)
    span=random.choice([2,6,12])
    at=[(10**random.uniform(-2*span,2),10**random.uniform(-3,3)) for _ in range(n)]
    # gapless tail: tiny masses down to zero with weights ~ eps ds, so that w(v)>0 for all v used
    eps=10**random.uniform(-6,0)
    at+=[(4.0**(-k),eps*4.0**(-k)) for k in range(-3,int(span*3.4)+8)]
    t=10**random.uniform(-1,span)
    logK=max(math.sqrt(2.0**(-i/2))*0.5*lp(y2(t*2.0**(-i/2),at)) for i in range(0,50))
    J=max(0,math.ceil(2*math.log2(1+logK))); a=J+1; u=1/(t*a)
    S=0.0; ok=True
    for j in range(0,46):
        w=w2(2.0**j*u,at)
        if w<=0: ok=False; break
        S+=2.0**(-j-1)*(math.log(w)-10*math.log(2.0**j*u))
    if not ok: continue
    W=sum(2.0**(-j-1) for j in range(J+1))
    yy=y2(t,at)
    if yy<=0: continue
    c=S-W*(math.log(yy)+4*math.log(a))
    rows.append((c,span,t,logK,J,0.5*math.log(yy)))
    worst=max(worst,c)
rows.sort(reverse=True)
print('spectra tested',len(rows),' largest constant needed %.2f'%worst)
for r in rows[:6]: print('C=%.2f span=%d t=%.2e logK=%.2f J=%d log y=%.2f'%r)
print('largest logK %.1f, smallest log y %.1f'%(max(r[3] for r in rows),min(r[5] for r in rows)))
