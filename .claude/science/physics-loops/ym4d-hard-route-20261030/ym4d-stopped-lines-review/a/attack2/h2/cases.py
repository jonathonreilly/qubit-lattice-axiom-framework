# Hand-made test cases for the one-reading statements (H2). Pure Python, no downloads.
# Units: spin-two density d rho_2 = c ds for a scale-invariant theory; c = 1 for free SU(2) gluons,
# so one free real scalar has c = 1/36 (C_T ratio vector:scalar = 12:1, three gluons).
import math
def simpson(f,a,b,n=4000):
    h=(b-a)/n; s=f(a)+f(b)
    for i in range(1,n): s+=f(a+i*h)*(4 if i%2 else 2)
    return s*h/3
# density of rho_2 in s for the cases
def scalar(mu,c=1/36):      # two-particle spin-two cut of a free scalar of mass mu
    return lambda s: c*(1-4*mu*mu/s)**2.5 if s>4*mu*mu else 0.0
def massless(c): return lambda s: c
def add(*fs): return lambda s: sum(f(s) for f in fs)
def heavy(M,c=1.0): return lambda s: c*(1-M*M/s)**2.5 if s>M*M else 0.0
def D(rho,v):               # v^-4 int_{s<=v^2} s rho ds   (MT 1699, 2405)
    return simpson(lambda x: x*rho(x*v*v) if x>0 else 0.0,0,1)
def P(rho,u):               # u^2 int s/(s+u^2)^3 rho ds   (MT 1698); log grid
    g=lambda y: (lambda x: x*x/(1+x)**3*rho(x*u*u))(math.exp(y))
    return simpson(g,-14,14)
def V4(rho,v):              # continuum form of the two-sided weight 2^{-4|i-j|} (PLAN 5.3)
    g=lambda y: math.exp(-2*abs(y))*rho(math.exp(y)*v*v)   # y = log(s/v^2); 2^{-4k} per octave of mass
    return simpson(g,-14,14)
def Pi(t,m,g=1):            # t^4 p_1(t) for g scalars of mass m
    if m==0: return g*math.pi**2/90
    f=lambda x: x*x*math.log1p(-math.exp(-math.sqrt(x*x+(m*t)**2))) if x>0 else 0.0
    return -g*simpson(f,0,60)/(2*math.pi**2)
cases={
 'free SU(2) gluons (3 photons)': massless(1.0),
 'one photon': massless(12/36),
 'one massless scalar': massless(1/36),
 'Banks-Zaks SU(3), N_f=16, free count': massless(384/36),
 'one scalar, mass 1': scalar(1.0),
 'heavy cut at 30 + scalar mass 1': add(heavy(30.0),scalar(1.0)),
 'heavy cut at 30 + massless scalar': add(heavy(30.0),massless(1/36)),
}
print('reading at mass scale v:  D(v)   P(v)   V4(v)')
for k,r in cases.items():
    print(k)
    for v in (0.1,0.5,1.0,2.0,2.5,4.0,10.0,30.0,100.0):
        print('   v=%6.1f  %.3e  %.3e  %.3e'%(v,D(r,v),P(r,v),V4(r,v)))
print('\nPi(t) for one scalar of mass 1, and with the three logs of (258\')')
for t in (0.1,1,2,4,6,8,10,12,15,20,30):
    p=Pi(t,1.0); print('   t=%5.1f  Pi=%.3e   (1+log t)^3 Pi=%.3e'%(t,p,p*(1+max(0,math.log(t)))**3))
print('   massless scalar: %.4f   photon: %.4f   SU(2) gluons: %.4f'%(Pi(1,0),Pi(1,0,2),Pi(1,0,6)))
def first(f,c,a=0.5,b=200):
    t=a
    while t<b:
        if f(t)<c: return t
        t+=0.05
    return None
for c in (1e-1,1e-2,1e-3,1e-4,1e-6):
    print('   threshold %.0e reached at t=%s without logs, t=%s with (1+log t)^3'%(c,
       '%.2f'%first(lambda t:Pi(t,1.0),c), '%.2f'%first(lambda t:Pi(t,1.0)*(1+max(0,math.log(t)))**3,c)))
