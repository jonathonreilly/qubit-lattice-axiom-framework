import math, random
random.seed(20261222)
def ramp(x,a,b):  # 0 at a, 1 at b
    return 0.0 if x<=a else 1.0 if x>=b else (x-a)/(b-a)
def chi1(t): return ramp(t,0.25,0.5)*(1-ramp(t,1.0,2.0))
def chi2(q): return 1-ramp(q,1.0,2.0)
def G(tau):
    n=200; s=0
    for k in range(n):
        q=2*(k+0.5)/n; s+=chi2(q)**2*4*math.pi*q*q/(2*math.sqrt(tau*tau+q*q))*2/n
    return chi1(tau)**2*s
Gtab=[G(0.25+1.75*k/400) for k in range(401)]
def Gi(tau):
    if tau<=0.25 or tau>=2: return 0.0
    return Gtab[min(400,int(round((tau-0.25)/1.75*400)))]
def I(z):
    a=math.sqrt(z); n=400; s=0; L=30.0
    for k in range(n):
        q=a+L*(k+0.5)/n; s+=(q*q-z)**2.5*math.exp(-2*q)*L/n
    return 2*math.pi*s
grid=[ -12+0.02*k for k in range(1301)]
Itab=[I(math.exp(g)) for g in grid]
def Ii(z):
    if z<=0: return Itab[0]
    g=math.log(z)
    if g<=-12: return Itab[0]
    if g>=14: return 0.0
    k=int((g+12)/0.02); return Itab[min(k,1300)]
def trial(I_):
    atoms=[]
    for i in range(I_):
        for _ in range(3):
            rt=2.0**(-i)*(0.5+0.5*random.random())
            kind=random.random()
            w=random.random() if kind<0.15 else 4.0**(-i)*random.expovariate(1) if kind<0.5 else math.exp(-math.exp(random.uniform(0,5)))
            atoms.append((rt*rt,w/(3*I_)))
    atoms.append((4.0,1.0))           # high mass
    S=[]
    for j in range(I_+3):
        t=2.0**j
        S.append(sum(w*t**12*s**4*Gi(t*math.sqrt(s))/t**2 for s,w in atoms))
    worst=0
    for h in range(I_+3):
        v=2.0**h
        y2=v**4/3*sum(w*s*Ii(v*v*s) for s,w in atoms)
        rhs=4.0**(-2*h)+sum(2.0**(-4*abs(i-h))*S[i] for i in range(I_+3))
        worst=max(worst,y2/rhs)
    return worst
for I_ in (13,26):
    r=[trial(I_) for _ in range(400)]
    print("shells",I_,"max ratio %.4g"%max(r),"median %.4g"%sorted(r)[200])
