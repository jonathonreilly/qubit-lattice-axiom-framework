# Where are the zeros of the partition function of a confining, gapped theory when beta is complex?
# x = r e^(-C beta), C = 2.6917, x in units of 1/sqrt(sigma). In the box r x (2r)^3 a glueball gives e^(-m x), a flux tube around the box e^(-2 x^2).
import numpy as np, math
C=3*math.pi**2/11
print('pi/(2C) = %.4f   pi/(4C) = %.4f   needed in Theorem 6 (b): 11/(9 pi) = %.4f'%(math.pi/(2*C),math.pi/(4*C),11/(9*math.pi)))
for X in (4.,8.):
    print(' |x| = %g'%X)
    for im in (0.,.2,.28,.292,.30,.35,.389,.5,.58):
        x=X*np.exp(-1j*C*im)
        print('   Im beta = %.3f   log|glueball| = %7.2f   log|tube| = %7.2f'%(im,(-3.85*x).real,(-2*x*x).real))
# the mechanism in an exactly solvable confining theory: 2D SU(2) on a torus of area A, Z = sum_n (I_n(b)/I_1(b))^A; sigma = -log(I_2/I_1).
# Expected: the zeros approach the curve |I_2/I_1| = 1, that is Re sigma = 0.
K=np.arange(0,70); lf=np.array([math.lgamma(k+1) for k in range(140)])
def I(n,z):
    z=np.asarray(z,complex); l=np.log(z/2)
    return np.exp((2*K+n)[:,None]*l[None,:]-(lf[K]+lf[K+n])[:,None]).sum(0)
def Z(b,A):
    i1=I(1,b); return sum((I(n,b)/i1)**A for n in range(1,30))
for A in (8,16,32,64):
    g=(np.arange(.25,8,.25)[:,None]+1j*np.arange(.5,8,.25)[None,:]).ravel(); b=g.copy()
    with np.errstate(all='ignore'):
        for _ in range(60):
            h=1e-6; f=Z(b,A); d=(Z(b+h,A)-Z(b-h,A))/(2*h); s=f/d; s=np.where(abs(s)>.1,.1*s/abs(s),s); b=b-s
        f=Z(b,A)
    ok=np.isfinite(f)&(abs(f)<1e-8)&(b.real>.2)&(b.real<8)&(b.imag>.05)&(b.imag<8)
    u=np.unique(np.round(b[ok],4)); u=u[np.argsort(np.angle(u))][:5]
    print('2D SU(2), area %3d: zeros with the smallest angle:'%A,' '.join('%.3f%+.3fi (|I2/I1| = %.3f)'%(z.real,z.imag,abs(I(2,[z])/I(1,[z]))[0]) for z in u))
