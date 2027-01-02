# Referee D: small numerical checks for section 3 (v9). Standard library only.
import math, random
random.seed(20261223)

def head(s): print("\n== " + s)

# ---------------------------------------------------------------- Corollary 2
head("Corollary 2, first case: worst S allowed by the hypotheses, sup of R^4 S^(1/2)/(1+R/t)^L over t")
def sup_q(S, R, L, ts):
    return max(R**4*math.sqrt(S(t))/(1+R/t)**L for t in ts)
def logs(a, b, n): return [math.exp(math.log(a)+(math.log(b)-math.log(a))*k/n) for k in range(n+1)]
worst = 0.0
for L, d, C, eps in [(5,4.5,1.0,0.3),(5,0.0,3.0,0.01),(6,4.0,50.0,1e-3),(7,6.5,1.0,0.1),(9,8.9,7.0,1e-4)]:
    a = L/(L-4.0)
    b = (2*math.e*math.sqrt(C)/eps)**(1.0/(L-4))
    c = (eps/math.e)**2*b**-8
    for t0 in (1.0, 1.7, 10.0, 1e3):
        R = b*t0**a
        S = lambda t: C*(1+t**(-2*d)) if t < t0 else c*t0**(-8*a)
        ts = logs(t0*1e-6, R*1e6, 20000) + [t0*(1-1e-12), t0]
        q = sup_q(S, R, L, ts)/(eps/math.e)
        worst = max(worst, q)
print("largest value of sup / (eps_L/e) =", worst, "(must be <= 1)")
# is t_0 >= 1 needed in the first case?
L,d,C,eps = 6,5.5,1.0,0.1; a=L/(L-4.0); b=(2*math.e*math.sqrt(C)/eps)**(1.0/(L-4)); c=(eps/math.e)**2*b**-8
for t0 in (1.0,0.5,0.1,0.01):
    R=b*t0**a
    S=lambda t: C*(1+t**(-2*d)) if t<t0 else c*t0**(-8*a)
    q=sup_q(S,R,L,logs(t0*1e-6,max(R,t0)*1e6,20000)+[t0*(1-1e-12)])/(eps/math.e)
    print("  t0 = %-5g sup/(eps_L/e) = %.3g" % (t0,q))
print("  so t_0 >= 1 is used in the first case")

head("Corollary 2, second case: t^8 S <= C_0 below t_0, S(t_0) = c_0 t_0^-8")
worst = 0.0
for L, C0, eps in [(5,1.0,0.3),(5,1e-6,0.3),(6,50.0,1e-3),(9,7.0,1e-4)]:
    lam = min(1.0,(eps/(math.e*math.sqrt(C0)))**(1.0/(L-4)))
    c0 = lam**8*(eps/math.e)**2
    for t0 in (1e-3,1.0,1e3):
        R = t0/lam
        S = lambda t: C0*t**-8 if t < t0 else c0*t0**-8
        q = sup_q(S,R,L,logs(t0*1e-6,R*1e6,20000)+[t0*(1-1e-12),t0])/(eps/math.e)
        worst = max(worst,q)
print("largest value of sup / (eps_L/e) =", worst, "(must be <= 1)")

# ---------------------------------------------------------------- Corollary 6
head("Corollary 6: sup_t R^8 S/(1+R/t)^(2L) <= Z(R) + sum_k 2^8 2^-(2L-8)k Z(R 2^-(k+1)) for random nonincreasing S")
bad = 0; ratio = 0
for trial in range(300):
    L = random.choice([5,6,7]); d = random.uniform(0,L-0.3)
    # random nonincreasing step function on a log grid
    grid = logs(1e-6,1e6,600); vals=[]; s=0.0
    for t in reversed(grid):
        s += random.expovariate(1)*t**(-2*d)*(10**random.uniform(-6,0)); vals.append(s)
    vals.reverse()
    def S(t):
        if t<grid[0]: return vals[0]*(grid[0]/t)**(2*d)
        lo=int(math.floor(600*(math.log(t)-math.log(grid[0]))/(math.log(grid[-1])-math.log(grid[0]))+1e-9))
        return vals[min(lo,600)]
    R = 10**random.uniform(-1,4)
    lhs = max(R**8*S(t)/(1+R/t)**(2*L) for t in logs(R*1e-5,R*1e2,800))
    Z=lambda t: t**8*S(t)
    rhs = Z(R)+sum(2**8*2.0**(-(2*L-8)*k)*Z(R*2.0**(-k-1)) for k in range(18))
    ratio=max(ratio,lhs/rhs)
    if lhs>rhs*(1+1e-9): bad+=1
print("violations:", bad, "of 300; largest lhs/rhs =", ratio)

# ---------------------------------------------------------------- Theorem TP counting
head("Theorem TP: indices that are not good, random nondecreasing a_j with 0 <= a_j <= 3j+C")
def notgood(a,D,I,J):
    h=[a[j]-(D-3)*j for j in range(J+1)]
    m=h[0]; bad=0
    for j in range(1,J+1):
        good = h[j] <= m           # h_j <= h_k for all k<j
        if j>I and not good: bad+=1
        m=min(m,h[j])
    return bad
viol=0; tight=0.0
for trial in range(4000):
    C=random.uniform(0,20); D=random.choice([6,8,12,30]); J=random.randint(5,400); I=random.randint(0,J-1)
    a=[0.0]
    mode=random.random()
    for j in range(1,J+1):
        if mode<0.33: step=random.expovariate(1/3.0)
        elif mode<0.66: step=(3*j+C-a[-1]) if random.random()<0.1 else 0.0
        else: step=random.choice([0,0,D-3+0.01,2*D])
        a.append(min(max(a[-1],a[-1]+step),3*j+C))
    n=notgood(a,D,I,J); bound=(3*J+C)/(D-3)
    tight=max(tight,n/bound)
    if n>bound+1e-9: viol+=1
print("violations of  #notgood in (I,J] <= (3J+C)/(D-3):", viol, "of 4000; largest ratio", round(tight,3))
for theta in (1.0,0.1,0.01):
    C=20.0
    sup=max((3*J+C)/(J-I) for I in range(1,20001) for J in [math.ceil((1+theta/3)*I-1e-12)])
    D=3+4*sup
    print("theta=%g C=%g: sup_I (3J+C)/(J-I) = %.1f, so D >= %.0f gives at most a quarter not good" % (theta,C,sup,D))

head("Theorem TP: final contradiction, with the constants of the proof")
for theta,cD,C1,b in [(1.0,0.5,10.0,1e7),(0.1,1e-6,3.0,1e7),(2.0,1.0,0.01,1e7)]:
    sigma=min(1.0,cD/(8*C1)); eta=math.log1p(cD*cD/256.0)
    ccrit=(eta*b**-3/8)*(sigma/16)**(3+theta)
    okk=True
    for t in logs(1e3,1e30,200):
        I=max(1,math.ceil(math.log2(8*t/sigma)-1e-12)); s=sigma*2.0**I/8
        assert t*(1-1e-9)<=s<=2*t*(1+1e-9)
        J=math.ceil((1+theta/3)*I-1e-12)
        lower=eta*b**-3*2.0**(-3*J)
        upper=ccrit*t**(-3-theta)
        if not upper<=lower*(1+1e-6): okk=False
    print("theta=%g: c = (eta b^-3/8)(sigma/16)^(3+theta) = %.3g contradicts the lower bound at every t tested: %s"%(theta,ccrit,okk))

# ---------------------------------------------------------------- W(v)/v^3
head("W(v)/v^3 nondecreasing on each mass shell: W^2 ~ int_{sqrt s}^v s (E^2-s)^(5/2) dE")
def G(v,s,n=4000):
    lo=math.sqrt(s)
    if v<=lo: return 0.0
    h=(v-lo)/n; f=lambda E: s*max(E*E-s,0.0)**2.5
    return h/3*sum((1 if i in(0,n) else 4 if i%2 else 2)*f(lo+i*h) for i in range(n+1))
ok=True
for s in (0.01,0.5,1.0,7.0):
    prev=0.0
    for v in logs(math.sqrt(s)*1.001,math.sqrt(s)*300,200):
        r=G(v,s,400)/v**6
        if r<prev*(1-1e-7): ok=False
        prev=r
print("monotone for all tested masses:", ok)

# ---------------------------------------------------------------- Lemma B and Phi
head("Lemma B: (Tr tau^n)^(1/n) nonincreasing; telescoping F = sum 16^(-k-1) Phi(2^k D)")
bad=0
for trial in range(2000):
    ev=[random.random()**random.choice([1,5,20]) for _ in range(random.randint(1,30))]
    p=[sum(x**n for x in ev)**(1.0/n) for n in range(1,25)]
    if any(p[i+1]>p[i]*(1+1e-12) for i in range(23)): bad+=1
print("violations of the Schatten monotonicity:", bad)
F=lambda D: math.exp(-0.3*D)*(1+D)**2    # any F with 16^-m F(2^m D) -> 0
D=2.0
print("F(2) =",F(D)," telescoped sum =",sum(16.0**(-k-1)*(16*F(2**k*D)-F(2**(k+1)*D)) for k in range(12)))
x=0.01; seq=[]
for k in range(6): seq.append(70*x/0.7**(2**k)); x=70*x*x
print("70 Phi(2^k D)/0.7^(2^k), starting from Phi = 1/100 and equality in Phi(2D) = 70 Phi^2:",[round(q,12) for q in seq])

# ---------------------------------------------------------------- free fields
head("Free fields")
CT=16/(2*math.pi**2)**2              # vector: C_T = 16/S_4^2, S_4 = 2 pi^2
print("Maxwell: t^8 S = C_T/2 = %.6f, 2/pi^4 = %.6f; three gluons 6/pi^4 = %.4f" % (CT/2,2/math.pi**4,6/math.pi**4))
n=200000; h=60.0/n
I=sum((x*x*-math.log1p(-math.exp(-x))) for x in [(i+0.5)*h for i in range(n)])*h
print("photons: t^3 f = 2*(1/2pi^2) int k^2 (-log(1-e^-k)) = %.6f, pi^2/45 = %.6f" % (I/math.pi**2, math.pi**2/45))

head("(2424): the three numbers are logarithmic deficits int_0^1 X p(X) log(X/(1-X)) dX, not probabilities")
def integ(f,n=400000):
    h=1.0/n; return h*sum(f((i+0.5)*h) for i in range(n))
dens=[lambda X:30*X**2*(1-X)**2, lambda X:10*X*(1-X)*(X**2+(1-X)**2), lambda X:2.5*(X**4+(1-X)**4)]
for p,v,name,ac in zip(dens,(6/36,11/36,31/36),("scalar","Dirac fermion","vector"),(1/3,11/18,31/18)):
    print("%-14s total mass of 2X p(X): %.6f  deficit %.6f  value in source %.6f  half of a/c %.6f" % (name,integ(lambda X:2*X*p(X)),integ(lambda X:X*p(X)*math.log(X/(1-X))),v,ac/2))
