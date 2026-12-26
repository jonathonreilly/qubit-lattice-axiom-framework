# Referee P. Correlation of the two smeared one-gluon variables (W = 1): infinite base, scaling limit G_0, and the finite box
# Lam with base sides 4 s m', at the true distance 2h + t + s - 1, for the K, m' that the proof uses.
import math
def g_dir3(E,s,Dist,per=None):
    # sum_{x,x' in [0,s)} of the 1d propagator e^{-E|r|}/(2 sinh E) (periodised with period per if given), r = Dist + x' - x
    tot=0.0
    for r0 in range(-(s-1),s):
        mult=s-abs(r0); r=Dist+r0
        if per is None: v=math.exp(-E*abs(r))
        else:
            r%=per; v=(math.exp(-E*r)+math.exp(-E*(per-r)))/(1-math.exp(-E*per))
        tot+=mult*v
    return tot/(2*math.sinh(E))
def energy(s,p): return 2*math.asinh(math.sqrt(math.sin(math.pi/(4*s))**2+math.sin(p/2)**2))
def fej(p,s):
    x=math.sin(p/2)
    return s*s if abs(x)<1e-14 else (math.sin(p*s/2)/x)**2
def corr_inf(s,Dist,Np=4000):
    num=den=0
    for k in range(Np):
        p=-math.pi+(k+.5)*2*math.pi/Np; b=fej(p,s); E=energy(s,p)
        num+=b*g_dir3(E,s,Dist); den+=b*g_dir3(E,s,0)
    return num/den, den/Np
def corr_box(s,Dist,mp):
    M=4*s*mp; num=den=0
    for k in range(M):
        p=2*math.pi*k/M; b=fej(p,s); E=energy(s,p)
        num+=b*g_dir3(E,s,Dist,M); den+=b*g_dir3(E,s,0,M)
    return num/den, den/M
def rho(T,n=20000,P=80.0):
    # scaling limit; the P3 integral done exactly for T>=1, and for T=0
    num=den=0; h=2*P/n
    for i in range(n):
        p=-P+(i+.5)*h; E=math.hypot(math.pi/2,p); b=(math.sin(p/2)/(p/2))**2 if p else 1
        num+=b*2*math.pi*(math.cosh(E)-1)/E**3*math.exp(-T*E)
        # int_{-1}^{1} (1-|z|) (pi/E) e^{-E|z|} dz = (2 pi/E)(1/E - (1-e^{-E})/E^2)
        den+=b*(2*math.pi/E)*(1/E-(1-math.exp(-E))/E**2)
    return num/den
print('scaling limit: T, rho(T), rho*sqrt(T)*exp(pi T/2)')
for T in (1,2,3,4,6,10,20): print('  ',T,rho(T),rho(T)*math.sqrt(T)*math.exp(math.pi*T/2))
h=3
for K in (2,4):
    for s in (8,16,32):
        Dist=2*h+K*s+s-1; T=Dist/s; c,v=corr_inf(s,Dist)
        out=['%.3e'%(corr_box(s,Dist,mp)[0]/c-1) for mp in (2,3,4,5)]
        print('K',K,'s',s,'T=%.3f'%T,'corr_inf %.4e'%c,'ratio to rho(T) %.4f'%(c/rho(T)),'box/inf-1 for m\'=2,3,4,5:',out,'variance/s^4*... %.4f'%(v/s**4))
