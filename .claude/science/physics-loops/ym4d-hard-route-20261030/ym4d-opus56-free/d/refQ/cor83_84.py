# Corollaries 8.3, 8.4: independent checks (own momentum sums, lattice propagator, W = w.1)
import math
def corr(s,mp,t):   # smeared one-gluon covariance at distance t; base torus of side 4 s mp in both directions (mp=None: infinite base)
    m2=4*math.sin(math.pi/(4*s))**2
    def g4(p4):     # lattice p3-sum done exactly in position space
        E=2*math.asinh(math.sqrt(m2+4*math.sin(p4/2)**2)/2); tot=0.0
        for d in range(-(s-1),s):
            D=abs(t+d); w=s-abs(d)
            if mp is None: tot+=w*math.exp(-E*D)/(2*math.sinh(E))
            else:
                L=4*s*mp; D%=L; tot+=w*(math.exp(-E*D)+math.exp(-E*(L-D)))/((1-math.exp(-E*L))*2*math.sinh(E))
        return tot
    def b(p): return s*s if abs(math.sin(p/2))<1e-14 else (math.sin(p*s/2)/math.sin(p/2))**2
    n=4*s*mp if mp else 64*s
    return sum(b(2*math.pi*j/n)*g4(2*math.pi*j/n) for j in range(n))/n
print('finite box: |rho_Lam(T)-rho_inf(T)| * e^{m\'} for T <= 2m\'-1 (claimed bounded)')
for s in (4,8,16):
    r0=corr(s,None,0)
    for mp in (1,2,3,4):
        q0=corr(s,mp,0); w=max(abs(corr(s,mp,T*s)/q0-corr(s,None,T*s)/r0) for T in range(0,2*mp))
        print('  s',s,"m'",mp,'%.2e'%(w*math.exp(mp)),end='')
    print()
print('rho(T) T^{1/2} e^{pi T/2}, continuum, T=1..16 (claimed >= c):')
def G0(T,n=20000,R=60.0):
    tot=0;h=2*R/n
    for i in range(n+1):
        P=-R+i*h;E=math.sqrt((math.pi/2)**2+P*P);b4=1.0 if abs(P)<1e-9 else (math.sin(P/2)/(P/2))**2
        if T>=1: f=math.exp(-E*T)*(2*(math.cosh(E)-1)/E**2)/(2*E)
        else: f=(2/E-2*(1-math.exp(-E))/E**2)/(2*E)      # T=0 : int tri(x) e^{-E|x|}/(2E)
        tot+=b4*f*(0.5 if i in (0,n) else 1)
    return tot*h
g0=G0(0);print('  ',[round(G0(T)/g0*math.sqrt(T)*math.exp(math.pi*T/2),3) for T in (1,2,3,4,6,8,12,16)])
def gauss(f,n=4000,R=10.0):
    h=2*R/n; return sum(f(-R+i*h)*math.exp(-(-R+i*h)**2/2) for i in range(n+1))*h/math.sqrt(2*math.pi)
print('Hermite coefficients: sig, f_1(numerical), sig P(|X|<1/sig), g_2')
for sg in (0.1,0.3,1.0,3.0,10.0):
    f=lambda z:max(-1,min(1,z)); g=lambda z:min(1,z*z)
    print('  %5.1f  %.5f  %.5f  %.5f'%(sg,gauss(lambda x:x*f(sg*x)),sg*math.erf(1/sg/math.sqrt(2)),gauss(lambda x:g(sg*x)*(x*x-1))/math.sqrt(2)))
# U(1), thin side n=1: the adjoint action is trivial, U_1 and U_2 are two decoupled XY spins on the base.
# Phi(M)=4 log Z(M,M)-log Z(2M,2M) for ONE XY spin, M=1,2, exact by the character transfer matrix in the Fourier basis.
def bess(b,K):   # e^{-b} I_k(b), k=0..K  by quadrature
    N=4000; return [sum(math.exp(b*(math.cos(2*math.pi*j/N)-1))*math.cos(2*math.pi*j*k/N) for j in range(N))/N for k in range(K+1)]
def logZxy(b,L,T,q):
    # Z = Tr T^T on L sites with Z_q clock angles (q large): direct dense transfer for L=1,2 ; L=4 by weights on a chain of width 2 is too big, so only sizes <= 2
    ang=[2*math.pi*j/q for j in range(q)]
    if L==1: # one site, closed space bond trivial
        lam=[sum(math.exp(b*(math.cos(a)-1))*math.cos(k*a) for a in ang)/q for k in range(q)]
        return math.log(sum(x**T for x in lam))
    # L=2: relative coordinate; total momentum k conserved
    ker=[math.exp(b*(math.cos(a)-1)) for a in ang]
    import cmath
    tot=0.0
    D=[math.exp(-b*(1-math.cos(a))) for a in ang]     # two space bonds, half on each side => D = exp(-b*(2*(1-cos))/2)
    F=[sum(ker[j]*cmath.exp(-2j*math.pi*j*k/q) for j in range(q)).real/q for k in range(q)]
    if T==2:   # Tr (D K D)^2 = sum |D K D|^2 entries
        K2=[[0]*0]
        s=0.0
        # Tr = sum_{r,r'} D(r)^2 D(r')^2 sum_{c} [ sum_{x} ker(x) ker(x + r'-r) ... ]^2 : use convolution form
        conv=[[ker[x]*ker[(x+d)%q]/q/q for x in range(q)] for d in range(q)]
        for d in range(q):
            pp=0.0
            # theta1 -> theta1+x, theta2 -> theta2+x+d ; back by the inverse move: product of the same kernel values
            c=sum(v*v for v in conv[d])
            for r in range(q): pp+=D[r]**2*D[(r+d)%q]**2
            s+=pp*c
        return math.log(s*q)      # sum over the overall angle
    raise ValueError
print('U(1), n=1, one XY spin: Phi(1) = 4 log Z(1,1) - log Z(2,2) (hypothesis of Prop. 7.4 needs <= 0.02; two spins: twice this)')
for b in (0.5,2,8,32):
    q=48 if b<20 else 96
    print('  beta',b,' Phi(1) = %.3f'%(4*logZxy(b,1,1,q)-logZxy(b,2,2,q)))
