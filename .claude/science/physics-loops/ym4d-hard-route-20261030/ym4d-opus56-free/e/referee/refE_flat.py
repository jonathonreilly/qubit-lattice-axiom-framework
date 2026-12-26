# Referee E.  Flat (conformal) limit of the chain, tested on massless free fields of helicity 0, 1/2, 1.
# Two-particle state created by T, total spin 2, J_z = j along Z, cos(theta') = 1-2x, mu = 2*helicity.
# e_2 = c_+ : d^2_{2,mu}(theta') ; e_1 = sqrt2 I_+ : -d^2_{1,mu}(theta').   Weight 5 dx.
# Particle 1: energy fraction x at distance b=sqrt((1-x)/x) (units of lambda); particle 2: 1-x at sqrt(x/(1-x)), opposite side.
# Tests: (2389) first moment, (2391), (2392) as an identity of characteristic functions, its first moment, value (2396),
# and the check E_P[log b] = -(a/c)/2.
import math, cmath
def simpson(f, a, b, n):
    h=(b-a)/n; s=f(a)+f(b)
    for i in range(1,n): s+= (4 if i&1 else 2)*f(a+i*h)
    return s*h/3
def d2(mu,th):
    c=math.cos(th); s=math.sin(th)
    if mu==0: return math.sqrt(3/8)*s*s, -math.sqrt(1.5)*s*c
    if mu==1: return -0.5*s*(1+c), 0.5*(1+c)*(2*c-1)
    if mu==-1:return -0.5*s*(1-c), 0.5*(1-c)*(2*c+1)
    if mu==2: return (0.5*(1+c))**2, -0.5*s*(1+c)
    if mu==-2:return (0.5*(1-c))**2, -0.5*s*(1-c)
# conventions: rows d^2_{2,mu}, d^2_{1,mu}; signs fixed by J_-|2>=2|1> (checked below through the first moment)
def fix(mu,th):
    c=math.cos(th); s=math.sin(th)
    # Wigner small-d, d^2_{m',m} with standard phases
    tab={(2,0):math.sqrt(3/8)*s*s,(1,0):-math.sqrt(1.5)*s*c,
         (2,1):-0.5*s*(1+c),(1,1):0.5*(1+c)*(2*c-1),
         (2,-1):-0.5*s*(1-c),(1,-1):0.5*(1-c)*(2*c+1),
         (2,2):(0.5*(1+c))**2,(1,2):0.5*s*(1+c),
         (2,-2):(0.5*(1-c))**2,(1,-2):0.5*s*(1-c)*(-1)}
    return tab[(2,mu)],tab[(1,mu)]
def pts(mu,N=4000):
    # x = sin^2(phi) substitution handles the ends
    out=[]
    h=(math.pi/2)/N
    for i in range(N):
        ph=(i+0.5)*h; x=math.sin(ph)**2; jac=2*math.sin(ph)*math.cos(ph)*h
        th=math.acos(1-2*x); a2,a1=fix(mu,th)
        b1=math.sqrt((1-x)/x); b2=1/b1
        out.append((jac*5,x,b1,b2,a2,a1))
    return out
def gamma(z):
    # Lanczos
    g=7;p=[0.99999999999980993,676.5203681218851,-1259.1392167224028,771.32342877765313,-176.61502916214059,12.507343278686905,-0.13857109526572012,9.9843695780195716e-6,1.5056327351493116e-7]
    if z.real<0.5: return math.pi/(cmath.sin(math.pi*z)*gamma(1-z))
    z-=1; x=p[0]
    for i in range(1,9): x+=p[i]/(z+i)
    t=z+g+0.5
    return math.sqrt(2*math.pi)*t**(z+0.5)*cmath.exp(-t)*x
def what(w): return gamma(1+0.5j*w)*gamma(2-0.5j*w)      # int x^{i w} dw(x), dw=4x dx/(1+x^2)^3
print("(2391): total mass", simpson(lambda r:2*r,0,1,2)," E log x = d/dw at 0:", ((what(1e-4)-what(-1e-4))/(2e-4j)).real, "(claimed -1/2)")
AC={0:1/3,1:11/18,2:31/18}
for name,mus in (("scalar",[0]),("Weyl",[1]),("Weyl conj",[-1]),("Maxwell",[2,-2])):
    P=[pts(m) for m in mus]; w=1/len(mus)
    def EP(f): return sum(w*q[0]*q[4]**2*(q[1]*f(q[2])+(1-q[1])*f(q[3])) for p in P for q in p)
    # dL = 5 dx d1 d2 [ x delta(b1) - (1-x) delta(b2) ]  (hand derivation of (2388))
    def EL(f): return sum(w*q[0]*q[4]*q[5]*(q[1]*f(q[2])-(1-q[1])*f(q[3])) for p in P for q in p)
    lg=EP(math.log); ac=AC[abs(mus[0])]
    print("%-10s mass %.8f  second moment %.8f  E log b %.8f  (-(a/c)/2 = %.8f)   int b dL %.2e  int b log b dL %.8f  (Delta-1/2 = %.8f)"%(name,EP(lambda b:1),EP(lambda b:b*b),lg,-ac/2,EL(lambda b:b),EL(lambda b:b*math.log(b)),-lg-0.5))
    for om in (0.3,1.0,2.7):
        lhs=what(om)*EP(lambda b:cmath.exp(-1j*om*math.log(b)))-what(-om)*EP(lambda b:cmath.exp(1j*om*math.log(b)))
        rhs=4/(2+1j*om)*what(-om)*EL(lambda b:b*cmath.exp(1j*om*math.log(b)))
        print("     (2392) omega=%.1f  lhs %s   rhs %s"%(om,"%.9f%+.9fi"%(lhs.real,lhs.imag),"%.9f%+.9fi"%(rhs.real,rhs.imag)))
    val=(0.5+lg)/3
    print("     3T from (2396) = %.8f ;  (1-a/c)/6 = %.8f ;  claimed bound 5/36 = %.8f, needed lower bound 1/6 = %.8f"%(val,(1-ac)/6,5/36,1/6))
